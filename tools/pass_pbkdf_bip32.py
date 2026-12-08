#!/usr/bin/env python3
"""Verify digest vs published pubkey: Hypothesis A (PBKDF2 / BIP39-shaped KDF with
artifact-derived passwords and literal `9vw04` salt) and Hypothesis B (misspelling
edit positions / op codes as BIP32 derivation-path indices). Offline.

Writes compressed WIF to SOLUTION.txt (0600) only on an exact published-pubkey match;
never prints or logs the secret."""
import difflib, hashlib, hmac, json, os, sys
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
from coincurve import PrivateKey

ROOT = "/workspace/gemfinder"
OUT = f"{ROOT}/clues/pass_pbkdf_bip32.json"
SOL = f"{ROOT}/SOLUTION.txt"
TOKEN = b"9vw04"          # literal ASCII zero
HELIX = "10219675314392290314"
OM = "SIGFEDCAPNQXLHKJMBORZ"
OM_NO_O = OM.replace("O", "")
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
MASK = "******9vw04********************9vw04"
assert len(MASK) == 36 and len(HELIX) == 20 and len(OM) == 21 and len(OM_NO_O) == 20
H = 0x80000000

post_file = open(f"{ROOT}/clues/post_2024-12-21.txt", "rb").read()
post_para = post_file.decode("utf-8").split("\n")[0]
assert "\u2019" in post_para and "\u2248" in post_para

def transcript(fn):
    t = open(f"{ROOT}/clues/sources/{fn}", encoding="utf-8").read()
    tr = t.split("## Transcript")[1].split("## Screenshot")[0].strip()
    assert tr.startswith("> ")
    return tr[2:]
HINT_BRIAN = transcript("gemfinderofx-2025-01-09.md")
HINT_MIRROR = transcript("gemfinderofx-2025-01-04-1875410257754882121.md")
HINT_SPELL = transcript("gemfinderofx-2025-01-13-1878635172754788512.md")

first_sentence = post_para.split(". ")[0] + "."
chance_clause = "I want to have you all the chance to win 0.02 bitcoin \u2248 $2,000.00"
assert chance_clause in post_para
CH = "have you all the chance"
assert CH in post_para
phrase_off = post_para.index(CH)

# ---------------- passwords ----------------
passwords = {
    "post_file_bytes": post_file,
    "post_paragraph": post_para.encode(),
    "first_sentence": first_sentence.encode(),
    "chance_clause": chance_clause.encode(),
    "have_you_all_the_chance": CH.encode(),
    "corr_give_you_all_the_chance": b"give you all the chance",
    "corr_give_you_all_a_chance": b"give you all a chance",
    "corr_you_all_to_have_the_chance": b"you all to have the chance",
    "Brian": b"Brian",
    "brain": b"brain",
    "Brian|brain": b"Brian|brain",
    "helix": HELIX.encode(),
    "omitted": OM.encode(),
    "omitted_no_O": OM_NO_O.encode(),
    "ORDER": ORDER.encode(),
    "mask": MASK.encode(),
    "token_9vw04": TOKEN,
    "9vw04|helix": TOKEN + b"|" + HELIX.encode(),
    "9vw04|omitted": TOKEN + b"|" + OM.encode(),
    "helix||omitted_no_O": (HELIX + OM_NO_O).encode(),
    "omitted_no_O||helix": (OM_NO_O + HELIX).encode(),
    "hint_brian_line": HINT_BRIAN.encode(),
    "hint_brian_short": b"just your Brian",
    "hint_mirror_line": HINT_MIRROR.encode(),
    "hint_mirror_short": b"look in the mirror",
    "hint_spell_line": HINT_SPELL.encode(),
    "hint_spell_short": b"the spelling is incorrect on purpose",
}
TOP5 = ["post_paragraph", "chance_clause", "helix||omitted_no_O", "Brian", "mask"]

# ---------------- bookkeeping ----------------
dup_tags = []
seen = set(); stats = {"candidates": 0, "dups": 0, "invalid_scalar": 0, "ec": 0}
hit = None; log = []

