#!/usr/bin/env python3
"""Offline research verification: Expert constructions #1 (rainbow-table lookup diagnostic),
#4 (announcement positional encoding), gated #3 (WIF wrapper), and the gate for #2/#5
(is an independent reduction function / finite lookup table specified in the archive?).

Verifies 32-byte candidate scalars against the already-published compressed pubkey /
HASH160 of bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v. Writes SOLUTION.txt (0600) only
on an exact match; never prints a secret. Literal ASCII '0' in '9vw04' is preserved.
"""
import json, os, re, sys, hashlib
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = "/workspace/gemfinder"
OUT = f"{ROOT}/clues/pass_rainbow_lookup_words.json"
SOL = f"{ROOT}/SOLUTION.txt"
POST = f"{ROOT}/clues/post_2024-12-21.txt"
SRC = f"{ROOT}/clues/sources"

TOKEN = b"9vw04"
MASK = "******9vw04********************9vw04"
assert len(MASK) == 36 and MASK.index(TOKEN.decode()) == 6 and MASK.rindex(TOKEN.decode()) == 31
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
HELIX = "10219675314392290314"
ADDRESS = C.TARGET

post_bytes = open(POST, "rb").read()
post_text = post_bytes.decode("utf-8")
lines = post_text.split("\n")
PARA = lines[0]
assert PARA.startswith("Today I wanted") and PARA.endswith("within this message.")
assert "\u2019" in PARA and "\u2248" in PARA

seen = {}; dup_log = []; stats = {"digests": 0, "ec": 0, "dups": 0}
hit = None

def ec_check(tag, k32):
    global hit
    if len(k32) != 32:
        return False
    if k32 in seen:
        stats["dups"] += 1; dup_log.append({"tag": tag, "first_tag": seen[k32]}); return False
    seen[k32] = tag; stats["digests"] += 1
    if not (1 <= int.from_bytes(k32, "big") < C.N_ORDER):
        return False
    stats["ec"] += 1
    if C.priv_matches(k32):
        if hit is None:
            hit = tag
            fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "w") as f:
                f.write(C.priv_to_wif_c(k32) + "\n")
            os.chmod(SOL, 0o600)
        return True
    return False

# =====================================================================
# GATE for constructions 2 and 5
# =====================================================================
gate_terms = re.compile(r"reduc|lookup|rainbow table|endpoint|precomput|key.?value|dictionary|chain length", re.I)
gate_hits = []
scan_files = sorted(os.path.join(SRC, f) for f in os.listdir(SRC) if f.endswith(".md"))
scan_files += [f"{ROOT}/clues/9vw04.ts", POST]
for p in scan_files:
    txt = open(p, encoding="utf-8").read()
    for ln_no, ln in enumerate(txt.split("\n"), 1):
        # ignore archival boilerplate about the record/provenance and screenshot captions'
        # file paths; keep author transcript lines and headings
        if gate_terms.search(ln):
            gate_hits.append({"file": os.path.relpath(p, ROOT), "line": ln_no, "text": ln.strip()[:220]})

gate = {
    "question": "Does any independent source in the archive specify a reduction function R() or a finite key->value lookup table?",
    "scanned": [os.path.relpath(p, ROOT) for p in scan_files],
    "keyword_hits": gate_hits,
    "assessment": [
        "Author text mentions rainbows only as 'I don’t really like rainbows' / 'I don’t like rainbows is a hit' and 'the main thing is utility of the repeated hints “🌈”'. No operation, alphabet, chain length or reduction rule is stated.",
        "table.jpg (Nov 24 2026) is a rainbow-painted table with a white plate bearing '#': a decorative/pun image (rainbow TABLE + # = hash/number). Earlier OCR (Pass 2026-12-07q) found only '#', '77F', 'Z7F7' (noise). It contains no tabulated key->value entries.",
        "Prior 'lookup' uses of the 21x25 Cayley grid (tiny lookup maps; first-hit Cayley walks; P2 hash->grid reduction chain) were researcher-defined rules, not author-specified ones, and are already exhausted.",
        "The Jan 2 mask '******9vw04********************9vw04' labels the endpoints only as 'private key example' characters; it defines no hash or reduction step.",
    ],
    "construction_2_two_token_rainbow_chain": "REJECTED — no independent reduction function in the archive.",
    "construction_5_reverse_lookup_direction": "REJECTED — no finite independently specified table in the archive.",
}

