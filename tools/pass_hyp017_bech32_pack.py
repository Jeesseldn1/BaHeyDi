#!/usr/bin/env python3
"""HYP-017: bech32 5-bit packing of the token + address-alignment negative + digit->Base58 maps."""
from __future__ import annotations
import json, sys
sys.path.insert(0, "/workspace/gemfinder/tools")
import hyp1517_common as K
from pass_hyp016_zero_skip import VARIANTS, streams_for
C = K.C
LOG = K.ROOT / "clues/pass_hyp017_bech32_pack.json"
BECH = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
B58 = K.BASE58


def pack_bits(vals, msb=True, pad="right"):
    bits = ""
    for v in vals:
        b = format(v, "05b")
        bits += b if msb else b[::-1]
    out = {}
    L = len(bits)
    for padname in ("right", "left"):
        pad_n = (-L) % 8
        bb = bits + "0" * pad_n if padname == "right" else "0" * pad_n + bits
        out[padname] = int(bb, 2).to_bytes(len(bb) // 8, "big")
    out["nopad_int"] = int(bits, 2).to_bytes((L + 7) // 8, "big")
    return out


def alignment_log():
    addr = C.TARGET
    res = {"address": addr, "address_len": len(addr)}
    res["token_variants_found_in_address"] = {t: [i for i in range(len(addr)) if addr.startswith(t, i)]
                                              for t in ("9vw04", "9vwo4", "9vwO4")}
    res["token_at_alignments_6_12_31_37"] = {a: addr[a:a + 5] == K.TOKEN for a in (6, 12, 31, 37)}
    res["addr_slices_at_alignments"] = {a: addr[a:a + 5] for a in (6, 12, 31, 37)}  # public address text
    a36 = addr[:-6]
    res["mask36_equals_address_minus_checksum"] = (K.MASK36 == a36)
    res["address_minus_checksum_len"] = len(a36)
    res["mask_vs_addr_minus_cksum_char_matches_nonstar"] = sum(1 for m, a in zip(K.MASK36, a36) if m != "*" and m == a)
    res["mask_vs_addr_after_hrp_len36_matches_nonstar"] = sum(1 for m, a in zip(K.MASK36, addr[3:39]) if m != "*" and m == a)
    res["token_bech32_charset_ok"] = all(ch in BECH for ch in K.TOKEN)
    res["token_bech32_values"] = [BECH.index(ch) for ch in K.TOKEN]
    return res


def bech32_pack_sweep(o):
    vals = [BECH.index(c) for c in K.TOKEN]
    sets = {"tok": vals, "tok2": vals + vals,
            "tok_rev": vals[::-1], "tok_gap25": vals + [0] * 20 + vals}
    n = 0
    for name, v in sets.items():
        for msb in (True, False):
            for pn, b in pack_bits(v, msb).items():
                tag = f"pack|{name}|{'msb' if msb else 'lsb'}|{pn}"
                n += 1
                o.scalar_bytes(b, tag)
                o.scalar(int.from_bytes(C.sha256(b), "big"), tag + "|sha")
                o.scalar(int.from_bytes(C.dsha(b), "big"), tag + "|dsha")
                # as key bytes left/right padded to 32, wrapped 0x80||key[||01]||chk then WIF check
                for kp, key in (("lpad", b.rjust(32, b"\0")[-32:]), ("rpad", b.ljust(32, b"\0")[:32])):
                    for comp in (True, False):
                        payload = b"\x80" + key + (b"\x01" if comp else b"")
                        w = C.b58encode(payload + C.dsha(payload)[:4])
                        o.wif(w, tag + f"|{kp}|{'c' if comp else 'u'}")
        # base-32 integer of the values
        x = 0
        for q in v: x = x * 32 + q
        o.scalar(x, f"b32int|{name}")
        x = 0
        for q in v[::-1]: x = x * 32 + q
        o.scalar(x, f"b32int_le|{name}")
    return n


def digit_b58(s): return "".join(B58[int(d)] for d in s)


def digit_map_sweep(o, g):
    H = K.helices(g)
    streams = {f"helix:{l}": d for l, d in H.items()}
    streams.update({f"helixcat:{n}": d for n, d in K.helix_orders(H).items()})
    for name, skip in VARIANTS.items():
        for tag, s in streams_for(g, name, skip).items():
            if "|digits" in tag:
                streams[tag] = s
    # plain digit matrix row/col major (no skipping) as baseline
    streams["digits_row"] = "".join(g[r][c][1] for r in range(21) for c in range(25))
    streams["digits_col"] = "".join(g[r][c][1] for c in range(25) for r in range(21))
    n = 0
    for tag, s in list(streams.items()):
        streams[tag + "|rev"] = s[::-1]
    for tag, s in streams.items():
        m = digit_b58(s); n += 1
        o.wif_windows_of(m, f"dmap|{tag}")
        o.hash_scalars(m, f"dmap|{tag}")
    return n


def selftest():
    # pack_bits: [5,12,14,15,21] msb nopad => 25 bits int round-trip
    v = [5, 12, 14, 15, 21]
    b = pack_bits(v, True)["nopad_int"]
    bits = "".join(format(x, "05b") for x in v)
    ok1 = int.from_bytes(b, "big") == int(bits, 2) and len(b) == 4
    ok2 = digit_b58("0123") == "1234" and digit_b58("9") == "A"
    # planted: key derived from packed token -> detector must fire
    planted = pack_bits(v, True)["left"].rjust(32, b"\0")
    o = K.Oracle(write_solution=False, priv_fn=lambda k: k == planted, wif_fn=lambda w: False)
    bech32_pack_sweep(o)
    ok3 = len(o.hits) >= 1
    o2 = K.Oracle(write_solution=False, priv_fn=lambda k: False, wif_fn=lambda w: False)
    bech32_pack_sweep(o2); ok4 = len(o2.hits) == 0
    ok5 = BECH.index("0") == 15 and [BECH.index(c) for c in "9vw04"] == [5, 12, 14, 15, 21]
    return {"pack_roundtrip": ok1, "digit_map": ok2, "plant_detected": ok3,
            "negative_no_hit": ok4, "token_values": ok5, "pass": all([ok1, ok2, ok3, ok4, ok5])}


def main():
    st = selftest()
    if not st["pass"]:
        print("SELFTEST FAIL", st); sys.exit(2)
    g = K.load_pairs()
    o = K.Oracle()
    al = alignment_log()
    npk = bech32_pack_sweep(o)
    ec_after_pack = o.summary()
    ndm = digit_map_sweep(o, g)
    out = {"hyp": "HYP-017", "title": "bech32 pack + address alignment + digit->Base58 maps",
           "run_at": K.now_sgt(), "offline": True, "selftest": st, "alignment": al,
           "pack_variants": npk, "ec_after_pack": ec_after_pack,
           "digit_map_streams": ndm, "ec": o.summary(),
           "verdict": "HIT" if o.hits else "MISS",
           "kill": "0 EC / 0 valid WIF"}
    K.write_log(LOG, out)
    print(json.dumps({k: out[k] for k in ("verdict", "pack_variants", "digit_map_streams", "ec", "selftest")}))
    print(json.dumps({k: al[k] for k in al if k != "address"}))

if __name__ == "__main__":
    main()
