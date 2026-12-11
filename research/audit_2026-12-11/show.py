import sys,json
from load import load
src,out=sys.argv[1],sys.argv[2]
import shutil
shutil.copy(src,out+'.raw')
d=load(out+'.raw'); json.dump(d,open(out+'.json','w'),indent=1)
print(d.get('meta'))
for p in d.get('data',[]):
    t=(p.get('note_tweet') or {}).get('text') or p['text']
    print(p['id'],p['created_at'][:16],'R' if p.get('referenced_tweets') else '-','C' if p.get('conversation_id')!=p['id'] else ' ',repr(t)[:170], 'M' if p.get('attachments') else '')