# =====================================================================
# Construction 1 — rainbow-table lookup diagnostic
# =====================================================================
words = PARA.split()
sents = re.split(r"(?<=\.) (?=[A-Z])", PARA)
assert len(sents) == 5 and " ".join(sents) == PARA

frags = []  # (label, text)
def add(label, text):
    frags.append((label, text))

add("paragraph", PARA)
for i, s in enumerate(sents):
    add(f"sentence{i+1}", s)
for n in range(1, 6):
    add(f"first{n}_sentences", " ".join(sents[:n]))
for i, w in enumerate(words):
    add(f"word{i}", w)
for k in range(2, 7):
    for i in range(len(words) - k + 1):
        add(f"wordgroup{k}@{i}", " ".join(words[i:i + k]))
add("everything_sentence", sents[4])
add("chance_clause_sentence", sents[3])
add("chance_phrase", "have you all the chance")
add("token", "9vw04")
add("mask", MASK)
for i, ln in enumerate(lines):
    if ln:
        add(f"post_line{i}", ln)

# dedupe by exact text, keeping labels
uniq = {}
for lab, t in frags:
    uniq.setdefault(t, []).append(lab)

# lookup targets (published witness values)
H160_HEX = C.TARGET_HASH160.hex()
sha_addr = C.sha256(ADDRESS.encode())
table_keys = {
    "TARGET_HASH160_hex": H160_HEX,
    "TARGET_HASH160_hex_upper": H160_HEX.upper(),
    "address": ADDRESS,
    "#TARGET_HASH160_hex": "#" + H160_HEX,
    "#address": "#" + ADDRESS,
    "TARGET_PUB_hex": C.TARGET_PUB.hex(),
}
artifacts = {
    "helix": HELIX,
    "omitted": OMITTED,
    "omitted_no_O": OMITTED.replace("O", ""),
    "ORDER": ORDER,
    "mask": MASK,
}
grid_rows, _c, _m = C.load_grid()
artifacts["grid_flat_pairs_as_rendered"] = "".join(grid_rows)

c1_diag = []
c1_counts = {"fragments_generated": len(frags), "fragments_unique": len(uniq)}
family_counts = {}
for lab, _t in frags:
    fam = re.sub(r"\d+(@\d+)?$", "", lab)
    family_counts[fam] = family_counts.get(fam, 0) + 1
c1_counts["by_family"] = family_counts