def check(hyp, tag, k: bytes):
    global hit
    if len(k) != 32:
        return
    stats["candidates"] += 1
    if k in seen:
        stats["dups"] += 1
        dup_tags.append(f"{hyp}/{tag}")
        return
    seen.add(k)
    ki = int.from_bytes(k, "big")
    if not (1 <= ki < C.N_ORDER):
        stats["invalid_scalar"] += 1
        return
    stats["ec"] += 1
    ok = C.priv_matches(k)
    log.append({"hyp": hyp, "tag": tag, "match": ok})
    if ok and hit is None:
        hit = f"{hyp}/{tag}"
        fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(C.priv_to_wif_c(k) + "\n")
        os.chmod(SOL, 0o600)

def pbkdf2(pw, salt, rounds, alg="sha512", dk=64):
    return hashlib.pbkdf2_hmac(alg, pw, salt, rounds, dk)

# ---------------- Hypothesis A ----------------
kdf_variants = []
for pname, P in passwords.items():
    rounds_list = [2048] + ([1, 4096] if pname in TOP5 else [])
    for r in rounds_list:
        v = [
            (f"pbkdf2_sha512(salt=9vw04,r={r})[:32]", pbkdf2(P, TOKEN, r)[:32]),
            (f"pbkdf2_sha512(salt=mnemonic,r={r})[:32]", pbkdf2(P, b"mnemonic", r)[:32]),
            (f"pbkdf2_sha512(salt=mnemonic9vw04,r={r})[:32]", pbkdf2(P, b"mnemonic" + TOKEN, r)[:32]),
            (f"pbkdf2_sha512(salt=mnemonicGemFinder,r={r})[:32]", pbkdf2(P, b"mnemonicGemFinder", r)[:32]),
            (f"pbkdf2_sha256(salt=9vw04,r={r})[:32]", pbkdf2(P, TOKEN, r, "sha256", 32)),
        ]
        for vn, k in v:
            check("A", f"{pname}/{vn}", k)
            kdf_variants.append(vn)
    check("A", f"{pname}/hmac_sha512(key=9vw04,msg=P)[:32]", hmac.new(TOKEN, P, hashlib.sha512).digest()[:32])
    if P:
        check("A", f"{pname}/hmac_sha512(key=P,msg=9vw04)[:32]", hmac.new(P, TOKEN, hashlib.sha512).digest()[:32])
a_stats = dict(stats)

# ---------------- Hypothesis B: edit signatures ----------------
OPMAP = {"delete": 0, "insert": 1, "replace": 2, "transpose": 3}
edit_pairs = [
    ("Brian", "brain"),
    (CH, "give you all the chance"),
    (CH, "give you all a chance"),
    (CH, "you all to have the chance"),
]

def lev_ops(a, b):
    """Minimal char-level Levenshtein alignment (replace==delete==insert==1).
    Emits ops in as-written order; original_index = position in a (for insert: anchor
    position in a before which the insertion happens)."""
    n, m = len(a), len(b)
    D = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0] = i
    for j in range(m+1): D[0][j] = j
    for i in range(1, n+1):
        for j in range(1, m+1):
            D[i][j] = min(D[i-1][j]+1, D[i][j-1]+1, D[i-1][j-1] + (a[i-1] != b[j-1]))
    i, j = n, m; ops = []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and a[i-1] == b[j-1] and D[i][j] == D[i-1][j-1]:
            i, j = i-1, j-1
        elif i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + 1:
            ops.append(("replace", i-1)); i, j = i-1, j-1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            ops.append(("delete", i-1)); i -= 1
        else:
            ops.append(("insert", i)); j -= 1   # anchor in a
    ops.reverse()
    return ops, D[n][m]

def difflib_ops(a, b):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace":
            la, lb = i2-i1, j2-j1
            for k in range(max(la, lb)):
                if k < la and k < lb: out.append(("replace", i1+k))
                elif k < la: out.append(("delete", i1+k))
                else: out.append(("insert", i2))
        elif tag == "delete":
            out.extend(("delete", k) for k in range(i1, i2))
        elif tag == "insert":
            out.extend(("insert", i1) for _ in range(j2-j1))
    return out

edit_lists = {}
for a, b in edit_pairs:
    key = f"{a} -> {b}"
    lv, dist = lev_ops(a, b)
    dl = difflib_ops(a, b)
    e = {"as_written": a, "corrected": b, "levenshtein_distance": dist,
         "lev_ops": [[op, i] for op, i in lv], "difflib_ops": [[op, i] for op, i in dl]}
    if a == "Brian":
        # transposition reading: i<->a (positions 2,3) + case B->b (position 0)
        e["transpose_reading_ops"] = [["replace", 0], ["transpose", 2]]
        e["transpose_reading_positions"] = [2, 3]
    if a == CH:
        e["phrase_offset_in_post_paragraph_chars"] = phrase_off
    edit_lists[key] = e

