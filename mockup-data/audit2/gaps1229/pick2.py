# the November entries that name a place on the map, read one by one (29 December 2026): numbers left out are matches that don't happen there
# (someone watching it on TV, a place only mentioned). Adds to tags.json, after pick.py. Input: placelink.py's list, kept as placelink.json
import json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; L = json.load(open(H + 'placelink.json')); T = json.load(open(H + 'tags.json'))
NO = {1, 11, 16, 17, 22, 23, 28, 34, 35, 36, 65, 73, 76, 82, 98, 113, 116, 119, 126, 148, 149, 152, 154, 157, 172, 190, 196, 201, 202, 205, 203, 208, 209, 210, 213, 214, 215, 216, 217, 220, 221, 224, 225, 226,
      228, 229, 230, 231, 232, 233, 234, 236, 237, 238, 239, 244, 248, 252, 291, 298, 299, 300, 301, 302}
n = 0
# a city has its own map: the spot on it (as the older entries have it)
SPOT = {**{i: ['Harlem|city|ny'] for i in (211, 212, 218, 219, 223, 235, 242, 243)}, 204: ['Queens|city|ny'], 206: ['Queens|city|ny'], 207: ['Flushing Meadows, Queens|city|ny'], 222: ['Midland Circle|city|ny'],
        227: ['Rockefeller Center|city|ny'], 246: ['Rockefeller Center|city|ny'], 240: ["Hell's Kitchen|city|ny"], 241: ['Staten Island Ferry|city|ny'], 245: ["Happy's condo|city|ny", 'Statue of Liberty|city|ny'],
        175: ['Tower Bridge|city|london'], 176: ['Tower Bridge|city|london'], 177: ['Central London|city|london'], 178: ['Museum of Great Britain|city|london'],
        179: ['Borough Market|city|london'], 180: ['Borough Market|city|london'], 181: ['London|city|london'], 182: ['London|city|london']}
for i, (key, pl, text, name, title, ep, hit, eps, new) in enumerate(L):
    if i in NO: continue
    assert i in SPOT or pl not in ('ny|earth|', 'london|earth|', 'london|uni|ff', 'la|earth|'), (i, pl)
    v = T.setdefault(key.rsplit(':', 1)[0] + '|' + text, {}).setdefault('at', [])
    for q in SPOT.get(i, [pl]):
        if q not in v: v.append(q); n += 1
json.dump(T, open(H + 'tags.json', 'w', encoding='utf8'), indent=0, ensure_ascii=False); print(n, 'links added,', len(T), 'entries')