ec_before = stats["ec"]
for t, labels in uniq.items():
    F = t.encode("utf-8")
    H = C.sha256(F)
    Hh = H.hex()
    h160F = C.hash160(F).hex()
    ripH = hashlib.new("ripemd160", H).digest().hex()
    h160H = C.hash160(H).hex()
    d = {
        "labels": labels,
        "fragment": t,
        "sha256": Hh,
        "H_first20_eq_TARGET_HASH160": H[:20] == C.TARGET_HASH160,
        "H_last20_eq_TARGET_HASH160": H[12:] == C.TARGET_HASH160,
        "H_eq_sha256_address": H == sha_addr,
        "H_first20_eq_sha256_address_first20": H[:20] == sha_addr[:20],
        "RIPEMD160_H_eq_TARGET_HASH160": ripH == H160_HEX,
        "HASH160_F_eq_TARGET_HASH160": h160F == H160_HEX,
        "HASH160_H_eq_TARGET_HASH160": h160H == H160_HEX,
        "fragment_eq_table_key": [k for k, v in table_keys.items() if t == v],
        "fragment_is_published_address": t == ADDRESS,
        "sha256hex_eq_table_key": [k for k, v in table_keys.items() if Hh == v],
        "hash160F_hex_eq_table_key": [k for k, v in table_keys.items() if h160F == v],
    }
    # substring diagnostics: artifact inside hash hex, or hash hex inside artifact
    sub = {}
    for an, av in artifacts.items():
        a = av.lower()
        if a in Hh:
            sub[f"{an}_in_sha256hex"] = True
        if a in h160F:
            sub[f"{an}_in_hash160Fhex"] = True
        if len(av) >= len(Hh) and Hh in a:
            sub[f"sha256hex_in_{an}"] = True
    # longest common substring between sha256 hex and each artifact (lower bound diagnostic)
    def lcs(a, b):
        best = 0
        prev = [0] * (len(b) + 1)
        for i in range(1, len(a) + 1):
            cur = [0] * (len(b) + 1)
            for j in range(1, len(b) + 1):
                if a[i - 1] == b[j - 1]:
                    cur[j] = prev[j - 1] + 1
                    best = max(best, cur[j])
            prev = cur
        return best
    d["lcs_sha256hex_vs_artifact"] = {an: lcs(Hh, av.lower()) for an, av in artifacts.items()}
    d["artifact_substring_hits"] = sub
    c1_diag.append(d)

    # EC: documented scalar transforms only
    ec_check(f"C1/{labels[0]}/sha", H)
    ec_check(f"C1/{labels[0]}/dsha", C.dsha(F))
    ec_check(f"C1/{labels[0]}/pre_pipe", C.sha256(TOKEN + b"|" + F))
    ec_check(f"C1/{labels[0]}/post_pipe", C.sha256(F + b"|" + TOKEN))
c1_ec = stats["ec"] - ec_before

diag_flags = ["H_first20_eq_TARGET_HASH160", "H_last20_eq_TARGET_HASH160", "H_eq_sha256_address",
              "H_first20_eq_sha256_address_first20", "RIPEMD160_H_eq_TARGET_HASH160",
              "HASH160_F_eq_TARGET_HASH160", "HASH160_H_eq_TARGET_HASH160"]
c1_diag_hits = {f: [d["labels"] for d in c1_diag if d[f]] for f in diag_flags}
c1_diag_hits["fragment_eq_table_key"] = [d["labels"] for d in c1_diag if d["fragment_eq_table_key"]]
c1_diag_hits["sha256hex_eq_table_key"] = [d["labels"] for d in c1_diag if d["sha256hex_eq_table_key"]]
c1_diag_hits["artifact_substring_hits"] = [{"labels": d["labels"], "hits": d["artifact_substring_hits"]}
                                           for d in c1_diag if d["artifact_substring_hits"]]
lcs_max = {}
for an in artifacts:
    best = max(c1_diag, key=lambda d: d["lcs_sha256hex_vs_artifact"][an])
    lcs_max[an] = {"max_lcs": best["lcs_sha256hex_vs_artifact"][an], "labels": best["labels"],
                   "artifact_len": len(artifacts[an])}

# =====================================================================
# Construction 4 — announcement positional encoding
# =====================================================================
records = [{"word_index_0b": i, "word": w, "char_count": len(w), "first_char": w[0], "last_char": w[-1]}
           for i, w in enumerate(words)]
lengths = [r["char_count"] for r in records]
streams = {
    "word_lengths_decimal_concat": "".join(str(x) for x in lengths),
    "word_lengths_bytes": bytes(lengths),
    "first_chars_concat": "".join(r["first_char"] for r in records),
    "last_chars_concat": "".join(r["last_char"] for r in records),
}
# nonstandard spelling/grammar in the announcement only: 'have' (word 22, 0-based) in
# "I want to have you all the chance" (non-idiomatic; expected give/offer).
anom_idx = [i for i, w in enumerate(words) if w == "have"]
assert anom_idx == [22]
anom_1b = [i + 1 for i in anom_idx]
streams["anomaly_word_indices_0based_ascii"] = ",".join(map(str, anom_idx))
streams["anomaly_word_indices_1based_ascii"] = ",".join(map(str, anom_1b))
streams["anomaly_word_indices_0based_bytes"] = bytes(anom_idx)
# punctuation-boundary observation (not a word-level stream): no punctuation between
# "$2,000.00" and "best" in sentence 4 (run-on). Recorded, not hashed as a separate family.
runon = "0.00 best" in PARA

