import sys,json; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from api import *
S='/tmp/claude-0/s/012384828940/scratchpad/acc/'
e=json.load(open(S+'episodes.json'))
for c in ['The Falcon and The Winter Soldier Episodes','The Falcon and the Winter Soldier (TV series) Episodes','WHIH Newsfront (web series) Episodes','WHIH Newsfront (series) Episodes','The Daily Bugle Episodes','Slingshot Episodes','Team Thor Episodes']:
    L=[t for n,t in cat(c) if n==0 and '/Season' not in t]; print(c,len(L))
    if L and 'Falcon' in c: e['The Falcon and the Winter Soldier']=pages(L)
json.dump(e,open(S+'episodes.json','w'))
for q in ['Marvel One-Shot','WHIH Newsfront','Daily Bugle web series',"To-Do List",'Team Thor']: print(q,[x['title'] for x in api({'action':'query','list':'search','srsearch':q,'srlimit':8})['query']['search']])
x=json.load(open(S+'extra.json')); print({k:len(v) for k,v in x.items()})
