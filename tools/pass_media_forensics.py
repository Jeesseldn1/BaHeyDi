#!/usr/bin/env python3
"""Offline media forensics for Gem Finder 9vw04 hint media + pipeline sanity test.
Research only. Writes SOLUTION.txt (0600) solely if a media-derived scalar matches TARGET_PUB/HASH160."""
from __future__ import annotations
import hashlib, json, os, re, struct, sys, itertools, math, time, zlib
from collections import Counter
sys.path.insert(0, "/workspace/gemfinder/tools")
import numpy as np
from PIL import Image, ExifTags
import common_gf as C

ROOT = "/workspace/gemfinder"; CL = f"{ROOT}/clues"; MF = f"{CL}/media_forensics"
OUT = f"{CL}/pass_media_forensics.json"; SOL = f"{ROOT}/SOLUTION.txt"
os.makedirs(MF, exist_ok=True)
EC = {"n": 0}; HITS = []

def sha(b): return hashlib.sha256(b).hexdigest()
def ascii_of(b, n=96): return "".join(chr(x) if 32 <= x < 127 else "." for x in b[:n])
def entropy(b):
    if not b: return 0.0
    c = Counter(b); n = len(b)
    return -sum(v/n*math.log2(v/n) for v in c.values())

def ec_scalar(label, priv32):
    EC["n"] += 1
    if C.priv_matches(priv32):
        wif = C.priv_to_wif_c(priv32)
        fd = os.open(SOL, os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600)
        os.write(fd, (wif+"\n").encode()); os.close(fd); os.chmod(SOL, 0o600)
        HITS.append(label)

def candidates_from_bytes(label, b):
    """Concrete candidate scalars from a payload: raw 32B, sha256, dsha256, hex-decoded, WIF text."""
    n = 0
    if len(b) == 32: ec_scalar(label+":raw32", b); n += 1
    if b:
        ec_scalar(label+":sha256", hashlib.sha256(b).digest()); ec_scalar(label+":dsha", C.dsha(b)); n += 2
    t = b.decode("latin1", "ignore").strip()
    if re.fullmatch(r"[0-9a-fA-F]{64}", t):
        ec_scalar(label+":hex64", bytes.fromhex(t)); n += 1
    for m in re.findall(r"[5KL][1-9A-HJ-NP-Za-km-z]{50,51}", t):
        EC["n"] += 1
        if C.wif_candidate_matches(m): HITS.append(label+":wifstr")
        n += 1
    return n

# ---------- JPEG ----------
def parse_jpeg(path):
    d = open(path, "rb").read()
    info = {"markers": [], "comments": [], "app": []}
    i = 2; sos_seen = False; eoi = None
    assert d[:2] == b"\xff\xd8"
    while i < len(d):
        if d[i] != 0xFF: i += 1; continue
        while i < len(d) and d[i] == 0xFF: i += 1
        m = d[i]; i += 1
        if m == 0xD9: eoi = i; break
        if m == 0 or 0xD0 <= m <= 0xD7 or m == 0x01: continue
        L = struct.unpack(">H", d[i:i+2])[0]; seg = d[i+2:i+L]
        name = f"FF{m:02X}"
        info["markers"].append(name)
        if m == 0xFE: info["comments"].append(seg.decode("latin1"))
        if 0xE0 <= m <= 0xEF: info["app"].append({"marker": name, "len": L, "head": ascii_of(seg, 40)})
        if m == 0xDA:  # entropy-coded data until next non-RST marker
            i += L
            while i < len(d):
                if d[i] == 0xFF and d[i+1] not in (0, 0xFF) and not (0xD0 <= d[i+1] <= 0xD7): break
                i += 1
            continue
        i += L
    info["eoi_end"] = eoi; info["size"] = len(d)
    trailing = d[eoi:] if eoi else b""
    info["trailing_len"] = len(trailing)
    info["trailing_nonpad"] = len(trailing.strip(b"\x00\xff\n\r ")) if trailing else 0
    if trailing:
        info["trailing_hex"] = trailing[:128].hex(); info["trailing_ascii"] = ascii_of(trailing, 128)
    return info, d, trailing

