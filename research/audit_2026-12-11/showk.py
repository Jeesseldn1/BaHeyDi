import json,sys
from load import load
d=load(sys.argv[1]); json.dump(d,open(sys.argv[1].replace('.raw','.json'),'w'),indent=1)
users={u['id']:u.get('username') or u['id'] for u in d.get('includes',{}).get('users',[])}
media={m['media_key']:m for m in d.get('includes',{}).get('media',[])}
def show(p,tag=''):
    t=(p.get('note_tweet') or {}).get('text') or p['text']
    print(tag,p['id'],p['created_at'],'@'+str(users.get(p.get('author_id'),p.get('author_id'))),'conv',p.get('conversation_id'))
    print('   ',repr(t))
    for mk in (p.get('attachments') or {}).get('media_keys',[]):
        m=media.get(mk,{}); print('    MEDIA',mk,m.get('type'),m.get('url') or m.get('preview_image_url'))
    for r in p.get('referenced_tweets',[]): print('    ref',r)
for p in d.get('data',[]): show(p)
print('--- includes tweets')
for p in d.get('includes',{}).get('tweets',[]): show(p,'REF')
for e in d.get('errors',[]): print('ERR',e.get('detail'))