tokenizer = ("whitespace split of the announcement paragraph (post line 0, file bytes decoded UTF-8); "
             "punctuation kept attached to words (e.g. 'special.', 'I’ve' with U+2019, '$2,000.00', '≈'); "
             "char_count = Unicode code points")

def tok_positions(s):
    return [m.start() for m in re.finditer("(?=9vw04)", s)]

c4 = {"tokenizer": tokenizer, "n_words": len(words), "records": records,
      "anomaly_words": {"0based": anom_idx, "1based": anom_1b,
                        "note": "'have' in 'I want to have you all the chance'. Brian is not in the announcement (later hint, Jan 9). "
                                "Sentence 4 also runs on without punctuation between '$2,000.00' and 'best' (boundary between word 32 and 33) — recorded only."},
      "runon_observed": runon,
      "streams": {}, "dual_token_explanation": {}}
ec_before = stats["ec"]
for name, S in streams.items():
    Sb = S if isinstance(S, bytes) else S.encode("utf-8")
    disp = Sb.decode("utf-8", "replace") if not isinstance(S, bytes) else S.hex()
    info = {"value": disp, "len_bytes": len(Sb), "is_bytes_stream": isinstance(S, bytes),
            "len_chars": None if isinstance(S, bytes) else len(S),
            "non_base58_chars": None if isinstance(S, bytes) else sorted(set(c for c in S if c not in C.B58SET))}
    info["len_is_52"] = len(Sb) == 52
    info["b58check_valid_wif"] = False
    if not isinstance(S, bytes) and len(S) == 52:
        info["b58check_valid_wif"] = C.wif_candidate_matches(S)
    # also the UTF-8 byte string read as latin-1 chars (same length as bytes)
    if len(Sb) == 52:
        info["utf8_bytes_len_52"] = True
        info["utf8_bytes_all_base58"] = all(chr(b) in C.B58SET for b in Sb)
    pos = tok_positions(disp)
    info["literal_9vw04_positions"] = pos
    info["mask_offsets_6_31_slice"] = [disp[6:11], disp[31:36]] if len(disp) >= 36 else None
    c4["streams"][name] = info
    ec_check(f"C4/{name}/sha", C.sha256(Sb))
    ec_check(f"C4/{name}/dsha", C.dsha(Sb))
    ec_check(f"C4/{name}/pre_pipe", C.sha256(TOKEN + b"|" + Sb))
c4_ec = stats["ec"] - ec_before

any_dual = any(len(v["literal_9vw04_positions"]) >= 2 for v in c4["streams"].values())
offset_match = any(v["mask_offsets_6_31_slice"] == ["9vw04", "9vw04"] for v in c4["streams"].values() if v["mask_offsets_6_31_slice"])
c4["dual_token_explanation"] = {
    "explains_dual_9vw04": bool(any_dual or offset_match),
    "reason": ("No predeclared stream contains the literal token '9vw04' even once (word-length and anomaly-index streams are digits/commas only; "
               "first/last-char streams have no '9' or 'v'), and the slices at the mask's token offsets 6 and 31 are not '9vw04'. "
               "The single announcement anomaly ('have', word 22) is one index, not a repeated five-character pattern. "
               "So these streams do not independently explain why the five token characters recur twice.")
              if not (any_dual or offset_match) else "See stream positions.",
}

