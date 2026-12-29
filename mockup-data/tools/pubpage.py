# The test page for the owner's private artifact: out/datapad-test.html behind the opening of the page sent last time. python3 pubpage.py PAGE (rewritten in place)
import re, sys
P = sys.argv[1]; o = open(P, encoding='utf8').read(); n = open('/home/user/mcu-tracker/mockup-data/out/datapad-test.html', encoding='utf8').read(); M = '<meta name="color-scheme" content="dark">'; T = '<title>Datapad Test Build</title>'
meta = re.search(re.escape(T) + r'(<meta name="claude:search"[^>]*>)', o).group(1); assert n.startswith(M) and n.count(T) == 1
s = o[:o.index(M)] + n.replace(T, T + meta, 1); s = s if s.rstrip().endswith('</html>') else s + '\n</body></html>'; open(P, 'w', encoding='utf8').write(s); print(len(s.encode()), 'bytes')
