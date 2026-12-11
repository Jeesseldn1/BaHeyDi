import json,sys
def load(path):
    s=open(path).read(); return json.loads(s[s.index('{'):s.rindex('}')+1])
