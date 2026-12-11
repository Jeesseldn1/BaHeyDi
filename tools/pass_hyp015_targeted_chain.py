#!/usr/bin/env python3
"""HYP-015: targeted forward chain, raw-hash-as-scalar, stop on published targets.

Seeds: HYP-010 artifact set X, per-letter digit helices (+ concatenations), token/mask/ORDER/omitted/O-helix.
Hop = one off-the-shelf hash applied to previous raw digest (no invented reduction tables). L<=8.
At every hop compare digest to published target classes; EC only via 32-byte digest as scalar.
Offline. Hits -> SOLUTION.txt (0600). Never prints secrets.
"""
from __future__ import annotations
import ast, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import hyp1517_common as K
C = K.C
ROOT = K.ROOT
LOG = ROOT / "clues/pass_hyp015_targeted_chain.json"
MAX_L = 8


def md5(b): return hashlib.md5(b).digest()
def sha1(b): return hashlib.sha1(b).digest()
def rmd(b): return hashlib.new("ripemd160", b).digest()
HASHES = {
    "sha256": C.sha256, "dsha256": C.dsha, "hash160": C.hash160,
    "sha1": sha1, "md5": md5, "ripemd160": rmd,
}


def load_X():
    src = (ROOT / "tools/pass_hyp010_reverse_rainbow.py").read_text()
    tree = ast.parse(src)
    fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "build_plaintext_space"][0]
    mod = ast.Module(body=[fn], type_ignores=[])
    ns = {"re": re, "json": json, "ROOT": ROOT, "C": C}
    exec(compile(ast.fix_missing_locations(mod), "hyp010_X", "exec"), ns)
    return ns["build_plaintext_space"]()


def build_targets() -> dict[str, bytes]:
    T = {"TARGET_HASH160": C.TARGET_HASH160, "TARGET_PUB_compressed": C.TARGET_PUB,
         "TARGET_PUB_xonly": C.TARGET_PUB[1:], "SHA256_TARGET_PUB": C.sha256(C.TARGET_PUB)}
    jpg = ROOT / "clues/puzzle.jpg"
    if jpg.exists():
        T["sha256_puzzle_jpg"] = C.sha256(jpg.read_bytes())
    for p in [ROOT / "clues/post_2024-12-21.txt"] + sorted((ROOT / "clues/sources").glob("*.md")) + \
             [ROOT / "clues/sources/privatekeys_pw_9vw04_2026-12-11.txt"]:
        if p.exists():
            t = p.read_text(encoding="utf-8")
            T[f"sha256_text:{p.name}"] = C.sha256(t.encode())
            T[f"sha256_text_strip:{p.name}"] = C.sha256(t.strip().encode())
    return T