def lsb_report(img, label):
    a = np.array(img.convert("RGB"))
    rep = {}
    for ci, cn in enumerate("RGB"):
        for bit in (0, 1):
            plane = ((a[..., ci] >> bit) & 1).astype(np.uint8).flatten()
            by = np.packbits(plane).tobytes()
            by_lsbfirst = np.packbits(plane.reshape(-1, 8)[:, ::-1].reshape(-1)).tobytes() if len(plane) % 8 == 0 else b""
            key = f"{cn}{bit}"
            def ptxt(b):
                runs = re.findall(rb"[ -~]{8,}", b[:2_000_000]); return len(runs), (runs[0][:60].decode() if runs else "")
            sig = []
            for nm, sg in (("PNG", b"\x89PNG"), ("PK", b"PK\x03\x04"), ("JFIF", b"\xff\xd8\xff"), ("GIF", b"GIF8"), ("7z", b"7z\xbc\xaf"), ("RAR", b"Rar!"), ("PDF", b"%PDF")):
                if sg in by or (by_lsbfirst and sg in by_lsbfirst): sig.append(nm)
            nr, first = ptxt(by)
            rep[key] = {"ones_frac": round(float(plane.mean()), 4), "entropy_bytes": round(entropy(by[:200000]), 3),
                        "ascii_runs>=8": nr, "first_run": first, "signatures": sig,
                        "header_head": by[:16].hex()}
            # concrete payload only if clean ASCII-ish prefix (not stego key guessing)
            head = by[:64]
            if head and sum(32 <= x < 127 for x in head) >= 60:
                rep[key]["READABLE_HEAD"] = ascii_of(head, 64)
    # row-wise: LSB of first row/col as text
    return rep

def img_stats(path):
    im = Image.open(path); info = {"format": im.format, "mode": im.mode, "size": im.size}
    exif = {}
    try:
        ex = im.getexif()
        for k, v in ex.items(): exif[ExifTags.TAGS.get(k, str(k))] = str(v)[:80]
    except Exception as e: exif["err"] = str(e)
    info["exif"] = exif; info["info_keys"] = {k: (str(v)[:80]) for k, v in im.info.items() if k not in ("exif", "icc_profile")}
    info["has_icc"] = "icc_profile" in im.info; info["xmp_in_bytes"] = False
    return im, info

def scan_file(name):
    p = f"{CL}/{name}"
    if not os.path.exists(p): return {"present": False}
    d = open(p, "rb").read()
    r = {"present": True, "size": len(d), "sha256": sha(d), "file_magic": ascii_of(d[:12], 12)}
    r["xmp_marker"] = b"<x:xmpmeta" in d or b"http://ns.adobe.com/xap" in d
    r["iptc_marker"] = b"Photoshop 3.0" in d
    r["strings_ge12"] = [s.decode() for s in re.findall(rb"[ -~]{12,}", d)[:10]]
    if d[:2] == b"\xff\xd8":
        jinfo, dd, trailing = parse_jpeg(p); r["jpeg"] = jinfo
        im, st = img_stats(p); r.update(st)
        rgb = im.convert("RGB"); a = np.array(rgb)
        r["unique_colours"] = int(len(np.unique(a.reshape(-1, 3), axis=0)))
        r["lsb"] = lsb_report(rgb, name)
        r["lsb_readable_hits"] = [k for k, v in r["lsb"].items() if "READABLE_HEAD" in v]
        r["lsb_signature_hits"] = {k: v["signatures"] for k, v in r["lsb"].items() if v["signatures"]}
        # concrete finds only: trailing payload + COM
        n = 0
        if jinfo["trailing_nonpad"]: n += candidates_from_bytes(name+":trailing", trailing)
        for ci, c in enumerate(jinfo["comments"]): n += candidates_from_bytes(f"{name}:COM{ci}", c.encode("latin1"))
        r["candidate_checks"] = n
    return r

