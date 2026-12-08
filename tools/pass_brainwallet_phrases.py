#!/usr/bin/env python3
"""Targeted brainwallet passphrase sweep for Gem Finder 9vw04."""
from __future__ import annotations
import hashlib, hmac, json, os, re, sys, time
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
from coincurve import PrivateKey
from bech32 import bech32_encode, convertbits

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
TARGET = C.TARGET
TARGET_H160 = C.TARGET_HASH160
TARGET_PUB = C.TARGET_PUB
CAP_DIGESTS = 200_000
CAP_EC = 400_000

stats = {"phrases_raw": 0, "phrases_unique": 0, "digests": 0, "ec": 0, "hits": 0}
HIT_TAG = None
SOLUTION = ROOT / "SOLUTION.txt"

def p2pkh(pubkey: bytes) -> str:
    h = C.hash160(pubkey)
    # mainnet P2PKH version 0x00
    payload = b"\x00" + h
    return C.b58encode(payload + C.dsha(payload)[:4])

def priv_hits(priv32: bytes) -> bool:
    if not (1 <= int.from_bytes(priv32, "big") < N):
        return False
    stats["ec"] += 1
    pk = PrivateKey(priv32)
    pub_c = pk.public_key.format(compressed=True)
    if pub_c == TARGET_PUB:
        return True
    if C.hash160(pub_c) == TARGET_H160:
        return True
    # also uncompressed p2wpkh / p2pkh and compressed p2pkh
    pub_u = pk.public_key.format(compressed=False)
    if C.hash160(pub_u) == TARGET_H160:
        return True
    # p2pkh compressed/uncompressed against bech32 target won't match, but check anyway for completeness
    # Target is bech32 p2wpkh — already covered via hash160
    return C.priv_matches(priv32)

