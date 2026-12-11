import json,sys,re,glob,os
def load(fn):
    s=open(fn).read()
    i=s.find('{"data"')
    if i<0: i=s.find('{')
    # find matching end: last } before footer lines. Just take from i to last }
    j=s.rfind('}')
    obj=s[i:j+1]
    return json.loads(obj)
def dump(fn):
    d=load(fn)
    users={u['id']:u['username'] for u in d.get('includes',{}).get('users',[])}
    if not users:
        users={u['id']:u['username'] for u in d.get('data') and d.get('includes',{}).get('users',[]) or []}
    # fallback: users may be top-level 'users'
    for u in d.get('users',[]): users[u['id']]=u['username']
    m=d.get('meta',{})
    print('== %s count=%s next=%s'%(os.path.basename(fn),m.get('result_count'),m.get('next_token')))
    for p in d.get('data',[]):
        ref=''
        for r in p.get('referenced_tweets',[]) or p.get('referenced_posts',[]):
            ref+=' %s:%s'%(r['type'],r['id'])
        print('[%s] @%s %s rc=%s%s'%(p['id'],users.get(p.get('author_id'),'?'),p.get('created_at','')[:16],p.get('public_metrics',{}).get('reply_count'),ref))
        print('   '+p['text'].replace('\n',' '))
if __name__=='__main__':
    for fn in sys.argv[1:]:
        dump(fn)
