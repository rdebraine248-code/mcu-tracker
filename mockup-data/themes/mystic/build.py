# the draft as a page of its own, to hold in the hand: python3 -I build.py BASE(out/datapad-test.html) OUT
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); r=lambda f: open(os.path.join(H,f),encoding='utf-8').read(); s=open(sys.argv[1],encoding='utf-8').read(); T='<title>Datapad Test Build</title>'; assert s.count(T)==1
s=s.replace(T,'<title>Mystic Draft</title>',1)
s=s.replace('<title>Mystic Draft</title>','<title>Mystic Draft</title><meta name="claude:search" content="A working draft of a spell book: a watch tracker turned into an old leather-bound tome. The cover opens, pages curl and turn, each chapter is a glowing spell circle that lights a stroke per title, and there is a hand-drawn world map, a star chart, sealed letters and a palm reading."><style>html{background:#070504!important}body{visibility:hidden}#myst{visibility:visible}</style>',1)   # the app runs underneath, out of sight
add='<style>'+r('fonts.css')+'</style>\n'+''.join('<script>'+r(f)+'</script>\n' for f in ('book.js','seal.js','sample.js','more.js','stage.js'))+'''<script>
// nothing here is kept: the first six chapters are filled in for the draft, and it starts over each time
persist = () => {}; state.checks = {}; state.unlocked = {}; delete state.codename; delete state.avatar; state.eggs = {}; DATA.chapters.slice(0, 5).forEach(c => c.items.forEach(i => { state.checks[ck(c, i.t)] = true; })); DATA.chapters.slice(0, 6).forEach(c => { state.unlocked[c.id] = true; }); DATA.chapters[5].items.slice(0, 5).forEach(i => { state.checks[ck(DATA.chapters[5], i.t)] = true; });
MY.start();
</script>
'''
k=s.rindex('</body>') if '</body>' in s else len(s); s=s[:k]+add+s[k:]
if not s.lstrip().lower().startswith('<!doctype'): s='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+s+('' if s.rstrip().endswith('</html>') else '</html>')
open(sys.argv[2],'w',encoding='utf-8').write(s); print(len(s.encode()))
