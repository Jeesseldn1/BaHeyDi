#!/usr/bin/env python3
"""HYP-010: Reverse rainbow-table LOOKUP (not another forward depth sweep).

Build endpoint tables from artifact-grounded plaintext space X with distinct
per-column reductions R_i (families A-E from item 34). For each target hash H*,
walk from each possible column position to an endpoint and look up the table;
on hit, regenerate the chain and EC/WIF-check intermediates.

Offline. Hits -> SOLUTION.txt (0600, gitignored). Never print secrets.
"""
from __future__ import annotations
import hashlib, json, os, re, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from coincurve import PublicKey, PrivateKey

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
LOG = ROOT / "clues/pass_hyp010_reverse_rainbow.json"
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER
MAX_L = 6
FAMILIES = ["A", "B", "C", "D", "E"]
HASHES = {"sha256": C.sha256, "dsha256": C.dsha}

seen_scalar: set[bytes] = set()
seen_wif: set[str] = set()
EC = EC_RAW = WIF_CHECKS = WIF_CHECKSUM_VALID = 0
HITS: list[dict] = []
WRITE_SOLUTION = True
N_REVERSE_WALKS = 0
N_TABLE_HITS = 0
N_REGENERATIONS = 0
REGEN_CAP = 5000


def write_sol(kind, material, tag):
    if not WRITE_SOLUTION:
        HITS.append({"kind": kind, "tag": tag, "selftest": True})
        return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    HITS.append({"kind": kind, "tag": tag})


def ec_int(v: int, tag: str) -> bool:
    global EC, EC_RAW
    v %= N
    if v == 0:
        return False
    EC_RAW += 1
    k = v.to_bytes(32, "big")
    if k in seen_scalar:
        return False
    seen_scalar.add(k)
    EC += 1
    if C.priv_matches(k):
        write_sol("priv32hex", k.hex(), tag)
        return True
    return False


def test_bytes_be_le(b: bytes, tag: str):
    if len(b) == 0:
        return
    # pad/truncate for int interpretation
    if len(b) >= 32:
        test_b = b[:32]
        ec_int(int.from_bytes(test_b, "big"), tag + "|BE32")
        ec_int(int.from_bytes(test_b, "little"), tag + "|LE32")
        if len(b) > 32:
            ec_int(int.from_bytes(b[-32:], "big"), tag + "|BEtail")
    else:
        ec_int(int.from_bytes(b, "big"), tag + "|BE")
        ec_int(int.from_bytes(b, "little"), tag + "|LE")
    # also sha256/dsha of the bytes as scalar
    ec_int(int.from_bytes(C.sha256(b), "big"), tag + "|sha")
    ec_int(int.from_bytes(C.dsha(b), "big"), tag + "|dsha")


def b58_int(s: str):
    n = 0
    for ch in s:
        if ch not in C.B58SET:
            return None
        n = n * 58 + C.BASE58.index(ch)
    return n


def reduce_(fam: str, h: bytes, i: int) -> bytes:
    if fam == "A":
        return ((int.from_bytes(h, "big") + i) % N).to_bytes(32, "big")
    if fam == "B":
        return ((int.from_bytes(h, "big") + i) % N).to_bytes(32, "little")
    if fam == "C":
        k = i % 32
        return h[k:] + h[:k]
    if fam == "D":
        hx = h.hex()
        s = i % len(hx)
        return bytes.fromhex((hx + hx)[s:s + 64])
    if fam == "E":
        b = C.b58encode(h) or "1"
        bb = b
        while len(bb) < len(b) + 52:
            bb += b
        s = i % len(b)
        return bb[s:s + 52].encode("ascii")
    raise ValueError(fam)