# ---------- MP4 ----------
def walk_atoms(d, off, end, depth=0, out=None):
    out = [] if out is None else out
    containers = {b"moov", b"trak", b"mdia", b"minf", b"stbl", b"udta", b"meta", b"edts", b"dinf", b"mvex"}
    while off + 8 <= end:
        sz, typ = struct.unpack(">I4s", d[off:off+8]); hdr = 8
        if sz == 1: sz = struct.unpack(">Q", d[off+8:off+16])[0]; hdr = 16
        elif sz == 0: sz = end - off
        if sz < hdr: break
        out.append({"depth": depth, "type": typ.decode("latin1"), "off": off, "size": sz})
        if typ in containers:
            sub = off + hdr + (4 if typ == b"meta" else 0)
            walk_atoms(d, sub, off+sz, depth+1, out)
        off += sz
    return out

def scan_mp4(name, n_frames_png=0):
    p = f"{CL}/{name}"
    if not os.path.exists(p): return {"present": False}
    d = open(p, "rb").read()
    r = {"present": True, "size": len(d), "sha256": sha(d)}
    atoms = walk_atoms(d, 0, len(d)); r["atoms"] = [(("  "*a["depth"])+a["type"], a["size"]) for a in atoms]
    top = [a for a in atoms if a["depth"] == 0]
    r["top_level"] = [(a["type"], a["size"]) for a in top]
    last_end = max(a["off"]+a["size"] for a in top) if top else 0
    r["parsed_end"] = last_end; r["trailing_after_atoms"] = len(d) - last_end
    r["has_udta_or_meta"] = [a["type"] for a in atoms if a["type"] in ("udta", "meta", "©cmt", "ilst", "free", "skip")]
    r["xmp_marker"] = b"xmpmeta" in d
    r["comment_atoms"] = [a for a in atoms if a["type"].startswith("©")]
    # free/skip payload
    for a in atoms:
        if a["type"] in ("free", "skip", "udta", "meta"):
            payload = d[a["off"]+8:a["off"]+a["size"]]
            r.setdefault("free_payloads", []).append({"type": a["type"], "len": len(payload), "nonzero": len(payload.strip(b"\x00")), "ascii": ascii_of(payload, 64)})
            if payload.strip(b"\x00"): candidates_from_bytes(f"{name}:{a['type']}", payload.strip(b"\x00"))
    # SEI user_data_unregistered NAL (type 6) text in mdat
    sei = re.findall(rb"x264 - core[ -~]{0,400}", d)
    r["x264_sei"] = [s.decode()[:200] for s in sei[:2]]
    r["strings_ge16"] = [s.decode() for s in re.findall(rb"[ -~]{16,}", d)[:12]]
    return r

def lsb_video_frames(name, tag):
    """LSB planes of extracted PNG frames (diagnostic)."""
    res = {}
    for f in sorted(os.listdir(MF)):
        if f.startswith(tag) and f.endswith(".png"):
            im = Image.open(f"{MF}/{f}").convert("RGB")
            rep = lsb_report(im, f)
            res[f] = {"readable": [k for k, v in rep.items() if "READABLE_HEAD" in v], "sig": {k: v["signatures"] for k, v in rep.items() if v["signatures"]},
                      "mean_ones": {k: v["ones_frac"] for k, v in rep.items() if k.endswith("0")}}
    return res

