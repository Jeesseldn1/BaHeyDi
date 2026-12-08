import sys, json, hashlib
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid(); ORDER=meta["letter_order"]; N=C.N_ORDER
G=[[int(rows[r][2*c+1]) for c in range(25)] for r in range(21)]
R,Cc=21,25
TOKEN="9vw04"
post=open('clues/post_2024-12-21.txt').read()
# paragraph = main prose (first block before blank line)
paragraph=post.split('\n\n')[0].strip()
HITS=[]; stats={"ec":0,"cksum":0,"csvalid":0,"wifwin":0}; CS=[]; log={}
def ecp(b,tag):
    if len(b)!=32 or not(1<=int.from_bytes(b,'big')<N):return False
    stats["ec"]+=1
    if C.priv_matches(b):HITS.append(("priv",b.hex(),tag));return True
    return False
def chk_wif(w,tag):
    if not w or len(w)<51 or w[0] not in 'KL5':return False
    stats["wifwin"]+=1
    pl=C.b58check_valid(w)
    if pl is None:return False
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1;CS.append((w,tag))
        if C.wif_candidate_matches(w):HITS.append(("wif",w,tag));return True
    return False
def b58ch(ch):
    if ch=='0':return 'o'
    if ch=='I':return 'i'
    if ch.isdigit():return ch
    if not ch.isalpha():return None
    lc=ch.lower()
    return 'L' if lc=='l' else (lc if ch.isalpha() else None) if False else (ch if ch not in 'IO' else ('i' if ch=='I' else 'o'))
def readings(S, tag):
    if not S: return
    # 1/2 WIF windows
    if any(ch.isalpha() for ch in S):
        for st in range(0,max(1,len(S)-50)):
            chk_wif(S[st:st+52],tag); chk_wif(S[st:st+51],tag)
    # 3 decimal big-int -> 32 bytes (digits only)
    ds="".join(ch for ch in S if ch.isdigit())
    if ds:
        v=int(ds); hx=format(v,'x')
        for nm,hh in (("hf",hx[:64]),("hl",hx[-64:])):
            if len(hh)==64:
                try: ecp(bytes.fromhex(hh),tag+":"+nm)
                except: pass
        if v%N: ecp((v%N).to_bytes(32,'big'),tag+":modn")
        if len(ds)>=76:
            for wl in (76,77,78):
                for stp in range(0,len(ds)-wl+1):
                    vv=int(ds[stp:stp+wl])
                    if 0<vv<N: ecp(vv.to_bytes(32,'big'),tag+":dw")
        if len(ds)>=64:  # nibble pairs
            for stp in range(0,len(ds)-64+1):
                nib=ds[stp:stp+64]
                ecp(bytes(((int(nib[i])<<4)|int(nib[i+1])) for i in range(0,64,2)),tag+":nib")
    # 4 brainwallet
    ecp(hashlib.sha256(S.encode()).digest(),tag+":brain")
    ecp(C.dsha(S.encode()),tag+":brain_d")
    # 5 letters-only -> base58 windows
    lo="".join(b58ch(ch) for ch in S if ch.isalpha())
    if len(lo)>=51:
        for st in range(0,len(lo)-50): chk_wif(lo[st:st+52],tag+":LO"); chk_wif(lo[st:st+51],tag+":LO")

# ===== Algo 1 =====
def giant_step_walk(G, token="9vw04", target_len=52, prefer=(3,4), wrap=True, emit_before=False, seedc=None):
    r=int(token[0])%R
    if seedc is None:
        c=(ord(token[1])+ord(token[2])+ord(token[3])+int(token[4]))%Cc
    else: c=seedc%Cc
    out=[]
    for _ in range(target_len):
        if emit_before: out.append(str(G[r][c]))
        moved=False
        for dc in prefer:
            rr=(r+1)%R if wrap else r+1
            cc=(c+dc)%Cc if wrap else c+dc
            if not wrap and (rr>=R or cc>=Cc): continue
            if G[r][c]!=G[rr][cc]:
                r,c=rr,cc; moved=True
                if not emit_before: out.append(str(G[r][c]))
                break
        if not moved:
            c=Cc-1-c
            if not emit_before: out.append(str(G[r][c]))
    return "".join(out)