def test_reduced(fam: str, x: bytes, tag: str):
    global WIF_CHECKS, WIF_CHECKSUM_VALID
    test_bytes_be_le(x, tag + "|x")
    if fam == "E":
        try:
            W = x.decode("ascii")
        except UnicodeDecodeError:
            return
        if W not in seen_wif:
            seen_wif.add(W)
            WIF_CHECKS += 1
            payload = C.b58check_valid(W)
            if payload is not None:
                WIF_CHECKSUM_VALID += 1
            if C.wif_candidate_matches(W):
                write_sol("wif", W, tag + "|x|wif")
        dv = b58_int(W)
        if dv is not None:
            ec_int(dv, tag + "|x|b58int")
        # also sliding 52-windows if longer (not for E reduce which is already 52)
        if len(W) >= 52:
            for off in range(0, min(1, len(W) - 51)):
                w = W[off:off + 52]
                if w not in seen_wif:
                    seen_wif.add(w)
                    WIF_CHECKS += 1
                    if C.wif_candidate_matches(w):
                        write_sol("wif", w, tag + f"|win{off}")


def build_plaintext_space() -> dict[str, bytes]:
    """Finite artifact-grounded X. Returns name -> bytes."""
    X: dict[str, bytes] = {}
    def add(name, s):
        if isinstance(s, str):
            s = s.encode("utf-8")
        if name not in X:
            X[name] = s

    post = (ROOT / "clues/post_2024-12-21.txt").read_text(encoding="utf-8")
    add("post_full", post)
    lines = [ln for ln in post.splitlines() if ln.strip()]
    for i, ln in enumerate(lines):
        add(f"post_line{i}", ln)
    para = lines[0] if lines else post
    add("post_para", para)
    # sentences (rough)
    for i, sent in enumerate(re.split(r"(?<=[.])\s+", para)):
        if sent.strip():
            add(f"post_sent{i}", sent.strip())
    # first sentence / chance clause
    if "chance" in para:
        # from 'I want to have you all the chance...' to end of that sentence-ish
        idx = para.find("I want to have")
        if idx >= 0:
            add("chance_clause", para[idx: para.find(".", idx) + 1] if "." in para[idx:] else para[idx:])
    # words
    words = re.findall(r"[A-Za-z0-9'≈$.,⬇️]+", post)
    for w in words:
        add(f"word:{w}", w)
    # word bigrams/trigrams limited
    wclean = re.findall(r"[A-Za-z0-9]+", post)
    for n in (2, 3, 4, 5, 6):
        for i in range(len(wclean) - n + 1):
            phrase = " ".join(wclean[i:i + n])
            add(f"ng{n}:{i}", phrase)

    ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
    OMIT = "SIGFEDCAPNQXLHKJMBORZ"
    OMIT_NO_O = "SIGFEDCAPNQXLHKJMBRZ"  # without the letter that would be O if present — O is omitted from alphabet? Wait omitted IS the missing letter per row
    # omitted string as published
    add("ORDER", ORDER)
    add("omitted", OMIT)
    add("omitted_plus_TUVWY", OMIT + "TUVWY")
    add("helix", "10219675314392290314")
    MASK36 = "******9vw04********************9vw04"
    add("mask36", MASK36)
    add("token", "9vw04")
    add("token_o", "9vwo4")
    add("token_O", "9vwO4")
    add("address", C.TARGET)
    add("pub_hex", C.TARGET_PUB.hex())
    add("hash160_hex", C.TARGET_HASH160.hex())

    # figure words from Wikipedia rainbow diagram (item 34 STARTS)
    for name, s in {
        "fig_wikipedia": "wikipedia",
        "fig_abcdefgh": "abcdefgh",
        "fig_passwd": "passwd",
        "fig_pass_wd": "pass wd",
        "fig_password": "password",
        "fig_rootroot": "rootroot",
        "fig_myname": "myname",
        "fig_linux23": "linux23",
        "fig_secret": "secret",
        "fig_jimbo": "jimbo",
        "fig_bernie": "bernie",
        "fig_zurich": "zurich",
        "fig_culture": "culture",
        "fig_crypto": "crypto",
    }.items():
        add(name, s)

    # UTXO sats
    for amt in ("2020760", "1928356", "92404"):
        add(f"sats:{amt}", amt)

    # block 138725
    blk = json.loads((ROOT / "clues/sources/bitcoin_block_138725.json").read_text())
    add("block_height", str(blk["height"]))
    add("block_hash", blk["id"])
    add("block_merkle", blk["merkle_root"])
    add("block_time", str(blk["timestamp_unix"]))

    # privatekeys page distinctive strings
    pkpage = (ROOT / "clues/sources/privatekeys_pw_9vw04_2026-12-11.txt").read_text(encoding="utf-8")
    add("pkpage_full", pkpage)
    for s in ("Gem Finder's 9vw04 Puzzle", "privatekeys.pw", "0.0202076",
              "1,928,356", "92,404", "2,020,760"):
        add(f"pk:{s}", s)

    # Kryo FEDCAP
    add("FEDCAP", "FEDCAP")
    add("fedcap", "fedcap")

    # prefixed variants for a shortlist of core starts
    core = ["9vw04", ORDER, OMIT, "10219675314392290314", MASK36, "wikipedia",
            "passwd", "password", "92404", "1928356", "2020760", "FEDCAP", para[:80]]
    for c in core:
        add(f"pipe:{c[:20]}", f"9vw04|{c}")
        add(f"suffix:{c[:20]}", f"{c}|9vw04")

    return X