# ---------- table.jpg ----------
def table_analysis():
    import colorsys
    im = Image.open(f"{CL}/table.jpg").convert("RGB"); a = np.array(im); H, W, _ = a.shape
    k = W/1024.0   # coordinates below were read off a 1024-wide view
    S = lambda v: int(round(v*k))
    out = {"size": [W, H], "scale_vs_1024view": round(k, 4), "unique_colours": int(len(np.unique(a.reshape(-1, 3), axis=0)))}
    blk = (a.sum(2) < 120); out["black_px_total"] = int(blk.sum())
    sub = blk[S(150):S(300), S(400):S(640)]; ys, xs = np.where(sub)
    out["hash_bbox_xy"] = [int(xs.min()+S(400)), int(ys.min()+S(150)), int(xs.max()+S(400)), int(ys.max()+S(150))]
    out["hash_black_px"] = int(sub.sum())
    # plate interior outside the '#': any non-grey / non-white chroma or dark pixels?
    plate = a[S(125):S(330), S(300):S(720)].astype(int)
    bx0, by0, bx1, by1 = out["hash_bbox_xy"]
    mask = np.ones(plate.shape[:2], bool)
    mask[max(by0-S(125)-6, 0):by1-S(125)+6, max(bx0-S(300)-6, 0):bx1-S(300)+6] = False   # exclude '#'
    # keep only inside plate ellipse approx: pixels brighter than 200 mean
    lum = plate.mean(2); inside = mask & (lum > 150)
    chroma = (plate.max(2) - plate.min(2))
    out["plate_nonhash_px"] = int(inside.sum()); out["plate_nonhash_max_chroma"] = int(chroma[inside].max())
    out["plate_nonhash_dark_px(<100)"] = int(((lum < 100) & mask & (lum>0)).sum())
    out["plate_lum_range_nonhash"] = [float(lum[inside].min()), float(lum[inside].max())]
    # contrast stretches saved
    pl = np.array(im.convert("L").crop((S(290), S(110), S(740), S(340)))).astype(float)
    Image.fromarray(np.clip((pl-215)*10, 0, 255).astype(np.uint8)).save(f"{MF}/table_plate_contraststretch.png")
    # rainbow gradient along top surface (y=165 of 1024 view, left of plate) and apron front (y=400)
    for tag, y in (("top_surface_y150", 150), ("front_apron_y400", 400)):
        row = []
        for x in range(60, 980, 80):
            r, g, bl = a[S(y), S(x)]; h, sa, v = colorsys.rgb_to_hsv(r/255, g/255, bl/255)
            row.append({"x1024": x, "rgb": [int(r), int(g), int(bl)], "hue_deg": round(h*360, 1)})
        out["gradient_"+tag] = row
    bg = a[S(780):S(800), S(300):S(700)].reshape(-1, 3); out["background_unique"] = int(len(np.unique(bg, axis=0))); out["background_mean"] = bg.mean(0).round(2).tolist()
    out["tesseract"] = "not installed; visual inspection of 4x zoom + contrast-stretched plate shows only a black '#' glyph, no hidden text"
    return out

