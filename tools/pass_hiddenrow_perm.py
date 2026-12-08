#!/usr/bin/env python3
"""Offline research verification of Claude's 5 constructions (hidden rows, complete permutation,
mask skeleton, base36 token, helix substitution) against the published compressed pubkey /
HASH160 of bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v. SOLUTION.txt (0600) only on exact match;
secret is never printed. Literal ASCII '0' preserved everywhere."""
import json, os, sys, itertools, re
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = "/workspace/gemfinder"
OUT = f"{ROOT}/clues/pass_hiddenrow_perm.json"
SOL = f"{ROOT}/SOLUTION.txt"
TOKEN = "9vw04"; TB = TOKEN.encode()
MASK = "******9vw04********************9vw04"
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
HELIX = "10219675314392290314"
rows, cols, meta = C.load_grid()
PARA = open(f"{ROOT}/clues/post_2024-12-21.txt", encoding="utf-8").read().split("\n")[0]

seen = {}; stats = {}; samples = {}; hit = []
cur = None
def ec(tag, k32, cons):
    if len(k32) != 32: return
    st = stats.setdefault(cons, {"digests": 0, "ec": 0, "dups": 0})
    if k32 in seen: st["dups"] += 1; return
    seen[k32] = tag; st["digests"] += 1
    if not (1 <= int.from_bytes(k32, "big") < C.N_ORDER): return
    st["ec"] += 1
    if C.priv_matches(k32):
        hit.append(tag)
        fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f: f.write(C.priv_to_wif_c(k32) + "\n")
        os.chmod(SOL, 0o600)

def hashes(tag, data, cons, prefix=True, bare=True):
    """SHA256 and dSHA256 of data, with optional '9vw04|' prefix."""
    vs = []
    if bare: vs.append(("", data))
    if prefix: vs.append(("pipe_", TB + b"|" + data))
    for n, d in vs:
        ec(f"{tag}/{n}sha", C.sha256(d), cons)
        ec(f"{tag}/{n}dsha", C.dsha(d), cons)

def sample(cons, s):
    l = samples.setdefault(cons, [])
    if len(l) < 6: l.append(s)

# ------------------------------------------------ Step 0
step0 = {}
mism = [r for r in range(21) if OMITTED[r] != ORDER[(25 - r) % 26]]
step0["omitted_eq_ORDER[(25-r)%26]"] = {"true": not mism, "mismatches": mism}
# cross-check omitted against actual grid (letter at col 25 implied)
# grey letter O is rendered as the glyph '0' in the letter position of grid_chars; normalise before comparing
norm = lambda ch: "O" if ch == "0" else ch
step0["grid_cayley_mismatches_raw"] = sum(1 for r in range(21) for c in range(25) if rows[r][2*c] != ORDER[(c - r) % 26])
step0["grid_cayley_mismatches_normalised_greyO"] = sum(1 for r in range(21) for c in range(25) if norm(rows[r][2*c]) != ORDER[(c - r) % 26])
step0["note"] = "raw grid mismatches are exactly the 20 grey letter-O positions drawn as '0' (row 18 has O in the omitted column)"
unused = [ch for ch in ORDER if ch not in OMITTED]
step0["letters_never_omitted"] = {"letters": "".join(unused), "equals_TUVWY": "".join(unused) == "TUVWY",
                                  "equals_ORDER[0..4]": "".join(unused) == ORDER[:5]}
step0["mask"] = {"len": len(MASK), "wildcards": MASK.count("*"), "wildcards_eq_26": MASK.count("*") == 26,
                 "gap": MASK.rindex(TOKEN) - (MASK.index(TOKEN) + 5), "block_offset": MASK.rindex(TOKEN) - MASK.index(TOKEN),
                 "lead": MASK.index(TOKEN)}
step0["helix_len"] = len(HELIX)
O_row = OMITTED.index("O"); step0["O_row"] = O_row
step0["omitted_col_is_ORDER_25_minus_r_descent_idx"] = [ORDER.index(x) for x in OMITTED]

# ------------------------------------------------ C1
c1 = "C1"
hidden = ["".join(ORDER[(c - r) % 26] for c in range(25)) for r in range(21, 26)]
perms = list(itertools.permutations(TOKEN))
for pi_ in perms:
    rws = [hidden[i] + pi_[i] for i in range(5)]
    for rot in range(5):
        S = "".join(rws[rot:] + rws[:rot])
        sample(c1, S) if len(samples.get(c1, [])) < 2 else None
        hashes(f"C1/{''.join(pi_)}/rot{rot}", S.encode(), c1)
