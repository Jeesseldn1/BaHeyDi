#!/usr/bin/env python3
"""Verify a candidate private key / WIF / BIP39 against prize address bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v."""
from __future__ import annotations
import argparse, hashlib, hmac, os, sys
from coincurve import PrivateKey
from bech32 import bech32_encode, convertbits, bech32_decode

TARGET = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
TARGET_HASH160 = bytes.fromhex("1d370807509edbc004b999aad16f0665bc071e3f")
TARGET_PUB = bytes.fromhex("039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b")
BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
SOLUTION_PATH = "/workspace/gemfinder/SOLUTION.txt"

def b58decode(s: str) -> bytes:
    n = 0
    for c in s:
        n = n * 58 + BASE58.index(c)
    pad = 0
    for c in s:
        if c == "1":
            pad += 1
        else:
            break
    h = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    return b"\x00" * pad + h

def b58check_decode(s: str) -> bytes:
    raw = b58decode(s)
    if len(raw) < 5:
        raise ValueError("too short")
    payload, checksum = raw[:-4], raw[-4:]
    if hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4] != checksum:
        raise ValueError("bad checksum")
    return payload

def hash160(data: bytes) -> bytes:
    return hashlib.new("ripemd160", hashlib.sha256(data).digest()).digest()

def p2wpkh(pubkey: bytes) -> str:
    h = hash160(pubkey)
    return bech32_encode("bc", [0] + convertbits(h, 8, 5))

def wif_to_priv(wif: str) -> tuple[bytes, bool]:
    payload = b58check_decode(wif)
    if payload[0] != 0x80:
        raise ValueError("not mainnet WIF")
    if len(payload) == 33:
        return payload[1:], False
    if len(payload) == 34 and payload[-1] == 0x01:
        return payload[1:-1], True
    raise ValueError(f"unexpected WIF payload len {len(payload)}")

def priv_to_addrs(priv32: bytes) -> dict:
    pk = PrivateKey(priv32)
    pub_c = pk.public_key.format(compressed=True)
    pub_u = pk.public_key.format(compressed=False)
    return {
        "pub_c": pub_c.hex(),
        "pub_u": pub_u.hex(),
        "p2wpkh_c": p2wpkh(pub_c),
        "p2wpkh_u": p2wpkh(pub_u),
        "hash160_c": hash160(pub_c).hex(),
        "match_addr": p2wpkh(pub_c) == TARGET,
        "match_pub": pub_c == TARGET_PUB,
        "match_h160": hash160(pub_c) == TARGET_HASH160,
    }

def pbkdf2_seed(mnemonic: str, passphrase: str = "") -> bytes:
    return hashlib.pbkdf2_hmac("sha512", mnemonic.encode(), ("mnemonic" + passphrase).encode(), 2048)

def hmac_sha512(key: bytes, data: bytes) -> bytes:
    return hmac.new(key, data, hashlib.sha512).digest()

def derive_bip32(seed: bytes, path: str) -> bytes:
    I = hmac_sha512(b"Bitcoin seed", seed)
    key, chain = I[:32], I[32:]
    n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    for part in path.split("/")[1:]:
        hardened = part.endswith("'")
        idx = int(part.rstrip("'"))
        if hardened:
            idx += 0x80000000
            data = b"\x00" + key + idx.to_bytes(4, "big")
        else:
            pub = PrivateKey(key).public_key.format(compressed=True)
            data = pub + idx.to_bytes(4, "big")
        I = hmac_sha512(chain, data)
        il = int.from_bytes(I[:32], "big")
        k = (il + int.from_bytes(key, "big")) % n
        key = k.to_bytes(32, "big")
        chain = I[32:]
    return key

COMMON_PATHS = [
    "m/84'/0'/0'/0/0", "m/84'/0'/0'/0/1",
    "m/44'/0'/0'/0/0", "m/49'/0'/0'/0/0",
    "m/0'/0'/0'", "m/0/0",
]

def check_candidate(s: str) -> dict:
    s = s.strip()
    out = {"input_kind": None, "ok": False, "details": {}}
    hx = s[2:] if s.lower().startswith("0x") else s
    if all(c in "0123456789abcdefABCDEF" for c in hx) and len(hx) == 64:
        out["input_kind"] = "hex"
        d = priv_to_addrs(bytes.fromhex(hx))
        out["details"] = d
        out["ok"] = d["match_addr"] or d["match_pub"]
        return out
    if s and s[0] in "5KL" and 50 <= len(s) <= 52 and all(c in BASE58 for c in s):
        out["input_kind"] = "wif"
        try:
            priv, compressed = wif_to_priv(s)
            d = priv_to_addrs(priv)
            d["compressed_flag"] = compressed
            out["details"] = d
            out["ok"] = d["match_addr"] or d["match_pub"]
            return out
        except Exception as e:
            out["details"] = {"error": str(e)}
            return out
    words = s.split()
    if len(words) in (12, 15, 18, 21, 24):
        out["input_kind"] = "bip39"
        seed = pbkdf2_seed(s)
        results = []
        for path in COMMON_PATHS:
            priv = derive_bip32(seed, path)
            d = priv_to_addrs(priv)
            results.append({"path": path, "p2wpkh_c": d["p2wpkh_c"], "match_addr": d["match_addr"]})
            if d["match_addr"] or d["match_pub"]:
                out["ok"] = True
                out["details"] = {"path": path, **d}
                return out
        out["details"] = {"tried": results}
        return out
    out["details"] = {"error": "unrecognized format"}
    return out

def selftest():
    priv = (1).to_bytes(32, "big")
    d = priv_to_addrs(priv)
    assert d["p2wpkh_c"] == "bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4", d["p2wpkh_c"]
    wif = "KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn"
    r = check_candidate(wif)
    assert r["details"]["p2wpkh_c"] == "bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4"
    assert not r["ok"]
    assert hash160(TARGET_PUB) == TARGET_HASH160
    assert p2wpkh(TARGET_PUB) == TARGET
    # decode target
    hrp, data = bech32_decode(TARGET)
    assert hrp == "bc"
    prog = bytes(convertbits(data[1:], 5, 8, False))
    assert prog == TARGET_HASH160
    print("selftest OK")
    print("target", TARGET)
    print("hash160", TARGET_HASH160.hex())
    print("pub", TARGET_PUB.hex())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate", nargs="?", help="WIF / hex / BIP39")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest or not args.candidate:
        selftest()
        if not args.candidate:
            return
    r = check_candidate(args.candidate)
    safe = {
        "input_kind": r["input_kind"],
        "ok": r["ok"],
        "match_addr": r["details"].get("match_addr"),
        "match_pub": r["details"].get("match_pub"),
        "derived_addr": r["details"].get("p2wpkh_c"),
        "derived_pub": r["details"].get("pub_c"),
        "path": r["details"].get("path"),
        "error": r["details"].get("error"),
    }
    if r["input_kind"] == "bip39" and not r["ok"]:
        safe["tried_paths"] = [t["path"] for t in r["details"].get("tried", [])]
    print(safe)
    if r["ok"]:
        with open(SOLUTION_PATH, "w") as f:
            f.write(args.candidate.strip() + "\n")
            f.write(f"kind={r['input_kind']}\n")
            f.write(f"addr={r['details'].get('p2wpkh_c')}\n")
            f.write(f"pub={r['details'].get('pub_c')}\n")
            if r["details"].get("path"):
                f.write(f"path={r['details']['path']}\n")
        os.chmod(SOLUTION_PATH, 0o600)
        print({"wrote": SOLUTION_PATH})

if __name__ == "__main__":
    main()