# ---------- Section B: sanity ----------
def sanity_test():
    BASE58 = C.BASE58; res = {}
    # 1. fixed k=2 + random key
    for label, priv in (("k=2", (2).to_bytes(32, "big")), ("random", os.urandom(32))):
        wif = C.priv_to_wif_c(priv)
        res[label] = {"wif_len": len(wif), "wif_prefix": wif[0], "check_py_style_match": bool(C.wif_candidate_matches(wif) is not None)}
    # EC verify against that key's own pubkey (target-agnostic)
    from coincurve import PrivateKey
    def match_planted(wif, pub): 
        payload = C.b58check_valid(wif)
        if payload is None or payload[0] != 0x80: return False
        priv = payload[1:-1] if len(payload) == 34 else payload[1:]
        return PrivateKey(priv).public_key.format(compressed=True) == pub
    # also confirm the real check.py API
    import importlib.util
    spec = importlib.util.spec_from_file_location("check", f"{ROOT}/tools/check.py"); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
    priv2 = (2).to_bytes(32, "big"); w2 = C.priv_to_wif_c(priv2)
    p2, comp = chk.wif_to_priv(w2); a2 = chk.priv_to_addrs(p2)
    res["check_py_roundtrip_k2"] = {"priv_ok": p2 == priv2, "compressed": comp, "pub_c": a2["pub_c"],
                                    "pub_expected": PrivateKey(priv2).public_key.format(compressed=True).hex(),
                                    "pub_equal": a2["pub_c"] == PrivateKey(priv2).public_key.format(compressed=True).hex()}
    # 2. planted wildcard recovery using minimal copy of the pass_wildcard_rainbow Base58Fill path
    import random; rng = random.Random(1337)
    def b58_to_bytes(s):
        n = 0
        for ch in s:
            i = BASE58.find(ch)
            if i < 0: return None
            n = n*58 + i
        raw = n.to_bytes((n.bit_length()+7)//8 or 1, "big"); pad = len(s) - len(s.lstrip("1")); return b"\x00"*pad + raw
    def fill_valid(win, wset, prefixes=None):
        pos = [i for i, c in enumerate(win) if c in wset]
        found = []
        for combo in itertools.product(BASE58, repeat=len(pos)):
            ch = list(win)
            for p, v in zip(pos, combo): ch[p] = v
            s = "".join(ch); raw = b58_to_bytes(s)
            if raw is None or len(raw) < 5: continue
            if hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4] == raw[-4:]: found.append(s)
        return pos, found
    tests = []
    planted_priv = os.urandom(32); planted_wif = C.priv_to_wif_c(planted_priv)
    planted_pub = PrivateKey(planted_priv).public_key.format(compressed=True)
    for nwild in (1, 2):
        positions = sorted(rng.sample(range(1, 52), nwild))
        w = list(planted_wif); orig = [w[p] for p in positions]
        subs = ["0", "O", "I", "l"]
        for j, p in enumerate(positions): w[p] = subs[(j*2) % 4] if nwild == 2 else "0"
        masked = "".join(w)
        # embed in noisy stream, slide 52-windows (as pass does)
        stream = "".join(rng.choice(BASE58) for _ in range(40)) + masked + "".join(rng.choice(BASE58) for _ in range(40))
        t0 = time.time(); recovered = []; nwin = 0; nwild_win = 0
        for s in range(len(stream)-51):
            win = stream[s:s+52]
            k = sum(c in "0OIl" for c in win)
            if not (1 <= k <= 2): continue
            nwild_win += 1
            if k == 2 and nwild == 2 or k == 1:
                _, f = fill_valid(win, set("0OIl"))
                recovered += f
        ok_cs = planted_wif in recovered
        ec_ok = any(match_planted(x, planted_pub) for x in recovered)
        tests.append({"wildcards": nwild, "positions": positions, "orig_chars": orig, "masked_prefix": masked[:12]+"...",
                      "windows_with_wildcards": nwild_win, "recovered_checksum_valid": len(recovered),
                      "planted_recovered": ok_cs, "ec_match_planted_pub": ec_ok, "secs": round(time.time()-t0, 1)})
    res["wildcard_fill"] = tests
    res["PASS"] = bool(res["check_py_roundtrip_k2"]["pub_equal"] and all(t["planted_recovered"] and t["ec_match_planted_pub"] for t in tests))
    # negative control: target pubkey must NOT match planted keys
    res["negative_control_target_nomatch"] = not C.priv_matches(planted_priv)
    # positive control of target-check path: k=2 is not target; confirm priv_matches false, and that match function returns True for a key whose pub we inject
    return res

def main():
    rep = {"ts": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "targets": {"pub": C.TARGET_PUB.hex() if isinstance(C.TARGET_PUB, bytes) else C.TARGET_PUB}}
    files = {}
    for n in ("shanks.jpg", "table.jpg", "puzzle.jpg", "puzzle_orig.jpg", "tweet_media_fresh.jpg", "face_value.jpg", "nov27_thumb.jpg"):
        files[n] = scan_file(n)
    files["rainbow.mp4"] = scan_mp4("rainbow.mp4"); files["nov27.mp4"] = scan_mp4("nov27.mp4"); files["nov27.gif"] = {"sha256": sha(open(f"{CL}/nov27.gif","rb").read()), "note": "actually MP4 container; identical bytes to nov27.mp4"}
    files["rainbow.mp4"]["frame_lsb"] = lsb_video_frames("rainbow", "rainbow_f")
    files["nov27.mp4"]["frame_lsb"] = lsb_video_frames("nov27", "nov27_f")
    rep["files"] = files
    rep["puzzle_identity"] = {"puzzle==puzzle_orig==tweet_media_fresh": files["puzzle.jpg"]["sha256"] == files["puzzle_orig.jpg"]["sha256"] == files["tweet_media_fresh.jpg"]["sha256"]}
    rep["table"] = table_analysis()
    rep["sanity"] = sanity_test()
    rep["ec_checks"] = EC["n"]; rep["hits"] = HITS; rep["solution_written"] = bool(HITS)
    json.dump(rep, open(OUT, "w"), indent=1, default=str)
    print(json.dumps({"ec": EC["n"], "hits": HITS, "sanity_pass": rep["sanity"]["PASS"]}))
if __name__ == "__main__": main()