def reduce_endpoint_key(x: bytes) -> bytes:
    """Canonical key for endpoint table (hash of raw bytes)."""
    return C.sha256(b"EP|" + x)


def build_tables(X: dict[str, bytes], depths=(3, 6)):
    """endpoint_key -> list of (start_name, start_bytes, fam, hname, L)."""
    tables = {L: {} for L in depths}
    n_endpoints = 0
    for sname, start in X.items():
        for hname, H in HASHES.items():
            for fam in FAMILIES:
                for L in depths:
                    x = start
                    for i in range(1, L + 1):
                        h = H(x)
                        x = reduce_(fam, h, i)
                    ek = reduce_endpoint_key(x)
                    tables[L].setdefault(ek, []).append((sname, start, fam, hname, L))
                    n_endpoints += 1
    return tables, n_endpoints


def regenerate_and_test(start: bytes, fam: str, hname: str, L: int, tag_prefix: str, target_h: bytes | None):
    """Replay chain; EC-test all h_i and x_i; if target_h given, confirm membership."""
    global N_REGENERATIONS
    N_REGENERATIONS += 1
    if N_REGENERATIONS > REGEN_CAP:
        return False
    H = HASHES[hname]
    x = start
    found_target = (target_h is None)
    for i in range(1, L + 1):
        h = H(x)
        if target_h is not None and h == target_h:
            found_target = True
        test_bytes_be_le(h, f"{tag_prefix}|regen|i{i}|h")
        x = reduce_(fam, h, i)
        test_reduced(fam, x, f"{tag_prefix}|regen|i{i}")
    return found_target


def reverse_lookup(Hstar: bytes, tables, depths, tag: str):
    """Classic rainbow reverse walk for each column position."""
    global N_REVERSE_WALKS, N_TABLE_HITS
    for L in depths:
        for hname, H in HASHES.items():
            # Only walk with matching hash family used to build table;
            # we built both sha and dsha tables mixed by hname in entries.
            for fam in FAMILIES:
                for k in range(1, L + 1):
                    N_REVERSE_WALKS += 1
                    # assume Hstar == h_k; apply R_k .. R_L
                    cur_h = Hstar
                    x = None
                    for i in range(k, L + 1):
                        x = reduce_(fam, cur_h, i)
                        if i < L:
                            cur_h = H(x)
                    assert x is not None
                    ek = reduce_endpoint_key(x)
                    entries = tables[L].get(ek, [])
                    for sname, start, efam, ehname, eL in entries:
                        if efam != fam or ehname != hname or eL != L:
                            continue
                        N_TABLE_HITS += 1
                        regenerate_and_test(
                            start, fam, hname, L,
                            f"{tag}|L{L}|{fam}|{hname}|k{k}|start:{sname}",
                            Hstar,
                        )


