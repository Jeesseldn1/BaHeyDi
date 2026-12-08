#!/usr/bin/env python3
"""Probes: table.jpg OCR, post-metadata strides, alternate encodings."""
from __future__ import annotations
import hashlib, hmac, json, os, re, sys, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageEnhance
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
CAP_WIN = 200_000
CAP_HASH = 50_000
stats = {"windows": 0, "cksum_valid": 0, "ec": 0, "hash": 0, "hits": 0}
SOLUTION = ROOT / "SOLUTION.txt"

def write_sol(kind, material, tag):
    with open(SOLUTION, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\n")
        f.write(f"tag={tag}\n")
        f.write(f"addr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    stats["hits"] = 1

def ecp(priv32, tag) -> bool:
    if len(priv32) != 32: return False
    v = int.from_bytes(priv32, "big")
    if not (1 <= v < N): return False
    stats["ec"] += 1
    if C.priv_matches(priv32):
        write_sol("hex", priv32.hex(), tag)
        return True
    return False

def chk_wif(w, tag) -> bool:
    if not w or len(w) not in (51, 52) or w[0] not in "5KL": return False
    if not all(c in C.B58SET for c in w): return False
    stats["windows"] += 1
    pl = C.b58check_valid(w)
    if pl is None: return False
    stats["cksum_valid"] += 1
    if pl[0] != 0x80: return False
    priv = pl[1:-1] if len(pl) == 34 and pl[-1] == 0x01 else pl[1:]
    stats["ec"] += 1
    if C.priv_matches(priv):
        write_sol("wif", w, tag)
        return True
    return False

def hash_check(data: bytes, tag: str) -> bool:
    digs = [
        ("sha", hashlib.sha256(data).digest()),
        ("dsha", C.dsha(data)),
        ("512a", hashlib.sha512(data).digest()[:32]),
        ("512b", hashlib.sha512(data).digest()[32:]),
        ("sha3", hashlib.sha3_256(data).digest()),
        ("blake", hashlib.blake2b(data, digest_size=32).digest()),
    ]
    for h, d in digs:
        stats["hash"] += 1
        if ecp(d, tag + ":" + h): return True
        if stats["hash"] >= CAP_HASH: return False
    return False

def hmac_check(msg: bytes, tag: str, keys=(b"9vw04", b"Brian", b"mirror", b"rainbow", b"Shanks", b"GemFinder")) -> bool:
    for k in keys:
        stats["hash"] += 1
        if ecp(hmac.new(k, msg, hashlib.sha256).digest(), tag + ":hmac_" + k.decode()):
            return True
        if stats["hash"] >= CAP_HASH: return False
    return False

def slide_wif(s, tag) -> bool:
    for ss, lab in ((s, "fwd"), (s[::-1], "rev")):
        for wl in (52, 51):
            if len(ss) < wl: continue
            step = 1 if len(ss) - wl < 3000 else max(1, (len(ss) - wl) // 2000)
            for st in range(0, len(ss) - wl + 1, step):
                if stats["windows"] >= CAP_WIN: return False
                if chk_wif(ss[st:st + wl], f"{tag}:{lab}:{st}"): return True
    return False

def probe_table():
    path = ROOT / "clues/table.jpg"
    im = Image.open(path).convert("RGB")
    w, h = im.size
    results = {"image_size": [w, h], "ocr_strings": [], "unique_texts": []}
    crops = {
        "full": im,
        "center": im.crop((int(w * 0.25), int(h * 0.25), int(w * 0.75), int(h * 0.75))),
        "plate_tight": im.crop((int(w * 0.35), int(h * 0.35), int(w * 0.65), int(h * 0.65))),
    }
    variants = {}
    for name, crop in crops.items():
        arr = np.array(crop)
        variants[f"{name}_raw"] = crop
        variants[f"{name}_gray"] = ImageOps.grayscale(crop)
        variants[f"{name}_contrast"] = ImageEnhance.Contrast(crop).enhance(2.5)
        variants[f"{name}_invert"] = ImageOps.invert(ImageOps.grayscale(crop).convert("RGB"))
        g = np.array(ImageOps.grayscale(crop))
        for thr, tn in ((100, "t100"), (160, "t160"), (200, "t200")):
            bw = Image.fromarray(((g > thr) * 255).astype(np.uint8))
            variants[f"{name}_{tn}"] = bw
        for i, ch in enumerate("RGB"):
            variants[f"{name}_ch{ch}"] = Image.fromarray(arr[:, :, i])
    try:
        import easyocr
        reader = easyocr.Reader(["en"], gpu=False, verbose=False)
        ocr_found = []
        keys = [k for k in variants if any(x in k for x in (
            "full_raw", "full_contrast", "full_invert", "full_gray", "full_t",
            "center_raw", "center_contrast", "center_invert", "center_t",
            "plate_tight_raw", "plate_tight_contrast", "plate_tight_invert", "plate_tight_t",
            "plate_tight_ch", "center_chR", "center_chG", "center_chB"))]
        for k in keys[:28]:
            img = variants[k]
            if img.mode != "RGB":
                img = img.convert("RGB")
            if img.width < 400:
                img = img.resize((img.width * 3, img.height * 3), Image.LANCZOS)
            try:
                res = reader.readtext(np.array(img), detail=1, paragraph=False)
            except Exception as e:
                results.setdefault("ocr_errors", []).append(f"{k}:{e}")
                continue
            for item in res:
                text = (item[1] or "").strip()
                conf = float(item[2])
                if text:
                    ocr_found.append({"variant": k, "text": text, "conf": conf})
        results["ocr_strings"] = ocr_found
        results["unique_texts"] = sorted({x["text"] for x in ocr_found})
    except Exception as e:
        results["ocr_error"] = str(e)
    return results

def parse_hints():
    entries = []
    for d in [ROOT / "clues/sources", Path("/workspace/gemfinder_pack/hints")]:
        if not d.is_dir():
            continue
        for md in sorted(d.glob("gemfinderofx-*.md")):
            text = md.read_text(errors="ignore")
            fm = {}
            m = re.match(r"^---\n(.*?)\n---", text, re.S)
            if m:
                for line in m.group(1).splitlines():
                    if ":" in line:
                        k, v = line.split(":", 1)
                        fm[k.strip()] = v.strip().strip('"').strip("'")
            url = fm.get("url", "")
            mid = None
            mm = re.search(r"/status/(\d+)", url)
            if mm: mid = mm.group(1)
            if not mid:
                mm = re.search(r"-(\d{10,})\.md$", md.name)
                if mm: mid = mm.group(1)
            date = fm.get("date", "")
            quotes = []; cur = []
            for line in text.splitlines():
                if line.startswith(">"):
                    q = re.sub(r"^>\s?", "", line).strip()
                    if q and not q.startswith("!["):
                        cur.append(q)
                else:
                    if cur:
                        quotes.append(" ".join(cur)); cur = []
            if cur: quotes.append(" ".join(cur))
            entries.append({"file": md.name, "date": date, "post_id": mid, "quotes": quotes,
                            "quote_text": " ".join(quotes)})
    seen = set(); uniq = []
    for e in entries:
        key = e["post_id"] or e["file"]
        if key in seen: continue
        seen.add(key); uniq.append(e)
    uniq.sort(key=lambda e: (e["date"] or "", e["post_id"] or ""))
    return uniq

def b58map_stream(s):
    out = []
    for ch in s:
        if ch == "0" or ch == "O": out.append("o")
        elif ch == "I": out.append("i")
        elif ch.isdigit() or ch.isalpha(): out.append(ch)
    return "".join(out)

def main():
    t0 = time.time()
    print("=== A: table.jpg OCR ===", flush=True)
    ocr = probe_table()
    print("OCR unique:", ocr.get("unique_texts"), flush=True)
    for t in ocr.get("unique_texts") or []:
        hash_check(t.encode(), "table_ocr")
        hmac_check(t.encode(), "table_ocr")
        slide_wif(b58map_stream(t), "table_ocr_wif")
    for t in ["#", "rainbow table", "rainbowtable", "rainbow table #", "#rainbow", "hash"]:
        hash_check(t.encode(), "table_lit")
        hmac_check(t.encode(), "table_lit")

    print("=== B: post metadata ===", flush=True)
    entries = parse_hints()
    ids = [e["post_id"] for e in entries if e["post_id"]]
    dates = [e["date"] for e in entries if e["date"]]
    days = []
    for d in dates:
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})", d)
        if m: days.append(int(m.group(3)))
    id_concat = "".join(ids)
    last4 = "".join(i[-4:] for i in ids)
    last6 = "".join(i[-6:] for i in ids)
    day_seq = "".join(f"{d:02d}" for d in days)
    iso_digits = "".join(re.sub(r"\D", "", d) for d in dates)
    deltas = []
    for a, b in zip(ids, ids[1:]):
        try: deltas.append(str(abs(int(b) - int(a))))
        except Exception: pass
    delta_concat = "".join(deltas)
    small = set()
    for d in days:
        if 1 <= d <= 52: small.add(d)
    for i in ids:
        for n in (2, 3, 4):
            v = int(i[-n:])
            if 1 <= v <= 52: small.add(v)
            if 1 <= (v % 100) <= 52: small.add(v % 100)
    strides = sorted(set([1, 2, 3, 4, 5, 7, 9, 21, 25, 26] + [s for s in small if 1 <= s <= 52]))[:40]
    giants = [g for g in strides if g >= 9][:12]
    print(f"posts={len(entries)} day_seq={day_seq} strides={strides[:25]}", flush=True)

    for name, s in [("id_concat", id_concat), ("last4", last4), ("last6", last6),
                    ("day_seq", day_seq), ("iso_digits", iso_digits), ("deltas", delta_concat)]:
        if not s: continue
        hash_check(s.encode(), "meta_" + name)
        hmac_check(s.encode(), "meta_" + name)
        for phrase in ("Brian", "mirror", "9vw04", "rainbow", "Shanks", "GemFinder",
                       "Just your Brian", "look in the mirror"):
            hash_check((phrase + s).encode(), f"meta_{name}_{phrase}")
            hash_check((s + phrase).encode(), f"meta_{name}_{phrase}_post")
            if stats["hash"] >= CAP_HASH: break
        if stats["hash"] >= CAP_HASH: break

    rows, colours, meta = C.load_grid()
    flat = "".join(rows)
    def colour_stream(keep):
        return "".join(rows[r][c] for r in range(21) for c in range(50) if colours[r][c] in keep)
    grid_streams = {
        "full": flat,
        "nonrain": colour_stream({"grey", "white"}),
        "drop_pink": "".join(rows[r][c] for r in range(21) for c in range(50) if colours[r][c] != "pink"),
        "author_quotes": "\n".join(e["quote_text"] for e in entries if e["quote_text"]),
    }
    for sname, raw in grid_streams.items():
        mapped = b58map_stream(raw)
        for n in strides:
            if stats["windows"] >= CAP_WIN: break
            for off in range(min(n, 5)):
                sub = mapped[off::n]
                if len(sub) >= 51:
                    slide_wif(sub, f"meta_stride:{sname}:N{n}.o{off}")
            for b in (1, 2, 3, 4, 5):
                for g in giants[:6]:
                    if stats["windows"] >= CAP_WIN: break
                    i = 0; out = []; toggle = True; steps = 0
                    while 0 <= i < len(mapped) and len(out) < 55 and steps < len(mapped):
                        out.append(mapped[i])
                        i += b if toggle else g
                        toggle = not toggle; steps += 1
                    walked = "".join(out)
                    if len(walked) >= 51:
                        slide_wif(walked, f"meta_bg:{sname}:b{b}.g{g}")
        if stats["windows"] >= CAP_WIN: break

    print("=== C: alternate encodings ===", flush=True)
    post = (ROOT / "clues/post_2024-12-21.txt").read_text()
    shortlist = [
        post.strip(), post.replace("\n", " ").strip(),
        "Just your Brian", "Nope just your Brian and everything in the post",
        "Look in the mirror", "look in the mirror",
        "not taking things at face value", "The main idea of this is not taking things at face value",
        "I don't really like rainbows", "I don\u2019t really like rainbows", "I don't like rainbows",
        "rainbow", "rainbow table", "Daniel Shanks", "Shanks", "baby-step giant-step", "baby step giant step",
        "9vw04", "9vwo4", "GemFinder", "Gem Finder",
        "Everything for the private key can be found within this message",
        "Everything for the private key can be found within this message.",
        "the spelling is incorrect on purpose", "overlook the obvious",
        "WIF", "Brian", "brain", "brainwallet", "mirror", "face value",
    ]
    for p in list(shortlist):
        for tok in ("9vw04", "9vwo4"):
            shortlist += [tok + p, p + tok, tok + p + tok, tok + " " + p, p + " " + tok]
    for e in entries:
        for q in e["quotes"]:
            if 3 <= len(q) <= 200:
                shortlist.append(q)
    seen = set(); phrases = []
    for p in shortlist:
        if p and p not in seen:
            seen.add(p); phrases.append(p)
        if len(phrases) >= 300: break

    def enc_variants(p: str):
        yield "utf8", p.encode("utf-8")
        yield "utf8_bom", b"\xef\xbb\xbf" + p.encode("utf-8")
        yield "utf16le", p.encode("utf-16le")
        yield "utf16be", p.encode("utf-16be")
        yield "utf8_null", p.encode("utf-8") + b"\x00"
        yield "rev_bytes", p.encode("utf-8")[::-1]
        hx = p.encode("utf-8").hex()
        yield "hex_utf8", hx.encode("ascii")
        yield "sha_of_hex", hashlib.sha256(hx.encode("ascii")).digest()

    for p in phrases:
        if stats["hash"] >= CAP_HASH: break
        for ename, data in enc_variants(p):
            if ename == "sha_of_hex":
                stats["hash"] += 1
                if ecp(data, f"enc:{ename}"): break
            else:
                if hash_check(data, f"enc:{ename}"): break
            if stats["hash"] >= CAP_HASH: break

    summary = {
        "ocr_unique_texts": ocr.get("unique_texts") or [],
        "ocr_n_reads": len(ocr.get("ocr_strings") or []),
        "ocr_error": ocr.get("ocr_error"),
        "metadata_posts": len(entries),
        "post_ids": ids,
        "dates": dates,
        "day_seq": day_seq,
        "metadata_strides": strides,
        "windows": stats["windows"],
        "checksum_valid": stats["cksum_valid"],
        "hash_digests": stats["hash"],
        "EC_checks": stats["ec"],
        "hits": ("see SOLUTION.txt" if stats["hits"] else 0),
        "solution_written": SOLUTION.exists(),
        "encoding_phrases": len(phrases),
        "elapsed_sec": round(time.time() - t0, 2),
    }
    json.dump(summary, open(ROOT / "clues/pass_table_postmeta.json", "w"), indent=2)
    print(json.dumps(summary, indent=2))
    print("SOLUTION" if stats["hits"] else "NO MATCH")

if __name__ == "__main__":
    main()
