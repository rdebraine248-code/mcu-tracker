import sys,json,re; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from ppl import *; from api import *
T={'Blade II':['Blade II'],'X-Men (2000)':['X-Men (film)','X-Men'],'Spider-Man (2002)':['Spider-Man (film)','Spider-Man (2002 film)'],'Daredevil (2003)':['Daredevil (film)','Daredevil'],'X2':['X2: X-Men United','X2'],'The Punisher (2004)':['The Punisher (2004 film)','The Punisher (2004)'],'Spider-Man 2':['Spider-Man 2'],'Blade: Trinity':['Blade: Trinity'],'Elektra':['Elektra (film)','Elektra'],'Fantastic Four (2005)':['Fantastic Four (film)','Fantastic Four (2005 film)'],'X-Men: The Last Stand':['X-Men: The Last Stand'],'Blade: The Series':['Blade: The Series'],'Fantastic Four: Rise of the Silver Surfer':['Fantastic Four: Rise of the Silver Surfer'],'X-Men Origins: Wolverine':['X-Men Origins: Wolverine'],'X-Men: First Class':['X-Men: First Class'],'The Amazing Spider-Man':['The Amazing Spider-Man (film)','The Amazing Spider-Man'],'The Wolverine':['The Wolverine'],'The Amazing Spider-Man 2':['The Amazing Spider-Man 2'],'X-Men: Days of Future Past':['X-Men: Days of Future Past'],'Deadpool':['Deadpool (film)'],'X-Men: Apocalypse':['X-Men: Apocalypse'],'Logan':['Logan (film)','Logan'],'Deadpool 2':['Deadpool 2'],'Venom':['Venom (film)','Venom (2018 film)'],'Spider-Man: Into the Spider-Verse':['Spider-Man: Into the Spider-Verse'],'Dark Phoenix':['Dark Phoenix (film)','X-Men: Dark Phoenix','Dark Phoenix'],'The New Mutants':['The New Mutants','New Mutants (film)'],'Venom: Let There Be Carnage':['Venom: Let There Be Carnage'],'Morbius':['Morbius (film)','Morbius'],'Spider-Man: Across the Spider-Verse':['Spider-Man: Across the Spider-Verse'],'Madame Web':['Madame Web (film)','Madame Web'],'Venom: The Last Dance':['Venom: The Last Dance'],'Kraven the Hunter':['Kraven the Hunter (film)','Kraven the Hunter'],'Spider-Noir':['Spider-Noir','Spider-Noir (TV series)']}
out={}
for site in ['marvel-movies']:
    P=pages(sorted({x for v in T.values() for x in v}),site)
    for t,v in T.items():
        best=max((P.get(x,'') for x in v),key=len); m=re.search(r'\n==+\s*(?:Main )?Cast[^=]*==+(.*?)(\n==[^=]|\Z)',best,re.S)
        L=[]
        for l in (m[1].split('\n') if m else []):
            if not l.strip().startswith(('*','|')): continue
            l=re.sub(r'<ref.*?(</ref>|/>)','',l); a=re.split(r'\bas\b|\s[-–]\s',l,maxsplit=1)
            q=a[1] if len(a)>1 else ''
            nm=re.findall(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]',q); 
            if nm: L.append(nm[0][1] or nm[0][0])
            elif q.strip(): L.append(re.sub(r"\[|\]|'{2,}|<.*?>|\{\{.*?\}\}",'',q).strip()[:40])
        ti=[s for s in {x[0] for f in F for x in f['steps']} if s==t]
        miss=[x for x in L if not known(x,x)]; out[t]=(len(best),len(L),miss); print(f'{t} [{len(best)}] cast {len(L)}, not in: '+'; '.join(miss)[:600])
json.dump(out,open(S+'sony.json','w'))