# ------------------------------------------------ C2
c2 = "C2"
pi = OMITTED + ORDER[:5]
assert len(pi) == 26 and sorted(pi) == sorted(ORDER)
perm = {ORDER[i]: pi[i] for i in range(26)}
inv = {v: k for k, v in perm.items()}
pi_inv = "".join(inv[ORDER[i]] for i in range(26))       # inverse as letter string rel. ORDER
def cycles(p):
    seen_ = set(); cs = []
    for ch in ORDER:
        if ch in seen_: continue
        cyc = [ch]; seen_.add(ch); x = p[ch]
        while x != ch: cyc.append(x); seen_.add(x); x = p[x]
        cs.append(cyc)
    return cs
cyc = cycles(perm); cycinv = cycles(inv)
lens = sorted(len(x) for x in cyc)
cyc_full = "".join("(" + "".join(x) + ")" for x in cyc)
cyc_nofix = "".join("(" + "".join(x) + ")" for x in cyc if len(x) > 1)
cyc_inv_full = "".join("(" + "".join(x) + ")" for x in cycinv)
# position-style permutation (index list) too
idxs = [ORDER.index(ch) for ch in pi]
inputs2 = {"pi": pi, "inverse": pi_inv, "cycles_full": cyc_full, "cycles_no_fixed": cyc_nofix, "cycles_inv": cyc_inv_full,
           "cyclens_concat": "".join(map(str, lens)), "cyclens_comma": ",".join(map(str, lens)),
           "cyclens_desc_concat": "".join(map(str, sorted(lens, reverse=True))),
           "pi_idx_dec": "".join(map(str, idxs)), "pi_idx_comma": ",".join(map(str, idxs))}
for k, v in inputs2.items():
    sample(c2, f"{k}={v}")
    d = v.encode()
    for n, dd in (("app", d + TB), ("app_pipe", d + b"|" + TB)):
        ec(f"C2/{k}/{n}/sha", C.sha256(dd), c2); ec(f"C2/{k}/{n}/dsha", C.dsha(dd), c2)
    hashes(f"C2/{k}", d, c2, prefix=True, bare=True)
