# Two built Networks compared, tie by tie: python3 tiediff.py OLD/network.html NEW/network.html. A tie lost or changed that nobody meant to change is a bug.
import json, sys
def load(p):
    s = open(p, encoding='utf8').read(); d = json.JSONDecoder(); i = s.find('"kinds":["family"'); r = d.raw_decode(s[s.rfind('{', 0, i):])[0]; n = d.raw_decode(s[s.find('"nodes":[[') + 8:])[0]
    N = [x[11] for x in n]; T = r['titles']; o = {}
    for a, b, st in r['ties']:
        k = (N[a], N[b]); sw = k[0] > k[1]; o[tuple(sorted(k))] = [(r['kinds'][x[0]], T[x[1]], x[2], *((x[4], x[3]) if sw else (x[3], x[4]))) for x in st]
    return o, set(N), {x[11]: (x[0], x[1], x[2]) for x in n}
a, NA, IA = load(sys.argv[1]); b, NB, IB = load(sys.argv[2])
print(len(a), '->', len(b), 'ties |', len(NA), '->', len(NB), 'bubbles | bubbles gone', sorted(NA - NB)); print('ties lost', [k for k in a if k not in b][:20])
print('new ties between two bubbles that were there', [k for k in b if k not in a and k[0] in NA and k[1] in NA][:30]); print('bubbles reworded', [(k, IA[k], IB[k]) for k in NA & NB if IA[k] != IB[k]][:20])
ch = [k for k in a if k in b and a[k] != b[k]]; print('changed', len(ch))
for k in ch[:30]: print(' ', k, [x for x in a[k] if x not in b[k]], '=>', [x for x in b[k] if x not in a[k]])