# index sequences (ordered), deduped
index_seqs = {}   # name -> (indices list)
def add_seq(name, seq):
    seq = [int(x) for x in seq]
    for k, v in index_seqs.items():
        if v == seq:
            aliases = edit_lists.setdefault("_aliases", [])
            if [name, k] not in aliases: aliases.append([name, k])
            return
    index_seqs[name] = seq

for key, e in list(edit_lists.items()):
    if key.startswith("_"): continue
    lv = e["lev_ops"]; dl = e["difflib_ops"]
    add_seq(f"{key}|lev_positions", [i for _, i in lv])
    add_seq(f"{key}|lev_opcodes", [OPMAP[op] for op, _ in lv])
    add_seq(f"{key}|difflib_positions", [i for _, i in dl])
    add_seq(f"{key}|difflib_opcodes", [OPMAP[op] for op, _ in dl])
    if "transpose_reading_ops" in e:
        add_seq(f"{key}|transpose_positions", e["transpose_reading_positions"])
        add_seq(f"{key}|transpose_op_case+transpose", [OPMAP[op] for op, _ in e["transpose_reading_ops"]])
        add_seq(f"{key}|transpose_op_only", [OPMAP["transpose"]])
        add_seq(f"{key}|transpose_pos+case", [0] + e["transpose_reading_positions"])

# difflib span-level (one index per contiguous edit block, at the block start / insertion anchor)
def span_ops(a, b):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            out.append((tag, i1))
    return out
for a, b in edit_pairs:
    key = f"{a} -> {b}"
    sp = span_ops(a, b)
    edit_lists[key]["difflib_span_ops"] = [[op, i] for op, i in sp]
    add_seq(f"{key}|difflib_span_positions", [i for _, i in sp])
    add_seq(f"{key}|difflib_span_opcodes", [OPMAP[op] for op, _ in sp])

# post-global positions for the chance phrase (lev positions only, shifted)
for key, e in list(edit_lists.items()):
    if key.startswith("_") or not key.startswith(CH): continue
    add_seq(f"{key}|lev_positions_post_global", [phrase_off + i for _, i in e["lev_ops"]])

# word-index readings of the chance clause in the post (0-based word index)
words = post_para.split(" ")
wi_have = words.index("have", 19)   # the 'have' of the chance clause
e_word = {"have_word_index_0based": wi_have, "the_word_index_0based": words.index("the", wi_have),
          "words": words}
add_seq("chance|word_index_have", [wi_have])

CAP = 8
def cap(seq): return seq[:CAP]

# ---------------- BIP32 private CKD ----------------
def h512(key, data): return hmac.new(key, data, hashlib.sha512).digest()

def bip32_master(seed: bytes):
    I = h512(b"Bitcoin seed", seed)
    return I[:32], I[32:]

def ckd_priv(key, chain, idx):
    if idx >= H:
        data = b"\x00" + key + idx.to_bytes(4, "big")
    else:
        data = PrivateKey(key).public_key.format(compressed=True) + idx.to_bytes(4, "big")
    I = h512(chain, data)
    il = int.from_bytes(I[:32], "big")
    k = (il + int.from_bytes(key, "big")) % C.N_ORDER
    if il >= C.N_ORDER or k == 0:
        raise ValueError("invalid child")
    return k.to_bytes(32, "big"), I[32:]

def derive(seed, path):
    key, chain = bip32_master(seed)
    for part in path.split("/")[1:]:
        if not part: continue
        hardened = part.endswith("'")
        idx = int(part.rstrip("'")) + (H if hardened else 0)
        key, chain = ckd_priv(key, chain, idx)
    return key

