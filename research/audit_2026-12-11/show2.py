import sys,json,shutil
from load import load
src,out=sys.argv[1],sys.argv[2]
shutil.copy(src,out+'.raw'); d=load(out+'.raw'); json.dump(d,open(out+'.json','w'),indent=1)
users={u['id']:u['username'] for u in d.get('includes',{}).get('users',[])}
print(d.get('meta'))
for p in sorted(d.get('data',[]),key=lambda p:p['created_at']):
    t=(p.get('note_tweet') or {}).get('text') or p['text']
    print(p['id'],p['created_at'][:16],'@'+users.get(p.get('author_id'),'?'),'M' if p.get('attachments') else ' ',repr(t)[:230])
