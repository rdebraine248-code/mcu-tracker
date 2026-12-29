import sys,json,re; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from api import *
S='/tmp/claude-0/s/012384828940/scratchpad/acc/'
SH=['Agents of S.H.I.E.L.D.','Agents of S.H.I.E.L.D.: Slingshot','Agent Carter','Daredevil','Jessica Jones','Luke Cage','Iron Fist','The Defenders','The Punisher','Inhumans','Runaways','Cloak & Dagger','WandaVision','The Falcon and the Winter Soldier','Loki','What If...?','Hawkeye','Moon Knight','Ms. Marvel','She-Hulk: Attorney at Law','Secret Invasion','Echo','Agatha All Along','Daredevil: Born Again','Ironheart','Eyes of Wakanda','Marvel Zombies','Wonder Man','VisionQuest','I Am Groot','Your Friendly Neighborhood Spider-Man','WHIH Newsfront','Helstrom']
out={}
for s in SH:
    L=[]
    for v in [s+' Episodes',s+' (TV series) Episodes',s+' (series) Episodes',s+' (TV Series) Episodes',s+' (web series) Episodes']:
        L=[t for ns,t in cat(v) if ns==0 and '/Season' not in t]
        if L: break
    P=pages(L); out[s]=P; print(s,len(L),len(P),sum('==Appearances' in x or '== Appearances' in x for x in P.values()),flush=True); json.dump(out,open(S+'episodes.json','w'))
F=['The Falcon and the Winter Soldier (TV series)','Marvel One-Shot: Agent Carter','Agent Carter (One-Shot)','WHIH Newsfront',"Peter's To-Do List",'The Daily Bugle','Team Thor','Team Thor: Part 2','Team Darryl','Werewolf by Night (TV special)','Werewolf by Night (special)','The Punisher: One Last Kill','The Guardians of the Galaxy Holiday Special','Avengers: Doomsday','Spider-Man: Brand New Day','X2','Fantastic Four: Rise of the Silver Surfer','Deadpool (film)','Logan (film)','X-Men (film)','Spider-Man (film)','Daredevil (film)']
json.dump(pages(F),open(S+'extra.json','w'))
