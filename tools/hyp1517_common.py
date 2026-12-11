"""Shared helpers for HYP-015/016/017 (offline, research-only).
Hits go ONLY to SOLUTION.txt (0600, gitignored). Never log secret material."""
from __future__ import annotations
import hashlib, json, os, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMIT = "SIGFEDCAPNQXLHKJMBORZ"
TOKEN = "9vw04"
MASK36 = "******9vw04********************9vw04"
BASE58 = C.BASE58


def now_sgt() -> str:
    return datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds")


def load_pairs():
    """21x25 grid of (letter, digit); letter-slot '0' normalised to 'O'."""
    rows, _cols, _m = C.load_grid()
    assert len(rows) == 21
    g = []
    for s in rows:
        assert len(s) == 50
        g.append([("O" if s[2 * c] == "0" else s[2 * c], s[2 * c + 1]) for c in range(25)])
    return g


def helices(g):
    H = {}
    for r in range(21):
        for c in range(25):
            l, d = g[r][c]
            H.setdefault(l, []).append(d)
    return {k: "".join(v) for k, v in H.items()}


def helix_orders(H):
    alpha = "".join(sorted(H))
    orders = {
        "ORDER": ORDER, "ORDER_rev": ORDER[::-1], "alpha": alpha,
        "omit_YWVUT": OMIT + "YWVUT",
    }
    out = {}
    for name, o in orders.items():
        out[name] = "".join(H.get(x, "") for x in o)
    out["FEDCAP_only"] = "".join(H.get(x, "") for x in OMIT[3:9])
    return out


class Oracle:
    """Dedupe + count EC / WIF checks; writes SOLUTION.txt on hit."""
    def __init__(self, write_solution=True, priv_fn=None, wif_fn=None):
        self.seen = set(); self.seen_wif = set()
        self.ec = 0; self.ec_raw = 0
        self.wif_windows = 0; self.wif_b58 = 0; self.wif_checksum_valid = 0
        self.hits = []; self.write_solution = write_solution
        self.priv_fn = priv_fn or C.priv_matches
        self.wif_fn = wif_fn or C.wif_candidate_matches

    def _hit(self, kind, material, tag):
        self.hits.append({"kind": kind, "tag": tag})
        if not self.write_solution:
            return
        fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(material + "\n" + f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
        os.chmod(SOLUTION, 0o600)

    def scalar(self, v: int, tag: str) -> bool:
        v %= N
        if v == 0:
            return False
        self.ec_raw += 1
        k = v.to_bytes(32, "big")
        if k in self.seen:
            return False
        self.seen.add(k); self.ec += 1
        if self.priv_fn(k):
            self._hit("priv32hex", k.hex(), tag); return True
        return False

    def scalar_bytes(self, b: bytes, tag: str):
        if not b:
            return
        self.scalar(int.from_bytes(b, "big"), tag + "|BE")
        self.scalar(int.from_bytes(b, "little"), tag + "|LE")

    def wif(self, w: str, tag: str) -> bool:
        if w in self.seen_wif:
            return False
        self.seen_wif.add(w); self.wif_windows += 1
        if not set(w) <= C.B58SET:
            return False
        self.wif_b58 += 1
        if C.b58check_valid(w) is not None:
            self.wif_checksum_valid += 1
        if self.wif_fn(w):
            self._hit("wif", w, tag); return True
        return False

    def wif_windows_of(self, s: str, tag: str):
        """Slide 51 (prefix 5) and 52 (prefix K/L) windows."""
        n = len(s)
        for L, pre in ((51, "5"), (52, "KL")):
            for i in range(0, n - L + 1):
                if s[i] in pre:
                    self.wif(s[i:i + L], f"{tag}|w{L}@{i}")

    def hash_scalars(self, s: str, tag: str, prefixes=True):
        variants = [s]
        if prefixes:
            variants += [TOKEN + s, s + TOKEN, TOKEN + "|" + s]
        for j, v in enumerate(variants):
            b = v.encode()
            self.scalar(int.from_bytes(C.sha256(b), "big"), f"{tag}|v{j}|sha")
            self.scalar(int.from_bytes(C.dsha(b), "big"), f"{tag}|v{j}|dsha")

    def summary(self):
        return {"ec_unique": self.ec, "ec_raw": self.ec_raw,
                "wif_windows_unique": self.wif_windows, "wif_base58_legal": self.wif_b58,
                "wif_checksum_valid": self.wif_checksum_valid, "hits": len(self.hits)}


def write_log(path: Path, obj: dict):
    path.write_text(json.dumps(obj, indent=2) + "\n")
