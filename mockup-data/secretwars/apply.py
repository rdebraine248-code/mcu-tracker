# The Secret Wars and Battleworld draft (owner, 29 December 2026: "lookup references and draft both"). It never touches index.html: it puts the draft on top of a finished build.
#   python3 apply.py ../out/mainroot ../out/draftroot      the split build, for clips and tests
#   python3 apply.py ../out/datapad-test.html ../out/datapad-draft.html      the one-file build, for the owner's private test page
import os, re, shutil, sys
A, B = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)) + '/'
if os.path.isdir(A):
    shutil.rmtree(B, ignore_errors=True); shutil.copytree(A, B); src = A + '/index.html'; dst = B + '/index.html'
else: src, dst = A, B
s = open(src, encoding='utf8').read()
def sub(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n)
# the few things of the app's own that the draft has to be able to change
sub('const branched = () =>', 'let branched = () =>')
sub('const ck = (e, t) => e.id + "::" + t;', 'let ck = (e, t) => (e.src && e.src[t] || e.id) + "::" + t;   // a region, or the one box, ticks the box a title came from')
# the test page starts with everything watched; the draft needs Secret Wars still to come, and only the first time it's opened
if 'localStorage.setItem("tb-note", "1"); }' in s:
    s = s.replace('Earth-1438 reworded', 'Battleworld, second draft')
    sub('localStorage.setItem("tb-note", "1"); }', 'localStorage.setItem("tb-note", "1"); } if (localStorage.getItem("tb-sw") !== "1") { const o = JSON.parse(localStorage.getItem("mcu-watch-tracker-v1")); Object.keys(o.checks).forEach(k => { if (k.endsWith("::Avengers: Secret Wars")) delete o.checks[k]; }); localStorage.setItem("mcu-watch-tracker-v1", JSON.stringify(o)); localStorage.setItem("tb-sw", "1"); }')
rd = lambda f: open(H + f, encoding='utf8').read() if os.path.exists(H + f) else ''
block = '\n<style>\n' + rd('one.css') + rd('reign.css') + ('body.reign #tbProgBtn, body.reign #tbProg{ display:none !important; }\n' if 'tbProgBtn' in s else '') + '\n</style>\n<script>\n' + rd('one.js') + '\n</script>\n<script>\n' + rd('planet.js') + rd('chunks.js') + '\n</script>\n<script>\n' + rd('titles.js') + rd('regions.js') + rd('globe.js') + rd('reign.js') + '\n</script>\n'
i = s.rfind('</body>'); s = s[:i] + block + s[i:] if i > 0 else s.rstrip() + block
open(dst, 'w', encoding='utf8').write(s); print(dst, len(s.encode()))