variants1={
 "A1": giant_step_walk(G,TOKEN,52),
 "A1_51": giant_step_walk(G,TOKEN,51),
 "A1_pref43": giant_step_walk(G,TOKEN,52,prefer=(4,3)),
 "A1_nowrap": giant_step_walk(G,TOKEN,52,wrap=False),
 "A1_before": giant_step_walk(G,TOKEN,52,emit_before=True),
 "A1_seed904": giant_step_walk(G,TOKEN,52,seedc=(9+0+4)),
 "A1_seedvw": giant_step_walk(G,TOKEN,52,seedc=(ord('v')+ord('w'))),
}
for nm,S in variants1.items():
    log[nm]={"len":len(S),"preview":S[:40]}
    readings(S,nm); readings(S[::-1],nm+"_rev")

# ===== Algo 2 =====
def mirror_bingo(Gm, shifts=[(1,3),(1,4)], target_len=52, last=False):
    marks=[]; coords=[]
    for r in range(R-1):
        for c in range(Cc):
            for dr,dc in shifts:
                if c+dc<Cc and Gm[r][c]==Gm[r+dr][c+dc]:
                    marks.append(Gm[r][c]); coords.append((r,c)); break
    sel=marks[-target_len:] if last else marks[:target_len]
    return "".join(map(str,sel)), coords
Mh=[row[::-1] for row in G]            # horizontal mirror
Mv=G[::-1]                             # vertical flip
variants2={
 "A2_h":mirror_bingo(Mh)[0],
 "A2_h_last":mirror_bingo(Mh,last=True)[0],
 "A2_v":mirror_bingo(Mv)[0],
 "A2_orig":mirror_bingo(G)[0],   # control
}
for nm,S in variants2.items():
    log[nm]={"len":len(S),"preview":S[:40]}
    readings(S,nm); readings(S[::-1],nm+"_rev")
# letters at mirrored mark coords via ORDER[(c-r)%26]
_,coords_h=mirror_bingo(Mh)
def letter(r,c):
    L=ORDER[(c-r)%26]; return 'o' if L=='O' else (L if L not in 'I' else 'i')
S_letters_h="".join(letter(r,c) for r,c in coords_h[:52])
log["A2_h_letters"]={"len":len(S_letters_h),"preview":S_letters_h[:40]}
readings(S_letters_h,"A2_h_letters"); readings(S_letters_h[::-1],"A2_h_letters_rev")

# ===== Algo 3 =====
def digit_index_paragraph(stream, paragraph, token="9vw04", target_len=52, mode='add', k=1, into='para'):
    base=ord(token[1])%5
    seq = list(paragraph) if into=='para' else list(ORDER)
    out=[]
    for d in stream:
        dd=int(d)
        if mode=='add': idx=dd+base
        elif mode=='mul': idx=dd*k
        else: idx=dd
        if idx<len(seq): out.append(seq[idx])
        if len(out)==target_len: break
    return "".join(out)
stream_long=giant_step_walk(G,TOKEN,200)
stream_a2=variants2["A2_h"]+variants2["A2_orig"]  # longer digit source
para_variants={
 "para":paragraph,
 "para_nospace":paragraph.replace(' ',''),
 "para_alnum":"".join(ch for ch in paragraph if ch.isalnum()),
 "para_letters":"".join(ch for ch in paragraph if ch.isalpha()),
}
for pn,pv in para_variants.items():
    for src_name,src in (("gs",stream_long),("a2",stream_a2)):
        for mode in ('add','direct'):
            S=digit_index_paragraph(src,pv,TOKEN,52,mode=mode)
            nm="A3:%s:%s:%s"%(pn,src_name,mode)
            if len(S)>=10:
                log[nm]={"len":len(S),"preview":S[:40]}
                readings(S,nm)
        for k in (1,2,3):
            S=digit_index_paragraph(src,pv,TOKEN,52,mode='mul',k=k)
            readings(S,"A3mul:%s:%s:k%d"%(pn,src_name,k))
    # index into ORDER
    S=digit_index_paragraph(stream_long,pv,TOKEN,52,into='order')
    readings(S,"A3order:%s"%pn)

print("stats",json.dumps(stats))
print("Algo1 A1 len",len(variants1["A1"]),"preview",variants1["A1"][:52])
print("Algo2 A2_h len",len(variants2["A2_h"]))
print("Algo3 sample para preview:", digit_index_paragraph(stream_long,paragraph,TOKEN,52)[:52])
print("HITS",HITS); print("CSVALID",CS[:8])
json.dump({"paragraph_used":paragraph,"algos":log,"stats":stats,
           "csvalid":[c for c in CS[:50]],"hits":[h[2] for h in HITS]},
          open('clues/pass_grok_constructive.json','w'),indent=2)
