# which entries that were already in the app happen at the pins added on 29 December 2026 (picked by hand from what each entry says).
# Writes tags.json (keyed by the entry's text) for merge.py. Entries: "A|T:file id:step number in the app at 33c1f7b"
import json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
D = json.load(open(os.environ.get('DUMP', '/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json'))); F = {f['k'] + ':' + f['id']: f for f in D['files']}
P = {
 'ax-paris|uni|animx': 'A:fox-anim-captain-sawyer:0 A:sv-captain-america-1994:1',
 'ax-arctic|uni|animx': 'A:fox-anim-kiyoek:0 T:fox-anim-sabretooth:1',
 'ax-africa|uni|animx': 'A:fox-anim-mjnari:0 A:fox-anim-shani:0 T:fox-anim-shadow-king:0',
 'ax-alberta|uni|animx': 'A:fox-anim-alpha-flight:0 A:fox-anim-puck:0 A:fox-anim-heather:0 A:fox-anim-northstar:1 A:fox-anim-shaman:0 T:fox-anim-general-chasen:0 T:fox-anim-vindicator:0 '
   'A:fox-anim-wolverine:4 A:fox-anim-maverick:0 A:fox-anim-silver-fox:0 T:fox-anim-talos:0 T:fox-anim-the-professor:1 A:fox-anim-wolverine:8 A:fox-anim-morph:6 A:fox-anim-maverick:1 '
   'T:fox-anim-sabretooth:3 T:fox-anim-omega-red:3 T:fox-anim-brood:0 T:fox-anim-lady-deathstrike:1 T:fox-anim-cornelius:1',
 'ax-hawaii|uni|animx': 'T:fox-anim-omega-red:1 A:fox-anim-storm:3',
 'ax-texas|uni|animx': 'A:fox-anim-storm:8 A:fox-anim-forge:4 T:fox-anim-adversary:0',
 'ax-rio|uni|animx': 'T:fox-anim-war:1 A:fox-anim-archangel:4',
 'ax-madripoor|uni|animx': 'T:fox-anim-bolivar-trask:3',
 'ax-sahara|uni|animx': 'T:fox-anim-bolivar-trask:2',
 'ax-moon|uni|animx-o': 'A:fox-anim-jean-grey:2 A:fox-anim-beast:3 A:fox-anim-araki:0 T:fox-anim-phoenix:2 T:fox-anim-imperial-guard:0 T:fox-anim-warstar:0 T:fox-anim-hussar:0 T:fox-anim-gladiator:0 '
   'T:fox-anim-starbolt:0 T:fox-anim-oracle:0 A:fox-anim-x-men:2',
 'ax-mojoworld|uni|animx-o': 'A:fox-anim-longshot:0 A:fox-anim-dazzler:0 T:fox-anim-mojo:0 T:fox-anim-domo:0 T:fox-anim-spiral:0',
 'ax-chandilar|uni|animx-o': 'A:fox-anim-shiar-empire:3 A:fox-anim-araki:2 T:fox-anim-imperial-guard:2 T:fox-anim-deathbird:1 T:fox-anim-gladiator:2',
 'springfield|uni|fox': 'A:fox-bolt:0',
 'ax-ny|uni|animx': 'A:fox-anim-annalee:0 A:fox-anim-leech:0 T:fox-anim-callisto:0 T:fox-anim-morlocks:0 T:fox-anim-sunder:0 A:fox-anim-annalee:1 A:fox-anim-ape:2 A:fox-anim-leech:2 A:fox-anim-marianna:0 '
   'T:fox-anim-callisto:2 T:fox-anim-morlocks:2 T:fox-anim-pestilence:1 A:fox-anim-magneto:4 T:fox-anim-friends-of-humanity:2 T:fox-anim-x-cutioner:0 T:sv-venom-1994:0 T:sv-venom-1994:3 T:sv-green-goblin-1994:4',
 'ax-school|uni|animx': 'A:fox-anim-gambit:5 A:fox-anim-lilandra:2',
 'oscorp|uni|raimi': 'A:sv-mendel-stromm-raimi:0',
 'yucca|earth|': 'A:simon-williams:1 T:trevor-slattery:5 T:heyerdahl:0 T:emil-blonsky:5',
 'pasadena|earth|': 'T:st-frederick:0',
 'albany|earth|': '',
 'brooklyn|uni|miles': 'T:sv-prowler-itsv:2',
 'collider|uni|miles': 'A:sv-vanessa-fisk-itsv:0 A:sv-vanessa-fisk-itsv:1',
 'u-e65|multi|': 'A:sv-miguel-ohara:1 A:sv-jessica-drew:0 T:sv-vulture-atsv:0 T:sv-vulture-atsv:1',
 'e828|multi|': 'T:silver-surfer:2 T:mole-man:2',
 'ny|uni|ff': 'T:pr-leonard:0',
 'neworleans|uni|pruned': 'A:pr-st-duane:0 A:pr-st-nathan-bowen:0 A:pr-st-billy-johnson:0 T:pr-st-rick-cotton:0 A:pr-st-roland-duplantier:1',
 'mojave|earth|': 'A:major-allen:1',
 'u-751263|multi|': 'A:sv-karen-omalley:0 T:sv-high-evolutionary-smu:0 T:sv-lord-tyger-smu:0 T:sv-lady-vermin-smu:0 A:sv-vulture-smu:0 T:sv-firedrake:0',
 'office|uni|noir': 'A:sv-ben-reilly-noir:2 A:sv-janet-ruiz:0',
 'alcove|uni|noir': 'A:sv-cat-hardy:0 T:sv-silvermane-noir:1 T:sv-megawatt-noir:1',
 'diamonds|uni|noir': 'T:sv-megawatt-noir:0',
 'argonne|uni|noir-fr': 'A:sv-ben-reilly-noir:0',
 'midtownhigh|uni|spectacular': 'A:sv-sally-avril-ssm:0 A:sv-glory-grant-ssm:0 A:sv-kenny-kong-ssm:0 A:sv-principal-davis-ssm:0 A:sv-st-john-devereaux-ssm:0 A:sv-glory-grant-ssm:1',
 'esu|uni|spectacular': 'A:sv-curt-connors-ssm:0 T:sv-lizard-ssm:0 T:sv-electro-ssm:0',
 'specoscorp|uni|spectacular': 'A:sv-twaki-ssm:0',
 'specbugle|uni|spectacular': 'A:sv-ned-lee-ssm:0 A:sv-j-jonah-jameson-ssm:0',
 'specrykers|uni|spectacular': 'T:sv-ox-ssm:0 A:sv-black-cat-ssm:1 T:sv-shocker-ssm:1 T:sv-mysterio-ssm:3 T:sv-molten-man-ssm:0 T:sv-black-cat-ssm:1 T:sv-walter-hardy-ssm:1',
 'specopera|uni|spectacular': 'T:sv-vulture-ssm:2 T:sv-big-man-ssm:1 T:sv-doc-ock-ssm:2 T:sv-hammerhead-ssm:1 T:sv-silvermane-ssm:1',
 'yfmidtown|uni|yfnsm': 'A:sv-peter-parker-yfnsm:0 A:sv-lonnie-lincoln-yfnsm:0 A:sv-doctor-strange-yfnsm:0 A:sv-mr-taylor-yfnsm:0 A:sv-mr-taylor-yfnsm:1',
 'yfoscorp|uni|yfnsm': 'A:sv-norman-osborn-yfnsm:0 A:sv-daredevil-yfnsm:0 A:sv-peter-parker-yfnsm:0 A:sv-doctor-strange-yfnsm:0',
 'yf110|uni|yfnsm': 'A:sv-andre-lincoln-yfnsm:0 T:sv-lonnie-yfnsm:0 T:sv-bulldozer-yfnsm:2 T:sv-carmilla-black-yfnsm:2',
 'yfprison|uni|yfnsm': 'A:sv-richard-parker-yfnsm:0 A:sv-may-parker-yfnsm:0',
}
T = {}
for pl, L in P.items():
    for e in L.split():
        k, j = e.rsplit(':', 1); s = F[k]['steps'][int(j)]
        T.setdefault(f'{k}|{s[1]}', {'at': []})['at'].append(pl)
json.dump(T, open(H + 'tags.json', 'w', encoding='utf8'), indent=0, ensure_ascii=False); print(len(T), 'entries,', sum(len(v['at']) for v in T.values()), 'links')
