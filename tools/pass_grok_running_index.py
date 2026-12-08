import sys, json, hashlib
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows,cols,meta=C.load_grid(); N=C.N_ORDER
G=[[int(rows[r][2*c+1]) for c in range(25)] for r in range(21)]
post=open('clues/post_2024-12-21.txt').read()
Praw=post.split('\n\n')[0].strip()
HITS=[]; stats={"ec":0,"wifwin":0,"cksum":0,"csvalid":0}; CS=[]; log={}
def next_idx(G,P,token="9vw04",target=52,prefer=(3,4),mode='letters'):
    if mode=='letters': P=[c for c in P if c.isalpha()]
    elif mode=='alnum': P=[c for c in P if c.isalnum()]
    else: P=list(P)
    L=len(P)
    idx=(int(token[0])*ord(token[1])+ord(token[2])*ord(token[3])+int(token[4]))%L
    R,Cc=len(G),len(G[0])
    r,c=int(token[0])%R,(ord(token[1])+int(token[4]))%Cc
    out=[]
    for _ in range(target):
        for dc in prefer:
            rr,cc=(r+1)%R,(c+dc)%Cc
            if G[r][c]!=G[rr][cc]:
                r,c=rr,cc; d=G[r][c]; break
        else:
            c=(c+3)%Cc; d=G[r][c]
        idx=(idx