# =====================================================================
# Construction 3 — WIF wrapper (gated)
# =====================================================================
star_removed = MASK.replace("*", "")
fields = {"prefix_stars": MASK[:6], "token1": MASK[6:11], "middle_stars": MASK[11:31], "token2": MASK[31:36]}
ops = {
    "remove_all_stars": star_removed,
    "reverse": MASK[::-1],
    "fields_concat_tokens_only": fields["token1"] + fields["token2"],
    "fields_concat_nonstar": fields["token1"] + fields["token2"],
}
# scan archive text for any pre-existing string whose [A-Za-z0-9*] run contains the mask
# with the gap-25 dual-token structure and is longer than 36 (a candidate wrapper source)
mask_runs = []
for root, dirs, fs in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in (".venv", "npmpkg", "__pycache__")]
    for f in fs:
        p = os.path.join(root, f)
        try:
            s = open(p, encoding="utf-8").read()
        except Exception:
            continue
        s2 = s.replace("\\*", "*")  # markdown-escaped stars in sources/*.md
        for m in re.finditer(re.escape(MASK), s2):
            a, b = m.start(), m.end()
            while a > 0 and (s2[a - 1].isalnum() or s2[a - 1] == "*"):
                a -= 1
            while b < len(s2) and (s2[b].isalnum() or s2[b] == "*"):
                b += 1
            mask_runs.append({"file": os.path.relpath(p, ROOT), "run_len": b - a})
longer = [r for r in mask_runs if r["run_len"] > 36]
c3 = {
    "mask": MASK, "mask_len": len(MASK), "fields": {k: {"value": v, "len": len(v)} for k, v in fields.items()},
    "allowed_ops_results": {k: {"value": v, "len": len(v)} for k, v in ops.items()},
    "length_argument": "All allowed ops (prefix/suffix removal, fixed-width field separation, reversal) are non-expanding; "
                       "the mask is 36 chars, so none can produce a 52-char WIF. Star removal leaves '9vw049vw04' (10 chars).",
    "independent_wrapper_boundary_in_archive": False,
    "mask_occurrences_scanned": len(mask_runs),
    "mask_occurrences_in_longer_run": longer,
    "result": ("SKIP — no wrapper source string: every archive occurrence of the mask is exactly the 36-char mask "
               "(no surrounding characters extend it toward 52), and no artifact defines a wrapper boundary.")
              if not longer else "Found longer runs — inspect.",
    "ec": 0,
}

for dd in c1_diag:
    if dd["fragment_is_published_address"]:
        dd["trivial_note"] = ("TRIVIAL: this post line is the published address itself, so SHA256(F) == SHA256(address) "
                              "and F == table key 'address' hold by identity; not a lookup discovery.")
res = {"duplicate_digests": dup_log,
    "framing": "offline research verification: digest/scalar vs published compressed pubkey (Gem Finder 9vw04)",
    "targets": {"pub_compressed": C.TARGET_PUB.hex(), "hash160": H160_HEX, "address": ADDRESS},
    "gate_2_5": gate,
    "construction_1": {
        "fragment_counts": c1_counts,
        "scalar_transforms": ["SHA256(F)", "SHA256(SHA256(F))", "SHA256('9vw04|'+F)", "SHA256(F+'|9vw04')"],
        "ec": c1_ec,
        "diagnostic_hits": c1_diag_hits,
        "lcs_max_sha256hex_vs_artifacts": lcs_max,
        "fragments": c1_diag,
    },
    "construction_4": dict(c4, ec=c4_ec),
    "construction_3": c3,
    "totals": stats,
    "hit": hit,
    "solution_written": hit is not None,
}
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)

print("GATE keyword hits:", len(gate_hits))
for g in gate_hits:
    print("  ", g["file"], g["line"], g["text"][:140])
print("C1 fragments generated/unique:", c1_counts["fragments_generated"], c1_counts["fragments_unique"], family_counts)
print("C1 EC:", c1_ec)
print("C1 diag hits:", {k: v for k, v in c1_diag_hits.items()})
print("C1 lcs max:", lcs_max)
print("C4 streams:")
for k, v in c4["streams"].items():
    print("  ", k, v)
print("C4 dual-token:", c4["dual_token_explanation"]["explains_dual_9vw04"], "| EC:", c4_ec)
print("C3:", c3["result"], "mask occurrences:", len(mask_runs))
print("TOTALS:", stats, "hit:", hit)
