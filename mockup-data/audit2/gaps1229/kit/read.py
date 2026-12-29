# reads a batch out loud: python3 read.py FILE
import json,sys
d=json.load(open(sys.argv[1])); print({k:len(v) for k,v in d.items() if hasattr(v,'__len__')})
for x in d.get('files',[])+d.get('items',[]):
    a=x['add']; print('*',x.get('tg','C'),a['id'],'|',a['n'],'|',a['k'],'|',a.get('tm') or a.get('c'),'|',a.get('cl') or '',a.get('op') or '','| ep',list((x.get('ep') or {}).values()))
    for s in a['st']: print('   ',' | '.join(map(str,s)))
for s in d.get('steps',[]): print('+',s['tg'],s['id'],s['add'],'after',(s.get('after') or ['-'])[0][:50],s.get('ep'))
for s in d.get('fixes',[]): print('!',json.dumps(s,ensure_ascii=False)[:500])
for s in d.get('dropped',[]): print('-',s['page'],':',s['why'][:int(sys.argv[2]) if len(sys.argv)>2 else 120])