# BIP32 test vector 1 (seed 000102..0f)
tv_seed = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
assert derive(tv_seed, "m").hex() == "e8f32e723decf4051aefac8e2c93c9c5b214313817cdb01a1494b917c8436b35"
assert derive(tv_seed, "m/0'").hex() == "edb2e14f9ee77d26dd93b4ecede8d16ed408ce149b6cd80b0715a2d911a0afea"
assert derive(tv_seed, "m/0'/1").hex() == "3c6cb8d0f6a264c91ea8b5030fadaa8e538b020f0a387421a12de9319dc93368"
assert derive(tv_seed, "m/0'/1/2'").hex() == "cbce0d719ecf7431d88e6a89fa1483e02e35092af60c042b1df2ff59fa424dca"
assert derive(tv_seed, "m/0'/1/2'/2").hex() == "0f479245fb19a38a1954c5c7c0ebab2f9bdfd96a17563ef28a6a4b1a2a764ef4"
# BIP39 test vector: abandon x11 about, empty passphrase -> seed -> m/44'/0'/0'/0/0
mn = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
b39_seed = hashlib.pbkdf2_hmac("sha512", mn.encode(), b"mnemonic", 2048)
assert b39_seed.hex().startswith("5eb00bbddcf069084889a8ab9155568165f5c453ccb85e70811aaed6f6da5fc1")

def pstr(indices, hardened):
    return "m" + "".join(f"/{i}{chr(39) if hardened else ''}" for i in indices)

master_seeds = {
    "sha256(9vw04)": hashlib.sha256(TOKEN).digest(),
    "sha256(post_file)": hashlib.sha256(post_file).digest(),
    "sha256(post_paragraph)": hashlib.sha256(post_para.encode()).digest(),
    "pbkdf2_sha512(post_paragraph,salt=9vw04,2048)[:32]": pbkdf2(post_para.encode(), TOKEN, 2048)[:32],
    "sha256(9vw04|helix)": hashlib.sha256(TOKEN + b"|" + HELIX.encode()).digest(),
    # full 64-byte BIP39-shaped seed (standard seed length) as extra
    "pbkdf2_sha512(post_paragraph,salt=mnemonic,2048)[64B]": pbkdf2(post_para.encode(), b"mnemonic", 2048),
    "pbkdf2_sha512(post_paragraph,salt=mnemonic9vw04,2048)[64B]": pbkdf2(post_para.encode(), b"mnemonic" + TOKEN, 2048),
}

paths_tried = {}
invalid_children = 0
for sname, seed in master_seeds.items():
    plist = ["m"]
    for iname, seq in index_seqs.items():
        s = cap(seq)
        plist.append(pstr(s, False))
        plist.append(pstr(s, True))
    # BIP44-shaped smoke: j from the first two distinct indices across sequences
    js = []
    for seq in index_seqs.values():
        for i in seq:
            if i not in js: js.append(i)
    for j in js[:4]:
        plist.append(f"m/44'/0'/0'/0/{j}")
    seen_p = []
    for p in plist:
        if p in seen_p: continue
        seen_p.append(p)
        try:
            k = derive(seed, p)
        except ValueError:
            invalid_children += 1; continue
        check("B", f"seed={sname}|path={p}", k)
    paths_tried[sname] = seen_p

# ---------------- output ----------------
res = {
    "purpose": "verify digest vs published pubkey (offline)",
    "hit": hit is not None,
    "hit_tag": hit,
    "stats_total": stats,
    "stats_A_cumulative_after_A": a_stats,
    "A": {
        "passwords": {k: v.decode("utf-8") for k, v in passwords.items()},
        "password_count": len(passwords),
        "kdf_variants_base_rounds2048": sorted(set(x for x in kdf_variants if "r=2048" in x)) +
            ["hmac_sha512(key=9vw04,msg=P)[:32]", "hmac_sha512(key=P,msg=9vw04)[:32]"],
        "extra_rounds_for_top5": [1, 4096],
        "top5": TOP5,
    },
    "B": {
        "op_code_map": OPMAP,
        "edit_lists": edit_lists,
        "word_index_info": e_word,
        "index_sequences": index_seqs,
        "path_cap_components": CAP,
        "master_seeds": list(master_seeds),
        "paths_tried_per_seed": paths_tried,
        "invalid_children": invalid_children,
    },
    "checks": log,
}
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("hit:", hit is not None, hit or "")
print("stats:", stats)
print("A cumulative:", a_stats)
print("index sequences:")
for k, v in index_seqs.items(): print("  ", k, v)
print("paths per seed:", len(next(iter(paths_tried.values()))))
print("edit lists:")
for k, v in edit_lists.items():
    if not k.startswith("_"): print("  ", k, "lev", v["lev_ops"], "difflib", v["difflib_ops"])

print("dup tags:", dup_tags)
