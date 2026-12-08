import sys, json, hashlib
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid(); ORDER=meta["letter_order"]; N=C.N_ORDER
G=[[rows[r][2*c+1] for c in range(25)] for r in range(21)]  # digit grid 21x25
def letter(r,c):
    L=ORDER[(c-r)%26]; return '0' if L=='O' else L
R,Cc=21,25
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
def b58map(ch,low=True):
    if ch=='0':return 'o'
    if ch=='I':return 'i'
    if ch.isdigit():return ch
    if not ch.isalpha():return None
    lc=ch.lower() if low else ch
    return 'L' if lc=='l' else lc

def test_digit_seq(S, tag):
    # S: string of digits
    if not S: return
    # 1. decimal -> int -> 32 bytes (hex first/last 64, mod n)
    v=int(S)
    hx=format(v,'x')
    for name,hh in (("hexfirst",hx[:64]),("hexlast",hx[-64:])):
        if len(hh)==64:
            try: ecp(bytes.fromhex(hh.rjust(64,'0')),tag+":"+name)
            except: pass
    ecp((v%N).to_bytes(32,'big') if v%N else b'',tag+":modn") if (v%N) else None
    # decimal windows 76-78
    if len(S)>=76:
        for wl in (76,77,78):
            for st in range(0,len(S)-wl+1):
                vv=int(S[st:st+wl])
                if 0<vv<N: ecp(vv.to_bytes(32,'big'),tag+":decw%d.%d"%(wl,st))
    # nibble pairs: 64 consecutive digits as nibbles -> 32 bytes
    if len(S)>=64:
        for st in range(0,len(S)-64+1):
            nib=S[st:st+64]
            b=bytes(int(nib[i:i+2],16) if all(ch in '0123456789' for ch in nib[i:i+2]) else 0 for i in range(0,64,2)) if False else None
            # each digit is a nibble 0-9
            b=bytes(((int(nib[i])<<4)|int(nib[i+1])) for i in range(0,64,2))
            ecp(b,tag+":nib%d"%st)
    # 5. brainwallet
    ecp(hashlib.sha256(S.encode()).digest(),tag+":brain")
    ecp(C.dsha(S.encode()),tag+":brain_d")

def test_b58_stream(s, tag):
    for n in (1,2,3,5):
        sub=s[::n] if n>1 else s
        for st in range(0,len(sub)-51):
            chk_wif(sub[st:st+52],tag); chk_wif(sub[st:st+51],tag)

# ---- Algo A ----
def select_shift_matches(G, shifts=[(1,3),(1,4)], first_hit=True):
    out=[]
    for r in range(R):
        for c in range(Cc):
            for dr,dc in shifts:
                rr,cc=r+dr,c+dc
                if 0<=rr<R and 0<=cc<Cc and G[r][c]==G[rr][cc]:
                    out.append(G[r][c])
                    if first_hit: break
    return out
# ---- Algo B ----
def select_diag_plus1(G):
    out=[]
    for k in range(26):
        seq=[]
        for r in range(R):
            c=(r+k)%26
            if c<Cc: seq.append((r,c,G[r][c]))
        for i in range(len(seq)-1):
            if (int(seq[i+1][2])-int(seq[i][2]))%10==1: out.append(seq[i][2])
    return out
# ---- Algo C ----
def select_bingo_marks(G):
    marks=set()
    for r in range(R-1):
        for c in range(Cc):
            if c+3<Cc and G[r][c]==G[r+1][c+3]: marks.add((r,c))
            if c+4<Cc and G[r][c]==G[r+1][c+4]: marks.add((r,c))
    coords=sorted(marks)
    return [G[r][c] for r,c in coords], coords

A_first="".join(select_shift_matches(G,first_hit=True))
A_all="".join(select_shift_matches(G,first_hit=False))
B="".join(select_diag_plus1(G))
C_digits_list, C_coords = select_bingo_marks(G)
C_digits="".join(C_digits_list)
C_letters="".join(b58map(letter(r,c)) or '' for r,c in C_coords)
C_letters_up="".join((letter(r,c) if letter(r,c)!='0' else 'o') for r,c in C_coords)

for name,S in (("A_first",A_first),("A_all",A_all),("B",B),("C_digits",C_digits)):
    log[name]={"len":len(S),"preview":S[:40]}
    test_digit_seq(S,name)
    test_digit_seq(S[::-1],name+"_rev")
    # base58 from digits (map 0->o) + letters? pure digits: also try as base58 windows directly
    ms="".join(b58map(ch) for ch in S)
    if len(ms)>=51: test_b58_stream(ms,name+"_b58")

# Algo C letters at marks -> base58/WIF + brainwallet
log["C_letters"]={"len":len(C_letters),"preview":C_letters[:60],"n_coords":len(C_coords)}
for nm,s in (("C_letters",C_letters),("C_lettersUP",C_letters_up),("C_lettersUP_rev",C_letters_up[::-1]),("C_letters_rev",C_letters[::-1])):
    if len(s)>=51: test_b58_stream(s,nm)
    ecp(hashlib.sha256(s.encode()).digest(),nm+":brain")
    ecp(C.dsha(s.encode()),nm+":brain_d")
# interleave C letters+digits
inter="".join(x for pair in zip(C_letters_up, C_digits) for x in pair)
if len(inter)>=51: test_b58_stream(inter,"C_interleave")
# brainwallet of coord string
coordstr=",".join("%d-%d"%(r,c) for r,c in C_coords)
ecp(hashlib.sha256(coordstr.encode()).digest(),"C_coords:brain")

log["C_coords_count"]=len(C_coords)
log["C_coords_sample"]=C_coords[:20]
print("A_first len",len(A_first),"| A_all len",len(A_all),"| B len",len(B),"| C_digits len",len(C_digits),"| C_coords",len(C_coords))
print("C_letters preview:",C_letters_up[:80])
print("stats",json.dumps(stats))
print("HITS",HITS); print("CSVALID",CS[:8])
json.dump({"algos":log,"stats":stats,"csvalid":[c for c in CS[:50]],"hits":[h[2] for h in HITS]},
          open('clues/pass_grok_algos.json','w'),indent=2)
