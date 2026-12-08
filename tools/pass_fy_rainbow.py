#!/usr/bin/env python3
"""Verify digest vs published pubkey: Expert P1 (Fisher-Yates helix permutation)
and P2 (rainbow-style hash reduction chain). Offline. Writes SOLUTION.txt (0600)
only on an exact published-pubkey match; never prints the secret."""
import json, os, sys, time
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = "/workspace/gemfinder"
OUT = f"{ROOT}/clues/pass_fy_rainbow.json"
SOL = f"{ROOT}/SOLUTION.txt"
NR, NC = 21, 25
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OM = "SIGFEDCAPNQXLHKJMBORZ"
HELIX = "10219675314392290314"
d = [int(x) for x in HELIX]
assert len(OM) == 21 and OM[18] == "O" and len(d) == 20

rows, _c, _m = C.load_grid()
G_pair, G_letter, G_digit = [], [], []
for r in range(NR):
    pr, lr, dr = [], [], []
    for c in range(NC):
        L = ORDER[(c - r) % 26]; D = rows[r][2*c+1]
        assert D.isdigit() and rows[r][2*c] == ("0" if L == "O" else L)
        pr.append(L + D); lr.append(L); dr.append(D)
    G_pair.append(pr); G_letter.append(lr); G_digit.append(dr)

seen = set(); stats = {"digests": 0, "ec": 0, "dups": 0}
hit = None; log = []

def check(tag, k):
    global hit
    if k in seen:
        stats["dups"] += 1; return
    seen.add(k); stats["digests"] += 1
    if not (1 <= int.from_bytes(k, "big") < C.N_ORDER):
        return
    stats["ec"] += 1
    if C.priv_matches(k) and hit is None:
        hit = tag
        wif = C.priv_to_wif_c(k)
        fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f: f.write(wif + "\n")
        os.chmod(SOL, 0o600)

# ---------- P1 ----------
R0 = [r for r in range(21) if r != 18]
def fy_desc():
    R = R0[:]
    for i in range(19, 0, -1):
        j = d[19 - i] % (i + 1); R[i], R[j] = R[j], R[i]
    return R
def fy_asc():  # standard ascending form: for i=1..n-1, j=d[i]%(i+1), swap
    R = R0[:]
    for i in range(1, 20):
        j = d[i] % (i + 1); R[i], R[j] = R[j], R[i]
    return R
def S_of(R): return "".join(OM[r] for r in R)

p1 = {}
for name, R in [("desc", fy_desc()), ("desc_rev", fy_desc()[::-1]),
                ("asc", fy_asc()), ("asc_rev", fy_asc()[::-1])]:
    S = S_of(R); p1[name] = {"R": R, "S": S}
    b = S.encode()
    for pn, pre in [("pipe", b"9vw04|"), ("nopipe", b"9vw04"), ("bare", b"")]:
        if pn != "pipe" and not name.startswith("desc"): continue
        check(f"P1/{name}/{pn}/sha", C.sha256(pre + b))
        if pn == "pipe":
            check(f"P1/{name}/{pn}/dsha", C.dsha(pre + b))
print("P1 S:", {k: v["S"] for k, v in p1.items()})
p1_ec = stats["ec"]

# ---------- P2 ----------
def chain(x0, endian="big", reduce="pair", maxit=53):
    X = x0; outs = {}
    for t in range(maxit):
        H = C.sha256(X)
        a = int.from_bytes(H[0:4], endian); b = int.from_bytes(H[4:8], endian)
        r = (a + d[t % 20]) % 21
        c = (b + ORDER.index(OM[t % 21])) % 25
        P = {"pair": G_pair[r][c], "letter": G_letter[r][c], "digit": G_digit[r][c]}[reduce]
        X = C.sha256(H + P.encode("ascii"))
        outs[t + 1] = X
    return outs

p2_runs = []
variants = [("base", b"9vw04", "big", "pair"),
            ("le", b"9vw04", "little", "pair"),
            ("letter_only", b"9vw04", "big", "letter"),
            ("digit_only", b"9vw04", "big", "digit"),
            ("x0_pipe", b"9vw04|", "big", "pair")]
for name, x0, en, red in variants:
    outs = chain(x0, en, red)
    for n in (52, 51, 53):
        check(f"P2/{name}/n{n}", outs[n])
    p2_runs.append({"variant": name, "iters_checked": [52, 51, 53]})

res = {
    "framing": "verify digest vs published pubkey (offline)",
    "pair_encoding": "Cayley letter (O not '0') + digit, same as pass_digit_row_walk",
    "P1_rules": "desc FY (j=d[19-i]%(i+1), i=19..1), reversed R, ascending FY (j=d[i]%(i+1), i=1..19) + reversed; sha/dsha with 9vw04| prefix; desc also nopipe/bare sha",
    "P1_S": {k: v["S"] for k, v in p1.items()},
    "P1_R": {k: v["R"] for k, v in p1.items()},
    "P1_ec": p1_ec,
    "P2_rules": "X0=9vw04; H=SHA256(X); r=(u32be(H[0:4])+d[t%20])%21; c=(u32be(H[4:8])+ORDER.index(om[t%21]))%25; X=SHA256(H+G[r][c]); X_52 checked, then X_51, X_53; variants LE, letter-only, digit-only, X0='9vw04|'",
    "P2_runs": p2_runs,
    "stats": stats, "hit": hit is not None,
    "near_miss": "none (pubkey compare is exact; no partial-match signal exists)",
    "ts": time.strftime("%Y-%m-%d %H:%M:%S %Z"),
}
json.dump(res, open(OUT, "w"), indent=1)
print("digests", stats["digests"], "ec", stats["ec"], "dups", stats["dups"], "hit", hit is not None)
