#!/usr/bin/env python3
"""Battleworld's 28 regions: which title lives where. Checks every title in the app has exactly one home, then writes regions.js's title table.
   python3 regions.py            check only
   python3 regions.py --write    check, and print BW_TITLES for index.html
Names, and most barons, are the 2015 comic's (Doomgard, Egyptia, Bar Sinister, Weirdworld, Killville, Hala Field, New Attilan, Arachnia, Perfection, The Shield, The Deadlands...)."""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
R = {
 "doomstadt": "Fantastic Four (1967); The Fantastic Four (1994); Fantastic Four (1994); Silver Surfer; Fantastic Four (2005); Fantastic Four: World's Greatest Heroes; Fantastic Four: Rise of the Silver Surfer; Fantastic Four (2015); The Fantastic Four: First Steps; Avengers: Doomsday; Avengers: Secret Wars",
 "doomgard": "Hulk Vs. Thor; Thor; A Funny Thing Happened on the Way to Thor's Hammer; Thor: Tales of Asgard; Thor: The Dark World; Loki S1; Thor: Love and Thunder; Loki S2",
 "helios": "Hulk Vs. Wolverine; Planet Hulk; Iron Man & Hulk: Heroes United; Iron Man & Captain America: Heroes United; Thor: Ragnarok; Avengers: Secret Wars (2017)",
 "savage": "The Incredible Hulk (1977); The Incredible Hulk (1982); The Incredible Hulk Returns; The Trial of the Incredible Hulk; The Death of the Incredible Hulk; The Incredible Hulk (1996); Hulk (2003); The Incredible Hulk; Hulk and the Agents of S.M.A.S.H.; Hulk: Where Monsters Dwell; She-Hulk: Attorney at Law; Moon Girl and Devil Dinosaur; Kraven the Hunter; Captain America: Brave New World",
 "technopolis": "Iron Man (1994); The Invincible Iron Man; Iron Man; Iron Man: Armored Adventures; Iron Man 2; Iron Man (2010); Iron Man 3; Iron Man: Rise of Technovore; Big Hero 6; Big Hero 6: The Series; Marvel Rising: Heart of Iron; Ironheart",
 "spiderisland": "The Amazing Spider-Man (1977); Spider-Man (2002); Spider-Man 2; Spider-Man 3; The Amazing Spider-Man; The Amazing Spider-Man 2; Spider-Man: Homecoming; Venom; Spider-Man: Far From Home; Peter's To-Do List; Venom: Let There Be Carnage; Spider-Man: No Way Home; Venom: The Last Dance; Madame Web; Spider-Noir; Spider-Man: Brand New Day",
 "arachnia": "Spider-Man (1967); Spider-Woman; Spider-Man (1981); Spider-Man and His Amazing Friends; Spider-Man (1994); Spider-Man Unlimited; Spider-Man: The New Animated Series; The Spectacular Spider-Man; Ultimate Spider-Man; Marvel's Spider-Man; Spider-Man: Into the Spider-Verse; Spider-Man: Across the Spider-Verse; Your Friendly Neighborhood Spider-Man; Spider-Man: Beyond the Spider-Verse",
 "sentinel": "Generation X; X-Men (2000); Mutant X; X2; X-Men: The Last Stand; X-Men Origins: Wolverine; X-Men: First Class; The Wolverine; X-Men: Days of Future Past; Logan; Legion; The Gifted; Dark Phoenix; The New Mutants",
 "sinister": "Pryde of the X-Men; X-Men: The Animated Series; X-Men: Evolution; Wolverine and the X-Men; Wolverine (2011); X-Men (2011); X-Men '97",
 "egyptia": "X-Men: Apocalypse; Eternals; Moon Knight",
 "avalon": "Doctor Strange (1978); Doctor Strange: The Sorcerer Supreme; Doctor Strange; Cloak & Dagger; WandaVision; Doctor Strange in the Multiverse of Madness; Agatha All Along",
 "kitchen": "Daredevil (2003); Elektra; Daredevil S1; Jessica Jones S1; Daredevil S2; Luke Cage S1; The Defenders; Jessica Jones S2; Luke Cage S2; Daredevil S3; Jessica Jones S3; Hawkeye; Echo; Daredevil: Born Again S1; Daredevil: Born Again S2; Daredevil: Born Again S3",
 "killville": "The Punisher (1989); The Punisher (2004); Punisher: War Zone; Avengers Confidential: Black Widow & Punisher; Deadpool; The Punisher S1; Deadpool 2; The Punisher S2; M.O.D.O.K.; Hit-Monkey; Deadpool & Wolverine; The Punisher: One Last Kill",
 "hydra": "Captain America (1944); Captain America (1979); Captain America II: Death Too Soon; Captain America (1990); Captain America: The First Avenger; Agent Carter (One-Shot); Captain America: The Winter Soldier; Agent Carter S1; Agent Carter S2",
 "shield": "Nick Fury: Agent of S.H.I.E.L.D.; The Consultant; Item 47; Agents of S.H.I.E.L.D. S1; Agents of S.H.I.E.L.D. S2; Agents of S.H.I.E.L.D. S3; Agents of S.H.I.E.L.D.: Slingshot; Agents of S.H.I.E.L.D. S4; Agents of S.H.I.E.L.D. S5; Agents of S.H.I.E.L.D. S6; Agents of S.H.I.E.L.D. S7; Secret Invasion",
 "sokovia": "Captain America: Civil War; The Falcon and the Winter Soldier; Black Widow; Black Widow (Post-Credits Scene); Thunderbolts*",
 "warzone": "The Marvel Super Heroes; Avengers: United They Stand; Ultimate Avengers; Ultimate Avengers 2; The Avengers: Earth's Mightiest Heroes; The Avengers; Avengers Assemble; Avengers: Infinity War; Avengers: Endgame; Avengers: Endgame Encore (Post-Credits Scenes)",
 "perfection": "Next Avengers: Heroes of Tomorrow; Avengers: Age of Ultron; Avengers: Ultron Revolution; What If...?; VisionQuest",
 "knowhere": "Howard the Duck; Guardians of the Galaxy; Guardians of the Galaxy (2015); Guardians of the Galaxy Vol. 2; The Guardians of the Galaxy Holiday Special; Guardians of the Galaxy Vol. 3",
 "hala": "Captain Marvel; Captain Marvel (Mid-Credits Scene); Ms. Marvel; The Marvels",
 "marville": "The Super Hero Squad Show; LEGO Marvel Super Heroes: Maximum Overload; LEGO Marvel Super Heroes: Avengers Reassembled; Marvel Super Hero Adventures: Frost Fight!; LEGO Marvel Super Heroes: Guardians of the Galaxy: The Thanos Threat; Marvel Super Hero Adventures; LEGO Marvel Super Heroes: Black Panther: Trouble in Wakanda; LEGO Marvel Spider-Man: Vexed by Venom; LEGO Marvel Avengers: Climate Conundrum; LEGO Marvel Avengers: Loki in Training; LEGO Marvel Avengers: Time Twisted; I Am Groot; Baymax!; LEGO Marvel Avengers: Code Red; LEGO Marvel Avengers: Mission Demolition",
 "wakanda": "Black Panther; Avengers: Black Panther's Quest; Marvel Rising: Operation Shuri; Black Panther: Wakanda Forever; Eyes of Wakanda",
 "kunlun": "All Hail the King; Iron Fist S1; Iron Fist S2; Shang-Chi and the Legend of the Ten Rings",
 "attilan": "Inhumans; Marvel Rising: Initiation; Marvel Rising: Secret Warriors; Marvel Rising: Chasing Ghosts; Marvel Rising: Ultimate Comics; Marvel Rising: Battle of the Bands; Marvel Rising: Playing with Fire",
 "deadlands": "Blade; Blade: The Series; Blade II; Blade: Trinity; Ghost Rider; Blade (2011); Ghost Rider: Spirit of Vengeance; Helstrom; Morbius; Werewolf by Night; Marvel Zombies",
 "weirdworld": "Solarman; Power Pack; Man-Thing; Runaways S1–S2; Runaways S3",
 "mojoworld": "WHIH Newsfront (Part 1); WHIH Newsfront (Part 2); Team Thor, Team Thor: Part 2 & Team Darryl; The Daily Bugle; Wonder Man",
 "chronopolis": "Ant-Man; Ant-Man and the Wasp; Ant-Man and the Wasp: Quantumania",
}
s = open(os.path.join(H, '../../index.html'), encoding='utf8').read(); i = s.index('const DATA = '); D, _ = json.JSONDecoder().raw_decode(s[i + 13:])
allT = [x['t'] for c in D['chapters'] for x in c['items']]; got = [t.strip() for v in R.values() for t in v.split('; ')]
miss = [t for t in allT if t not in got]; odd = [t for t in got if t not in allT]; twice = sorted({t for t in got if got.count(t) > 1})
print(len(R), 'regions,', len(got), 'of', len(allT), 'titles'); print('missing', miss); print('unknown', odd); print('twice', twice); print({k: len(v.split('; ')) for k, v in R.items()})
if miss or odd or twice: sys.exit(1)
if '--write' in sys.argv: ix = {t: k for k, t in enumerate(allT)}; open(os.path.join(H, 'titles.js'), 'w').write('/* made by regions.py: which title lives in which region, by its place in the chapters */\nconst BW_TITLES = ' + json.dumps({k: [ix[t.strip()] for t in v.split('; ')] for k, v in R.items()}, separators=(',', ':')) + ';\n')
