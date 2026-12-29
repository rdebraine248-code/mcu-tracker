# evt.py "TITLE regex" "text regex" : the app's record entries of a title that mention something, with episode numbers
import json,re,sys
D=json.load(open('/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json')); ET=json.load(open('/home/user/mcu-tracker/mockup-data/ep_tags.json'))['st']
import collections
tr,xr=sys.argv[1:3]; mx=int(sys.argv[3]) if len(sys.argv)>3 else 200
out=[]
for f in D['files']:
    n=collections.Counter(); E=ET.get(f['k']+':'+f['id'],{})
    for s in f['steps']:
        t=s[4] or ''; i=n[t]; n[t]+=1
        if re.search(tr,t) and re.search(xr,s[1]): out.append((t,E.get(f'{t}|{i}',0) or 0,f['id'],s[1]))
for t,e,i,x in sorted(out,key=lambda r:(r[0],r[1]))[:mx]: print(f'{t[:26]}#{e} {i}: {x}')
