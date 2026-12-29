# What's missing: the check of 29 December 2026

Owner: "is the content in this app fully accurate? ... is everything complete? Like the indexes and network and atlas etc are any people or things or places missing? Or content within those?"
The owner's word the same day: "Sure go for it also check the other things not just sacred timeline too right beyond, spiderverse, xmen, pruned etc". So everything here goes in, and the other universes get the same check. How it goes in: `BRIEF.md` (the writers' rules), `kit/` (their tools), `final/` (checked batches), `merge.py` (folds them in; safe to rerun), `places/places.py` (the map pins), `pick.py` (links older entries to the new pins).

How: every title and episode page on the MCU wiki (608 pages; its lists of cast, items, places) against the app with everything watched, then marvel-movies.fandom.com for the Sony, Fox and older films. The scripts are beside this file (they were run from a scratchpad; fix the paths first).


**All of it is filled (29 December 2026, on the branch; main waits for the owner's push).** What follows is the list as it was found. What went in is `final/*.json` (173 people, 90 objects, 48 entries for files that were there), `fixes.json` (corrections) and `places/`; what stayed out, and why, is each batch's `dropped`. The seven titles with no cast list were checked against transcripts and Marvel Database: only Spider-Noir had real gaps. Each batch was written from sources and checked by a second reader who didn't trust the first.

## Accuracy
100 random entries from people's records (60 from the files written in November, which no sample had covered; 40 from the rest), read beside the wiki: 0 wrong, 4 with no page to check against (Gretch, Mr. Taylor, Jocasta's ambush of Paladin, Katerina Wells's death). 0 of 96 still allows up to about 3% wrong. Earlier samples of 600 a part: 0 to 1.5%.
The other universes (29 December): 108 random entries from the Sony, Fox, Pruned and cartoon files (people and objects), read against the film wikis, Marvel Database and transcripts: 1 wrong (Harry Heck in The Punisher (2004) isn't killed "in a car shootout"; fixed in `fixes.json`), 1 to settle (the thing Doctor Doom gives the Thing in Spider-Man (1994): the app says watch, Marvel Database lists a "Power Separator Bracelet").
Not sampled then: the logs, reports and Network since November. They are now:

### The second sample (29 December 2026)
Owner: "Were the pages (including logs) a second time with a different sample to ensure accuracy?" The readers' rules are `sample2/READ.md`, what they found `sample2/OUT_*.json`, what was overruled `sample2/review.json`; every fix is in.

| page | sample | wrong | unclear |
|---|---|---|---|
| Records (people and objects) | 90 | 1 | 1 |
| Logs | 90 | 3 | 1 |
| Network | 90 | 4 (all cartoons) | 0 |
| Battle reports | 40 | 8 | 0 |
| Atlas | 60 | 0 | 2 |

Where that was bad, the whole kind was read, not a sample:

| read in full | items | wrong | unclear |
|---|---|---|---|
| Battle reports | 212 | 61 | 9 |
| Cartoons: X-Men (both), Spectacular, Spider-Man 1967 and 1994, and the rest | 3,333 | 509 | 41 |
| Logs, every paragraph | 495 | 34 | 4 |
| Live-action entries that tell more than one event | 1,507 | 539 | 0 |
| Live-action show connections that tell more than one event | 2,903 | 700 | 6, all settled |

Most of the 539 are one habit, not a false fact: "In episode 10, X does A, B and C" where only C is in episode 10. The rest of the live-action entries with an episode number (312) were read once more by hand: 3 wrong.
**The live-action connections (2,903: a sample of 100, then the other 2,803 in 13 parts, `SAMPLE_ne*.json` / `OUT_ne*.json`).** 700 put right: about 630 the same habit (an older event told as if it happened in the episode named), about 70 a wrong detail. Examples: Nico and Karolina never break up; Wong neither rescues Madisynn nor lives with her; Vision never tells Thomas his memories are a delusion (only in simulations in his head); Ayo takes Bucky's arm off with a combination, not a command; Pilgrim's man is shot in the gut, not the chest. Settled by hand: `sample2/review.json`.
- Three pairs had their two cards on each other's page (John and Olivia Walker, Luke and Burstein, Layla and Mogart), and one more in the 1994 cartoon. A correction can now say whose page a card is on (`side` in `text2.json`, made by `take.py`, read by `relbake.js`), or two swapped cards undo each other. The whole Network was then searched for more by names, kin words and he/she: only the Walkers' second line.
- 347 of the 7,888 show connections carry a season and no episode. They open when the season is finished: never wrong, only later than they could.
- After "In episode N," an ordinary word starts small and a name keeps its capital (358 entries; the list `W` in `index.html`).
- Every Avengers: Doomsday line was read against a scene-by-scene summary (filmcolossus.com); a handful changed.

### Debatable, listed (owner: "some things may be up for debate or unclear but then that should be listed")
**Sources disagree; the app picks one:**
- The Kingpin's nightclub in Spider-Man (1967): Times Square or Greenwich Village. S.H.I.E.L.D.'s Tesseract base in The Avengers: New Mexico or Nevada. The Temple of Eternal Night in Blade (1998): Los Angeles or New York.
- ~~Avengers: Doomsday: how Cyclops gets out of the chasm, who gets whom aboard the jet~~ **Settled** by a scene-by-scene summary (filmcolossus.com): Cyclops blasts himself out, and Nightcrawler teleports aboard by himself. Where on his body Gambit is stabbed: neck or shoulder, so the app only says he is knifed. Loki's crown and Congressman Gary's line rest on one source each.
- Whether Ego sends the young Peter Quill to Earth (What If...?). Whether Shaman joins the break-in. Whether Stoner arrests Coulson and May before or after the launch fails.
- Sam's captured suit comes from the MCU wiki alone. The scene with C-Synth may be a false memory. Logan's dog tags left behind in 2029: seen in the film, but no source says he leaves them.
- Blade: The Series' two-part pilot: no source says which part each thing is in.
**A choice, not a fact:**
- Compound or Raft for Ogden, Cain and Sands. (Mayor Morris is in the Raft since 29 December 2026, the owner: "Yes move him".)
- Ralph Bohner stands as Pietro in the Westview report, so as not to spoil him.
- People never named on screen, filed under the name the credits or the wiki give: Nina da Costa, Grift, Lonnie's parents, Perry, Pudge.
- The thinnest files: Lorraine, Rusty, Schneider, Hutter, Amalia Chavez.
- The Tony Stark of Earth-1438 has a bubble with no connections: all his file has is his escape and the crash on Battleworld.
- Left out: the Atomic Steed and Knull's sword.
- Earth-1438 and Earth-1127, lost in Doomsday, stand on the Atlas's Multiverse map (owner, 29 December 2026). The Incursions tab keeps the 52 worlds of the Incursions box and nothing else.
- Not debatable, only the app's own frame for the Incursions box, there on purpose since October 2026: "On the TVA's monitors, Earth-X is marked terminated", which closes its 52 worlds. No film shows it for those worlds.

## Missing from someone's record (the app has the person; the title is not on their file)
- ~~Captain Marvel, mid-credits; Black Widow, post-credits; Spider-Man: Brand New Day, credits scene~~ **Wrong: these were never missing.** The entries were there all along; the test profile ("everything watched") didn't tick the credits-scene rows, so it hid them. Fixed in `tour/tour.js`
- VisionQuest finale: Doctor Doom finds Wanda under Darkhold Castle
- Avengers: Doomsday: Namora, Attuma (in the cast; what they do is not in the wiki's plot yet)
- To decide: Karen Page and Curtis Hoyle in One Last Kill (Frank only imagines them)

## People with no file
Never judged by the November sweep (no record of a decision):
Carina (Guardians of the Galaxy; the Collector's assistant who touches the Power Stone. Only her What If...? version has a file), Nomble and Yama (Dora Milaje, 4 titles each), Ivan (Tracksuit Mafia, Hawkeye and Echo), Wendy Conrad (Hawkeye), D'Spayre (Cloak & Dagger S2's villain), Ingrid Mackintosh (Luke Cage), Bertrand Crawley (Moon Knight), Wrecker and Piledriver (She-Hulk; Thunderball has a file), Krugarr, Vanisher, Shatterstar, Irene Merryweather (Deadpool 2), Barracuda and the Gnucci sons (One Last Kill), Copperhead (Brave New World), Annie Reynolds, the Magistrate's family (Runaways), Graciela (Runaways)
Each still needs the owner's rules applied (a name said or shown; one-episode guests out unless the episode turns on them). Left out on purpose already: see `unfiled/dropped.json` and `cut.json`.
No cast list found, so not checked: X-Men (2000), Spider-Man (2002), Daredevil (2003), The Punisher (2004), Fantastic Four (2005), The Amazing Spider-Man, Spider-Noir.

## Things not in the Collection (signature ones; 558 are in)
- Weapons: Heimdall's sword, Gamora's Godslayer, Drax's knives, Valkyrie's Dragonfang, Loki's daggers, Sylvie's sword, Corvus Glaive's glaive, Proxima Midnight's spear, Cull Obsidian's hammer, Kate Bishop's bow, M'Baku's club, the Dora Milaje spears, Mack's shotgun-axe, Bobbi's staves, Gambit's staff, Moon Knight's crescent darts, Red Guardian's shield, Wilson Fisk's hammer
- Worn or built in: Agatha's brooch, Loki's helmet, Doctor Doom's armor, the Fantastic Four's suits, Thor's mechanical eye, Rhodes's leg braces, Yo-Yo's arms, the photostatic veil
- Ships and vehicles: the Royal Talon Fighter, Ebony Maw's ship, the Necrocraft, the Runaways' Leapfrog, Steve's motorcycle
- Other: Fitz's drones (the D.W.A.R.F.s). (Star-Lord's Walkman is covered by Awesome Mix Vol. 1.)

## Places
**Done on 29 December (`places/places.py`): 57 new pins and 114 entries**, with maps of their own for Spider-Noir, The Spectacular Spider-Man and Your Friendly Neighborhood Spider-Man. Doomstadt turned out to be on the map already (Battleworld); Philadelphia is only a bus depot, so it was left out.
What the first look said: nearly every city and country with a scene is in. Single buildings sit inside their city's entry on purpose. Worth a look: Doomstadt, Yucca Valley (Damage Control's prison), Philadelphia, Albany, Lancaster (Edwards Air Force Base), Milwaukee, Pasadena

## Network
All 2,269 bubbles open a file and every person with a file has a bubble. Anyone added above needs both.