# ------------------------------------------------ C3
c3 = "C3"
def build3(lead): return lead + TOKEN + HELIX + TOKEN
for nm, lead in (("fwd", OMITTED[:6]), ("rev", OMITTED[:6][::-1])):
    S = build3(lead); assert len(S) == 36
    sample(c3, S)
    hashes(f"C3/{nm}", S.encode(), c3)
    n = int(S, 36)
    for en in ("big", "little"):
        b = n.to_bytes(32, en)
        ec(f"C3/{nm}/b36int_{en}", b, c3)
        hashes(f"C3/{nm}/b36int_{en}", b, c3)
    ec(f"C3/{nm}/b36_minbytes_sha", C.sha256(n.to_bytes((n.bit_length()+7)//8, "big")), c3)
    sample(c3, f"{nm} b36 bits={n.bit_length()}")
# ------------------------------------------------ C4
c4 = "C4"
n = int(TOKEN, 36); assert n == 16604356
nb = n.to_bytes((n.bit_length() + 7) // 8, "big")
for tag, b in (("minbytes", nb), ("pad32", n.to_bytes(32, "big")), ("pad32le", n.to_bytes(32, "little")), ("strdec", str(n).encode())):
    ec(f"C4/{tag}/raw", b, c4)
    hashes(f"C4/{tag}", b, c4)
ec("C4/str/rawsha", C.sha256(str(n).encode()), c4)
lookups = {}
def cayley(r, c): return ORDER[(c - r) % 26]
for m in (21, 25, 26, 525):
    v = n % m
    lookups[f"mod{m}={v}"] = v
    cand = {}
    if m == 21:
        r = v; cand["row_full"] = rows[r]; cand["row_letters"] = rows[r][0::2]; cand["row_digits"] = rows[r][1::2]
        cand["row_idx_dec"] = str(r); cand["row_omitted"] = OMITTED[r]
        cand["row0col(n%25)"] = rows[r][2*(n % 25):2*(n % 25)+2]
    if m == 25:
        c = v; cand["col_pairs"] = "".join(rows[r][2*c:2*c+2] for r in range(21))
        cand["col_letters"] = "".join(rows[r][2*c] for r in range(21)); cand["col_digits"] = "".join(rows[r][2*c+1] for r in range(21))
        cand["col_idx_dec"] = str(c)
        cand["cell_row(n%21)"] = rows[n % 21][2*c:2*c+2]
    if m == 26:
        cand["ORDER_letter"] = ORDER[v]; cand["ORDER_letter_idx"] = str(v)
        cand["cayley_row_v"] = "".join(cayley(v, c) for c in range(25))   # hidden/extra row r=v
        cand["cayley_col_v"] = "".join(cayley(r, v) for r in range(26))
        cand["cayley_cell(n%21,n%25)"] = cayley(n % 21, n % 25)
    if m == 525:
        r, c = divmod(v, 25)
        cand["cell_pair"] = rows[r][2*c:2*c+2]; cand["cell_letter"] = rows[r][2*c]; cand["cell_digit"] = rows[r][2*c+1]
        cand["cell_rc"] = f"{r},{c}"; cand["cell_flat_rowpairs"] = rows[r]
        cand["flat_char_idx(2v)"] = "".join(rows[x // 50][x % 50] for x in range(2*v, 2*v+2) if x // 50 < 21)
        cand["cayley_letter"] = cayley(r, c)
        # also flat 525-element letter / digit string indexing
    for k, s in cand.items():
        sample(c4, f"mod{m}={v}/{k}={s[:30]}")
        hashes(f"C4/m{m}/{k}", s.encode(), c4)
        for extra in (TOKEN, ):
            hashes(f"C4/m{m}/{k}+tok", (s + extra).encode(), c4, prefix=False)
# ------------------------------------------------ C5
c5 = "C5"
nonO = [(r, OMITTED[r]) for r in range(21) if OMITTED[r] != "O"]
assert len(nonO) == 20
cmap = {}; collisions = []
for (r, L), d in zip(nonO, HELIX):
    if L in cmap: collisions.append(L)
    else: cmap[L] = d
step5 = {"map": cmap, "collisions": collisions}
sents = re.split(r"(?<=[.!?])\s+", PARA)
texts = {
    "first_sentence": sents[0], "chance_clause": "I want to have you all the chance to win 0.02 bitcoin",
    "chance_sentence": next(s for s in sents if "chance" in s), "everything_sentence": next(s for s in sents if s.startswith("Everything")),
    "paragraph": PARA, "mask_letters": "vw", "mask": MASK, "token": TOKEN,
    "Brian": "Brian", "brain": "brain", "Brian>brain": "Brianbrain", "chance_wrong": "have you all the chance",
    "chance_fix1": "you all to have the chance", "chance_fix2": "have all of you the chance", "chance_fix3": "give you all the chance",
    "chance_fix4": "you all the chance", "chance_fix5": "you all have the chance",
    "all_sentences_joined": "".join(sents),
}
# misspelling pairs concatenations both ways
texts["pair_Brian_brain_sep"] = "Brian|brain"; texts["pair_chance"] = "have you all the chance|you all to have the chance"
def apply(s, keep, case):
    out = []
    for ch in s:
        k = ch.upper() if case else ch
        if k in cmap: out.append(cmap[k])
        elif keep: out.append(ch)
    return "".join(out)
done = set()
for name, t in texts.items():
    for keep in (False, True):
        for case in (True, False):
            s = apply(t, keep, case)
            if not s or (name, s) in done: continue
            done.add((name, s))
            sample(c5, f"{name}/keep{int(keep)}/up{int(case)}={s[:40]}")
            hashes(f"C5/{name}/keep{int(keep)}/case{int(case)}", s.encode(), c5)
# ------------------------------------------------ write
total_ec = sum(v["ec"] for v in stats.values())
res = {"purpose": "research verification vs published witness for bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v; not wallet recovery",
       "step0": step0, "step5_map": step5, "per_construction": stats, "total_ec": total_ec, "total_unique_digests": len(seen),
       "samples": samples, "hit": bool(hit), "hit_tag": hit[0] if hit else None,
       "C1_hidden_rows": hidden, "C2": {"pi": pi, "pi_inverse": pi_inv, "cycles": cyc_full, "cycle_lengths": lens},
       "C4_n": n, "C4_mods": {str(m): n % m for m in (21, 25, 26, 525)}}
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps({"step0": step0, "map": step5, "stats": stats, "total_ec": total_ec, "hit": bool(hit),
                  "C2": res["C2"], "mods": res["C4_mods"]}, indent=1))