def target_hashes() -> dict[str, bytes]:
    """Public target digests H* to search for."""
    out = {}
    out["TARGET_HASH160"] = C.TARGET_HASH160  # 20 bytes — special handling
    out["SHA256_TARGET_PUB"] = C.sha256(C.TARGET_PUB)
    out["DSHA_TARGET_PUB"] = C.dsha(C.TARGET_PUB)
    # uncompressed pub
    pub_u = PublicKey(C.TARGET_PUB).format(compressed=False)
    out["SHA256_UNCOMP_PUB"] = C.sha256(pub_u)
    out["HASH160_COMP_PUB"] = C.hash160(C.TARGET_PUB)  # == TARGET_HASH160
    out["HASH160_UNCOMP_PUB"] = C.hash160(pub_u)

    post = (ROOT / "clues/post_2024-12-21.txt").read_bytes()
    out["SHA256_POST"] = C.sha256(post)
    out["DSHA_POST"] = C.dsha(post)
    para = post.splitlines()[0]
    out["SHA256_PARA"] = C.sha256(para)
    out["DSHA_PARA"] = C.dsha(para)

    pkpage = (ROOT / "clues/sources/privatekeys_pw_9vw04_2026-12-11.txt").read_bytes()
    out["SHA256_PKPAGE"] = C.sha256(pkpage)
    out["HASH160_PKPAGE"] = C.hash160(pkpage)

    for name, s in [
        ("SHA256_9vw04", b"9vw04"),
        ("SHA256_mask36", b"******9vw04********************9vw04"),
        ("SHA256_ORDER", b"TUVWYZROBMJKHLXQNPACDEFGIS"),
        ("SHA256_helix", b"10219675314392290314"),
        ("SHA256_FEDCAP", b"FEDCAP"),
        ("SHA256_92404", b"92404"),
    ]:
        out[name] = C.sha256(s)
        out[name.replace("SHA256", "DSHA")] = C.dsha(s)
    return out


# -------------------- SELF-TEST --------------------
WRITE_SOLUTION = False
planted = C.dsha(b"gemfinder-hyp010-reverse-selftest")
ppk = PrivateKey(planted)
_real = (C.TARGET_PUB, C.TARGET_HASH160)
C.TARGET_PUB = ppk.public_key.format(compressed=True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)

selftest = {}
# Build tiny table with known start; plant H* = h_2 of a chain, reverse-find it
tiny_X = {"seed": b"hyp010-seed"}
tiny_tables, _ = build_tables(tiny_X, depths=(3,))
# compute h_2 of family A sha256 L=3
x = b"hyp010-seed"
H = C.sha256
h1 = H(x); x1 = reduce_("A", h1, 1)
h2 = H(x1); x2 = reduce_("A", h2, 2)
h3 = H(x2); x3 = reduce_("A", h3, 3)
# reverse lookup h2
before_hits = len(HITS)
# also inject planted into regeneration path by testing planted directly
ec_int(int.from_bytes(planted, "big"), "selftest|direct")
selftest["planted_direct_detected"] = any(h.get("tag", "").startswith("selftest|direct") for h in HITS)
# reverse walk should find table hit for h2
N_TABLE_HITS = 0
reverse_lookup(h2, tiny_tables, (3,), "selftest")
selftest["reverse_table_hit_for_h2"] = N_TABLE_HITS > 0
# endpoint of chain is in table
ek = reduce_endpoint_key(x3)
selftest["endpoint_in_table"] = ek in tiny_tables[3]
# negative
selftest["negative_random_rejected"] = not C.priv_matches(C.dsha(b"nope"))
# reduction unit
_h = C.sha256(b"unit")
selftest["C_rot"] = reduce_("C", _h, 3) == _h[3:] + _h[:3]