def build_seeds(X, g):
    seeds: dict[str, bytes] = {}
    def add(n, b):
        if isinstance(b, str): b = b.encode()
        seeds.setdefault(n, b)
    for n, b in X.items():
        add("X:" + n, b)
        s = b.decode("utf-8", "ignore")
        if s.isdigit() and s:
            v = int(s)
            add("Xint:" + n, v.to_bytes((v.bit_length() + 7) // 8 or 1, "big"))
    H = K.helices(g)
    for l, d in H.items():
        add(f"helix:{l}", d)
        v = int(d); add(f"helixint:{l}", v.to_bytes((v.bit_length() + 7) // 8 or 1, "big"))
    for n, d in K.helix_orders(H).items():
        add(f"helixcat:{n}", d)
        v = int(d); add(f"helixcatint:{n}", v.to_bytes((v.bit_length() + 7) // 8 or 1, "big"))
    for n, s in {"token": K.TOKEN, "mask_stars": K.MASK36, "mask_nostars": K.MASK36.replace("*", ""),
                 "ORDER": K.ORDER, "omitted": K.OMIT, "Ohelix": H["O"]}.items():
        add("core:" + n, s)
    return seeds


def run(seeds, targets, oracle, hop_names=None, max_l=MAX_L):
    """Returns (matches, n_digests). matches: list of dicts (no secrets; public target classes)."""
    tgt_idx: dict[bytes, str] = {}
    for n, v in targets.items():
        tgt_idx.setdefault(v, n)
    t20 = {v for v in tgt_idx if len(v) == 20}
    matches = []; n_dig = 0
    for sname, s in seeds.items():
        # hop 0 / seed itself against targets and as scalar
        if s in tgt_idx:
            matches.append({"seed": sname, "hash": "-", "hop": 0, "target": tgt_idx[s]})
        if len(s) <= 32:
            oracle.scalar_bytes(s, f"{sname}|seed")
        for hn in (hop_names or HASHES):
            Hf = HASHES[hn]
            x = s
            for i in range(1, max_l + 1):
                x = Hf(x); n_dig += 1
                for view, key in (("full", x), ("first20", x[:20] if len(x) > 20 else None),
                                  ("last20", x[-20:] if len(x) > 20 else None)):
                    if key is None: continue
                    if view == "full" and key in tgt_idx:
                        matches.append({"seed": sname, "hash": hn, "hop": i, "target": tgt_idx[key], "view": view})
                    elif view != "full" and key in t20:
                        matches.append({"seed": sname, "hash": hn, "hop": i, "target": tgt_idx[key], "view": view})
                if len(x) == 32:
                    oracle.scalar_bytes(x, f"{sname}|{hn}|h{i}")
    return matches, n_dig


def selftest():
    # planted: sha256^3 of a fake seed equals a fake target; random seed must not match
    o = K.Oracle(write_solution=False, priv_fn=lambda k: False)
    seed = b"hyp015-selftest-seed"
    x = seed
    for _ in range(3): x = C.sha256(x)
    T = {"FAKE": x}
    m, _ = run({"plant": seed}, T, o, hop_names=["sha256"], max_l=5)
    ok1 = any(r["hop"] == 3 and r["target"] == "FAKE" for r in m)
    m2, _ = run({"rand": b"definitely-not-the-seed"}, T, o, hop_names=["sha256", "dsha256"], max_l=8)
    ok2 = len(m2) == 0
    # dsha planted at hop 2 (dsha applied twice) and hash160 20-byte plant
    y = C.dsha(C.dsha(seed))
    m3, _ = run({"plant": seed}, {"F2": y}, o, hop_names=["dsha256"], max_l=3)
    ok3 = any(r["hop"] == 2 for r in m3)
    h = C.hash160(seed)
    m4, _ = run({"plant": seed}, {"H160": h}, o, hop_names=["hash160"], max_l=2)
    ok4 = any(r["hop"] == 1 for r in m4)
    # EC detector: planted scalar from planted-chain digest
    planted = C.sha256(seed)
    o2 = K.Oracle(write_solution=False, priv_fn=lambda k: k == planted)
    run({"plant": seed}, {}, o2, hop_names=["sha256"], max_l=1)
    ok5 = len(o2.hits) == 1
    return {"plant_sha256_hop3": ok1, "random_no_match": ok2, "plant_dsha_hop2": ok3,
            "plant_hash160_hop1": ok4, "ec_detector": ok5, "pass": all([ok1, ok2, ok3, ok4, ok5])}


def main():
    st = selftest()
    if not st["pass"]:
        print("SELFTEST FAIL", st); sys.exit(2)
    g = K.load_pairs(); X = load_X()
    seeds = build_seeds(X, g); targets = build_targets()
    oracle = K.Oracle()
    matches, n_dig = run(seeds, targets, oracle)
    # tautology: seeds include the raw post/page text, so sha256(seed) at hop 1 == sha256_text target by construction
    taut = [m for m in matches if m["hash"] == "sha256" and m["hop"] == 1 and m["target"].startswith("sha256_text")]
    matches_nt = [m for m in matches if m not in taut]
    verdict = "HIT" if (oracle.hits or matches_nt) else "MISS"
    out = {
        "hyp": "HYP-015", "title": "Targeted forward chain to published targets (raw-hash-as-scalar, L<=8)",
        "run_at": K.now_sgt(), "offline": True, "selftest": st,
        "seeds": len(seeds), "seeds_X": len(X), "hash_families": list(HASHES), "max_hops": MAX_L,
        "digests_computed": n_dig, "target_classes": sorted(targets),
        "n_targets": len(targets), "target_matches": matches_nt,
        "tautological_matches_excluded": taut,
        "ec": oracle.summary(), "verdict": verdict,
        "kill": "no hop digest equals any target class AND 0 EC hits within L<=8",
    }
    K.write_log(LOG, out)
    print(json.dumps({k: out[k] for k in ("verdict", "seeds", "digests_computed", "n_targets", "ec", "selftest")}))

if __name__ == "__main__":
    main()
