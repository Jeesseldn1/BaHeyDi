import json, numpy as np
from PIL import Image
from collections import Counter
ORDER="TUVWYZROBMJKHLXQNPACDEFGIS"
gc=open('clues/grid_chars.txt').read().split('\n')
gc=[r for r in gc if r]
meta=json.load(open('clues/grid_meta.json'))
colj=json.load(open('clues/grid_colours.json'))
M=meta['colours']; G=colj['rows']
arr=np.array(Image.open('clues/puzzle.jpg').convert('RGB')).astype(int)
rows=[(24, 54), (82, 112), (140, 170), (198, 228), (256, 286), (314, 344), (372, 402), (431, 460), (488, 518), (546, 576), (604, 632), (662, 692), (720, 750), (778, 808), (836, 866), (895, 924), (952, 982), (1009, 1039), (1067, 1097), (1125, 1155), (1184, 1212)]
mask=arr.max(axis=2)>40
gaps=[i for i in range(arr.shape[1]) if mask[rows[19][0]:rows[19][1],i].sum()==0]
segs=[];s=None
for g in gaps:
    if s is None: s=p=g
    elif g==p+1: p=g
    else: segs.append((s,p)); s=p=g
segs.append((s,p))
# glyph spans between gaps
glyphs=[]
for i in range(len(segs)-1):
    glyphs.append((segs[i][1]+1, segs[i+1][0]))
print('glyph spans row19:',len(glyphs))
# fit linear pitch to glyph centers
cx=np.array([(a+b)/2 for a,b in glyphs])
idx=np.arange(len(cx))
A=np.vstack([idx,np.ones_like(idx)]).T
pitch,x0=np.linalg.lstsq(A,cx,rcond=None)[0]
print('pitch',pitch,'x0',x0)
# row pitch from rows
ry=np.array([(a+b)/2 for a,b in rows]); 
rp,ry0=np.linalg.lstsq(np.vstack([np.arange(21),np.ones(21)]).T,ry,rcond=None)[0]
print('rowpitch',rp,'ry0',ry0)

def classify(rgb):
    r,g,b=rgb
    v=max(rgb); mn=min(rgb)
    sat=v-mn
    if v>150: return 'white'
    if v<55: return 'grey'
    # hue
    if sat<12: return 'grey'
    # pink vs purple vs blue
    if r>b and r>g and b>g: return 'pink'
    if b>r and b>g:
        if r>g+5: return 'purple'  # bluish-lavender
        return 'blue'
    return 'other'

# per cell: median colour of ink pixels (top 40% brightest)
cells=[]
for r,(ya,yb) in enumerate(rows):
    for j in range(50):
        c=x0+pitch*j
        xa=int(round(c-pitch/2)); xb=int(round(c+pitch/2))
        sub=arr[ya:yb, max(0,xa):min(arr.shape[1],xb)]
        lum=sub.max(axis=2)
        ink=lum>40
        px=sub[ink]
        if len(px)==0:
            col=[0,0,0]
        else:
            l=px.max(axis=1)
            thr=np.percentile(l,60)
            col=np.median(px[l>=thr],axis=0).tolist()
        cells.append((r,j,[round(float(x)) for x in col],classify(col), int(ink.sum())))
obs=[[None]*50 for _ in range(21)]
for r,j,col,cl,n in cells: obs[r][j]=cl
print(Counter(cl for *_,cl,_n in cells))
# compare with meta and grid_colours
def norm_alias(x): return {'purple':'pink'}.get(x,x)  # grid_colours purple(digit) == meta pink
mm_meta=[];mm_gc=[]
for r in range(21):
    for j in range(50):
        if obs[r][j]!=M[r][j]: mm_meta.append((r,j,M[r][j],obs[r][j]))
        gj=G[r][j]
        if gj=='purple' and j%2==1 and M[r][j]=='pink': gj='pink'
        if obs[r][j]!=gj: mm_gc.append((r,j,G[r][j],obs[r][j]))
print('obs vs meta colour mismatches',len(mm_meta)); 
for x in mm_meta: print('  ',x, [c for rr,jj,c,cl,n in cells if rr==x[0] and jj==x[1]])
print('obs vs grid_colours (alias-normalised) mismatches',len(mm_gc))
for x in mm_gc: print('  ',x)
# label alias check between M and G
alias=Counter()
for r in range(21):
    for j in range(50): alias[(M[r][j],G[r][j])]+=1
print('meta vs grid_colours label pairs',dict(alias))
json.dump({'cells':cells,'obs':obs,'mm_meta':mm_meta,'mm_gc':mm_gc,'pitch':pitch,'x0':x0,'rp':rp,'ry0':ry0,'rows':rows},open('/tmp/col_obs.json','w'))