C.TARGET_PUB, C.TARGET_HASH160 = _real
HITS.clear(); seen_scalar.clear(); seen_wif.clear()
EC = EC_RAW = WIF_CHECKS = WIF_CHECKSUM_VALID = 0
N_REVERSE_WALKS = N_TABLE_HITS = N_REGENERATIONS = 0
REGEN_CAP = 5000
WRITE_SOLUTION = True
SELFTEST_PASS = all(selftest.values())
print("SELF-TEST", "PASS" if SELFTEST_PASS else "FAIL", json.dumps(selftest))
if not SELFTEST_PASS:
    sys.exit(1)

# -------------------- MAIN --------------------
X = build_plaintext_space()
# dedupe by content (keep first name)
by_content: dict[bytes, str] = {}
for name, val in X.items():
    by_content.setdefault(val, name)
X_final = {name: val for val, name in by_content.items()}

depths = (1, 2, 3, 4, 5, 6)
print(f"Building tables: |X|={len(X_final)} depths={depths} families={FAMILIES} hashes={list(HASHES)}")
tables, n_ep = build_tables(X_final, depths=depths)
print(f"Endpoints stored (with mult): {n_ep}")

# Direct brainwallet pass over X (hash of plaintext as scalar) — part of reverse reading
for sname, start in X_final.items():
    test_bytes_be_le(start, f"direct|{sname}|raw")
    for hname, H in HASHES.items():
        h = H(start)
        test_bytes_be_le(h, f"direct|{sname}|{hname}")

Hstars = target_hashes()
# document hex (public)
Hstars_hex = {k: v.hex() for k, v in Hstars.items()}

# Reverse lookup for each 32-byte H*
for tname, Hstar in Hstars.items():
    if len(Hstar) != 32:
        # For 20-byte HASH160: try as if padded / also search whether any chain h_i hashes to it via ripemd
        # Check hash160 of each start and of sha256(start)
        for sname, start in X_final.items():
            if C.hash160(start) == Hstar:
                test_bytes_be_le(start, f"h160preimage|{tname}|{sname}")
            if C.hash160(C.sha256(start)) == Hstar:
                test_bytes_be_le(C.sha256(start), f"h160sha_pre|{tname}|{sname}")
        # Also pad to 32 with zeros left/right and reverse-lookup
        for padname, padded in [
            ("leftpad", b"\x00" * 12 + Hstar),
            ("rightpad", Hstar + b"\x00" * 12),
            ("sha256_of_h160", C.sha256(Hstar)),
        ]:
            reverse_lookup(padded, tables, depths, f"{tname}|{padname}")
        continue
    reverse_lookup(Hstar, tables, depths, tname)

# Mouthwash two readings explicitly already covered:
# SHA256_POST / DSHA_POST and SHA256_TARGET_PUB / TARGET_HASH160

sol_exists = SOLUTION.exists() and SOLUTION.stat().st_size > 0
result = {
    "hyp": "HYP-010",
    "title": "Reverse rainbow-table lookup",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "offline": True,
    "self_test": {"pass": SELFTEST_PASS, **selftest},
    "n_plaintexts_raw": len(X),
    "n_plaintexts_dedup": len(X_final),
    "plaintext_names_sample": sorted(X_final.keys())[:40],
    "depths": list(depths),
    "families": FAMILIES,
    "hashes": list(HASHES),
    "n_endpoints_mult": n_ep,
    "target_hashes_hex": Hstars_hex,
    "n_reverse_walks": N_REVERSE_WALKS,
    "n_table_hits": N_TABLE_HITS,
    "n_regenerations": N_REGENERATIONS,
    "totals": {
        "ec_unique": EC,
        "ec_raw": EC_RAW,
        "wif_checksum_checks": WIF_CHECKS,
        "wif_checksum_valid": WIF_CHECKSUM_VALID,
        "hits": len(HITS),
    },
    "hit_tags": HITS,
    "solution_file_nonempty": sol_exists,
    "verdict": "HIT" if HITS else "MISS — reverse lookup over artifact X produced 0 pubkey/WIF matches",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("n_plaintexts_dedup", "n_endpoints_mult", "n_reverse_walks", "n_table_hits", "n_regenerations", "totals", "solution_file_nonempty", "verdict")}, indent=2))