def write_solution(passphrase: str, priv32: bytes, tag: str):
    wif = C.priv_to_wif_c(priv32)
    with open(SOLUTION, "w") as f:
        f.write(passphrase + "\n")
        f.write(priv32.hex() + "\n")
        f.write(wif + "\n")
        f.write(f"kind=brainwallet\n")
        f.write(f"tag={tag}\n")
        f.write(f"addr={TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    stats["hits"] = 1

def check_digest(d: bytes, phrase: str, tag: str) -> bool:
    global HIT_TAG
    stats["digests"] += 1
    if priv_hits(d):
        write_solution(phrase, d, tag)
        HIT_TAG = tag
        return True
    return False

def hashes_basic(p: str):
    b = p.encode("utf-8")
    yield "sha256", hashlib.sha256(b).digest()
    yield "dsha", C.dsha(b)
    h512 = hashlib.sha512(b).digest()
    yield "sha512a", h512[:32]
    yield "sha512b", h512[32:]
    yield "sha3", hashlib.sha3_256(b).digest()
    yield "blake2b", hashlib.blake2b(b, digest_size=32).digest()

def hashes_hmac(p: str, keys=(b"9vw04", b"GemFinder", b"Brian")):
    b = p.encode("utf-8")
    for k in keys:
        yield f"hmac_{k.decode()}", hmac.new(k, b, hashlib.sha256).digest()

# ---------- phrase building ----------
def case_variants(s: str):
    yield s
    if s != s.lower():
        yield s.lower()
    if s != s.upper() and len(s) <= 80:
        yield s.upper()
    t = s.title()
    if t != s and len(s) <= 80:
        yield t

def punct_variants(s: str):
    yield s
    stripped = re.sub(r"[^\w\s]", "", s, flags=re.UNICODE)
    stripped = re.sub(r"\s+", " ", stripped).strip()
    if stripped and stripped != s:
        yield stripped
    nospace = re.sub(r"\s+", "", s)
    if nospace and nospace != s:
        yield nospace

def mirror_variants(s: str):
    yield s[::-1]
    words = s.split()
    if len(words) > 1:
        yield " ".join(reversed(words))
        yield " ".join(w[::-1] for w in words)

def add_phrase(bucket: set, s: str, with_case=True, with_punct=True):
    if not s or not s.strip():
        return
    s = s.strip()
    base = [s]
    if with_punct:
        base = list(punct_variants(s))
    for b in base:
        if with_case:
            for v in case_variants(b):
                if v:
                    bucket.add(v)
        else:
            bucket.add(b)

def ngrams(words, nmax=6):
    for n in range(1, nmax + 1):
        for i in range(len(words) - n + 1):
            yield " ".join(words[i : i + n])

def extract_transcript_quotes(md_text: str) -> list[str]:
    """Pull blockquote / Transcript sections from archived hint markdown."""
    out = []
    # blockquotes
    for m in re.finditer(r"^>\s?(.*)$", md_text, re.M):
        line = m.group(1).strip()
        if line and not line.startswith("!["):
            out.append(line)
    # join consecutive blockquotes into paragraphs
    paras = []
    cur = []
    for m in re.finditer(r"^(>.*)$", md_text, re.M):
        line = re.sub(r"^>\s?", "", m.group(1)).strip()
        if not line:
            if cur:
                paras.append(" ".join(cur)); cur = []
        else:
            if not line.startswith("!["):
                cur.append(line)
    if cur:
        paras.append(" ".join(cur))
    out.extend(paras)
    return out

def main():
    t0 = time.time()
    phrases: set[str] = set()

    # --- 1. Post text ---
    post = (ROOT / "clues/post_2024-12-21.txt").read_text()
    add_phrase(phrases, post)
    add_phrase(phrases, post.strip())
    add_phrase(phrases, post.replace("\n", " ").strip())
    add_phrase(phrases, post.replace("\u2019", "'").strip())
    for block in post.split("\n\n"):
        add_phrase(phrases, block)
    for line in post.splitlines():
        add_phrase(phrases, line)
    # sentences
    for sent in re.split(r"(?<=[.!?])\s+", post.replace("\n", " ")):
        add_phrase(phrases, sent)
    words = re.findall(r"\S+", post.replace("\n", " "))
    for ng in ngrams(words, 6):
        add_phrase(phrases, ng)
    # alpha words only ngrams
    awords = re.findall(r"[A-Za-z0-9'’]+", post)
    for ng in ngrams(awords, 6):
        add_phrase(phrases, ng)

    # --- 2. Archived author hints ---
    hint_dirs = [ROOT / "clues/sources", Path("/workspace/gemfinder_pack/hints"), ROOT / "hints"]
    author_lines = []
    for d in hint_dirs:
        if not d.is_dir():
            continue
        for md in sorted(d.glob("*.md")):
            text = md.read_text(errors="ignore")
            for q in extract_transcript_quotes(text):
                author_lines.append(q)
                add_phrase(phrases, q)
                # ngrams of quote
                qw = re.findall(r"\S+", q)
                for ng in ngrams(qw, 5):
                    add_phrase(phrases, ng)

    # --- 3. Key clue phrases ---
    key = [
        "Just your Brian", "just your Brian", "Nope just your Brian and everything in the post",
        "Brian", "brain", "brainwallet", "Brain Wallet", "brain wallet",
        "Look in the mirror", "look in the mirror", "mirror",
        "not taking things at face value", "face value", "The main idea of this is not taking things at face value",
        "Daniel Shanks", "Shanks", "Daniel shanks",
        "baby-step giant-step", "baby step giant step", "baby-step giant-step",
        "I don't like rainbows", "I don't really like rainbows", "I don’t really like rainbows",
        "I don’t like rainbows", "rainbow", "rainbows", "rainbow table", "rainbowtable",
        "9vw04", "9vwo4", "GemFinder", "Gem Finder", "GemfinderOfX", "IrrationalLibs",
        "Everything for the private key can be found within this message",
        "Everything for the private key can be found within this message.",
        "everything for the private key can be found within this message",
        "WIF", "private key", "Every Nth character", "skip cipher",
        "the spelling is incorrect on purpose", "spelling is incorrect on purpose",
        "overlook the obvious", "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS",
        "All the clues are in the post", "best of luck to you all",
        "I want to have you all the chance to win 0.02 bitcoin",
        "have you all the chance", "proof of funds", "Address showing proof of funds",
        "showing proof of funds", "0.02 bitcoin", "0.02", "$2,000.00", "2000",
        "Today I wanted to do something special",
        "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
    ]
    for k in key:
        add_phrase(phrases, k)

    # short concatenations of 2–3 strong cores
    cores = [
        "Brian", "brain", "mirror", "9vw04", "9vwo4", "GemFinder", "Gem Finder",
        "rainbow", "Shanks", "WIF", "face value", "brainwallet",
        "look in the mirror", "Just your Brian",
    ]
    for i, a in enumerate(cores):
        for b in cores[i + 1 :]:
            for sep in (" ", "", "_"):
                add_phrase(phrases, a + sep + b, with_case=True)
            # 3-way limited
            for c in cores[:4]:
                if c == a or c == b:
                    continue
                add_phrase(phrases, f"{a} {b} {c}", with_case=True)

    stats["phrases_raw"] = len(phrases)

    # --- 4. Mirror transforms on a capped subset (prefer shorter / key) ---
    base_list = sorted(phrases, key=lambda s: (len(s), s))
    # take all <= 120 chars for mirrors; longer only reverse once
    mirrored = set()
    for s in base_list:
        if len(s) <= 120:
            for m in mirror_variants(s):
                add_phrase(mirrored, m, with_case=False, with_punct=False)
        elif len(s) <= 400:
            mirrored.add(s[::-1])
    phrases |= mirrored

    # --- 5. Token sandwich on strongest ~200 ---
    strong = []
    for s in key:
        strong.extend(case_variants(s))
    # also short ngrams from post first sentence
    first = post.split("\n\n")[0]
    fw = re.findall(r"\S+", first)
    for ng in list(ngrams(fw, 4))[:40]:
        strong.extend(case_variants(ng))
    strong = list(dict.fromkeys(strong))[:200]
    tokenized = set()
    for s in strong:
        for tok in ("9vw04", "9vwo4"):
            for sep in ("", " ", "_"):
                tokenized.add(tok + sep + s)
                tokenized.add(s + sep + tok)
                tokenized.add(tok + sep + s + sep + tok)
    phrases |= tokenized

    # --- 6. Light salt on ~50 strongest ---
    shortlist = list(dict.fromkeys(
        ["Brian", "brain", "brainwallet", "Just your Brian", "look in the mirror", "mirror",
         "9vw04", "9vwo4", "GemFinder", "I don't like rainbows", "rainbow table", "Shanks",
         "baby step giant step", "face value", "WIF", "private key",
         "Everything for the private key can be found within this message",
         "Nope just your Brian and everything in the post",
         "the spelling is incorrect on purpose", "overlook the obvious"]
        + [x.lower() for x in key[:20]]
    ))[:50]
    salted = set()
    for s in shortlist:
        for salt in ("Bitcoin", "WIF", "private key", "2024", "2025", "2026"):
            for sep in ("", " ", "_"):
                salted.add(salt + sep + s)
                salted.add(s + sep + salt)
    phrases |= salted

    # Dedupe empty / too long
    phrases = {p for p in phrases if p and len(p.encode("utf-8")) <= 2000}
    stats["phrases_unique"] = len(phrases)

    # Prefer author-literal: sort short first then medium
    ordered = sorted(phrases, key=lambda s: (0 if s in key or s.lower() in {k.lower() for k in key} else 1, len(s), s))

    # HMAC only for top ~100
    hmac_set = set()
    for s in key:
        hmac_set.update(case_variants(s))
    hmac_set.update(shortlist)
    hmac_list = list(hmac_set)[:100]

    print(f"unique phrases: {stats['phrases_unique']}", flush=True)

    # --- Hash + EC ---
    seen_digest = set()
    families = {
        "post_ngrams": 0, "hint_quotes": 0, "key_phrases": 0,
        "mirrors": 0, "token_wrap": 0, "salt": 0, "other": 0
    }
    # rough family tagging for report
    key_l = {k.lower() for k in key}
    for p in ordered:
        pl = p.lower()
        if "9vw04" in pl or "9vwo4" in pl:
            families["token_wrap"] += 1
        elif pl[::-1] in {x.lower() for x in ordered if len(x) < 80} and pl not in key_l:
            families["mirrors"] += 1
        elif any(k in pl for k in ("brian", "brain", "mirror", "shanks", "rainbow", "face value")):
            families["key_phrases"] += 1
        elif any(w in pl for w in ("bitcoin", "wif", "2024", "2025", "2026", "private key")) and len(p) < 60:
            families["salt"] += 1
        else:
            families["other"] += 1

    stop = False
    for p in ordered:
        if stop:
            break
        for hname, dig in hashes_basic(p):
            if dig in seen_digest:
                continue
            seen_digest.add(dig)
            if check_digest(dig, p, hname):
                stop = True
                break
            if stats["digests"] >= CAP_DIGESTS or stats["ec"] >= CAP_EC:
                stop = True
                break
        if stop:
            break
        if p in hmac_list or p.lower() in {x.lower() for x in hmac_list}:
            for hname, dig in hashes_hmac(p):
                if dig in seen_digest:
                    continue
                seen_digest.add(dig)
                if check_digest(dig, p, hname):
                    stop = True
                    break
                if stats["digests"] >= CAP_DIGESTS or stats["ec"] >= CAP_EC:
                    stop = True
                    break
        if stop:
            break

    elapsed = time.time() - t0
    summary = {
        "candidate_phrases_unique": stats["phrases_unique"],
        "hash_algos": ["sha256", "dsha", "sha512a", "sha512b", "sha3-256", "blake2b",
                       "hmac-sha256(9vw04|GemFinder|Brian) for top~100"],
        "digests_checked": stats["digests"],
        "ec_checks": stats["ec"],
        "hits": ("see SOLUTION.txt" if stats["hits"] else 0),
        "solution_written": SOLUTION.exists(),
        "elapsed_sec": round(elapsed, 2),
        "family_counts_approx": families,
        "author_hint_lines_extracted": len(author_lines),
        "cap": {"digests": CAP_DIGESTS, "ec": CAP_EC},
        "deliberately_not_swept": [
            "PBKDF2 / scrypt / Argon2",
            "BIP39 mnemonic derivation",
            "full cartesian product of all phrases × all salts",
            "grid digit streams as passphrases (prior passes)",
            "invented long essays not in author text",
        ],
        "top_phrase_families_covered": [
            "full post + sentences + 1-6 word n-grams (exact misspellings)",
            "archived author hint transcripts (blockquote text)",
            "Brian/brain/brainwallet/mirror/Shanks/rainbow/face-value/9vw04 cores",
            "2-3 word concatenations of cores",
            "mirror: full reverse / reverse words / reverse each word",
            "9vw04/9vwo4 prepend/append/sandwich on ~200 strong phrases",
            "light salts Bitcoin/WIF/private key/2024-2026 on ~50 shortlist",
            "HMAC-SHA256 with keys 9vw04/GemFinder/Brian on top ~100",
        ],
    }
    outp = ROOT / "clues/pass_brainwallet_phrases.json"
    json.dump(summary, open(outp, "w"), indent=2)
    print(json.dumps(summary, indent=2))
    if stats["hits"]:
        print("MATCH -> SOLUTION.txt written (secrets not printed)")
    else:
        print("NO MATCH")

if __name__ == "__main__":
    main()
