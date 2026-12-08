"""Shared helpers for gemfinder new-selection sweeps."""
import hashlib, json, os
from coincurve import PrivateKey
from bech32 import bech32_encode, convertbits

TARGET = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
TARGET_HASH160 = bytes.fromhex("1d370807509edbc004b999aad16f0665bc071e3f")
TARGET_PUB = bytes.fromhex("039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b")
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58SET = set(BASE58)

ROOT = "/workspace/gemfinder"

def load_grid():
    meta = json.load(open(os.path.join(ROOT,"clues/grid_meta.json")))
    rows = meta["chars"]          # 21 strings len 50
    cols = meta["colours"]        # 21 lists len 50
    return rows, cols, meta

def sha256(b): return hashlib.sha256(b).digest()
def dsha(b): return hashlib.sha256(hashlib.sha256(b).digest()).digest()

def priv_to_wif_c(priv32: bytes) -> str:
    payload = b"\x80" + priv32 + b"\x01"
    chk = dsha(payload)[:4]
    return b58encode(payload + chk)

def b58encode(b: bytes) -> str:
    n = int.from_bytes(b, "big")
    s = ""
    while n > 0:
        n, r = divmod(n, 58)
        s = BASE58[r] + s
    pad = 0
    for c in b:
        if c == 0: pad += 1
        else: break
    return "1"*pad + s

def hash160(data: bytes) -> bytes:
    return hashlib.new("ripemd160", hashlib.sha256(data).digest()).digest()

def priv_matches(priv32: bytes) -> bool:
    if not (1 <= int.from_bytes(priv32,"big") < N_ORDER):
        return False
    pk = PrivateKey(priv32)
    pub_c = pk.public_key.format(compressed=True)
    if pub_c == TARGET_PUB: return True
    if hash160(pub_c) == TARGET_HASH160: return True
    pub_u = pk.public_key.format(compressed=False)
    if hash160(pub_u) == TARGET_HASH160: return True
    return False

TOKENS = ["9vwo4", "9vw04", "9vwO4"]
def wif_has_token_twice(wif: str) -> bool:
    for t in TOKENS:
        if wif.count(t) >= 2:
            return True
    return False

def b58check_valid(s: str) -> bytes | None:
    # decode and verify checksum; return payload or None
    try:
        n = 0
        for c in s:
            n = n*58 + BASE58.index(c)
    except ValueError:
        return None
    raw = n.to_bytes((n.bit_length()+7)//8 or 1, "big")
    pad = 0
    for c in s:
        if c == "1": pad += 1
        else: break
    raw = b"\x00"*pad + raw
    if len(raw) < 5: return None
    payload, chk = raw[:-4], raw[-4:]
    if dsha(payload)[:4] != chk: return None
    return payload

def wif_candidate_matches(wif: str) -> bool:
    payload = b58check_valid(wif)
    if payload is None: return False
    if payload[0] != 0x80: return False
    if len(payload) == 34 and payload[-1] == 0x01:
        priv = payload[1:-1]
    elif len(payload) == 33:
        priv = payload[1:]
    else:
        return False
    return priv_matches(priv)
