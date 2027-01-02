# MCU Tracker: handoff

A Marvel watch tracker, built as a single-file PWA (a "S.H.I.E.L.D. datapad"). **This top part is the current handoff (rewritten 28 December 2026, evening) and is all a new chat needs to start.** Below it, under
"Reference", is every older note, kept word for word. Where the two disagree, this top part wins.

## Starting a new chat

1. The repo is `rdebraine248-code/mcu-tracker`. **The source is on the branch `claude/funny-bohr-4vx32b`, not on main** (it carries on from `claude/vigilant-maxwell-sfr865`)**:** main holds only the built app. Start your session's own branch from it:
   `git fetch origin claude/funny-bohr-4vx32b && git checkout -B <your session's branch> FETCH_HEAD`, push your own branch from then on, and put its name here. Every other branch on GitHub is older.
2. If the owner uploads a copy of this file and it differs from the branch's, the branch's is newer. There is only this one handoff; don't make another.
3. Read this top part. Before touching an area, read its notes in the Reference (search for its name). Read the memory notes too, if the session has them.
4. Start with "What's next" below. Don't reopen anything listed under "Done and closed".

## Where things stand (2 January 2027)

- **LIVE since main `ecb0d48` (2 January 2027; "yes, push it once the tests pass. Leave the name of the app alone"): the app's own icon, openings that start from the dark, and one log entry put right.** 15 lines that cover it, none failed.
  - *The home-screen icon, approved 2 January 2027 ("yes, push it once the tests pass"):* the Avengers' A as a hologram on the datapad's glass. Their words, in order: "The a but in a holographic and screen style", "With a phone style border like you have but right now yours is military bunker not tech" (so a slim polished band, a thin black border, no screws, no rough metal), "The a needs to move up to be centered in the circle" (the A's own ring and the dial round it share one middle). **The app's name stays "Marvel Datapad"**, under the icon and on the plain start-up ("Leave the name of the app alone"). To make it: in `mockup-data/icon/`, `node holo.mjs a.txt ART/holo.png`, `node holo.mjs a.txt ART/phone.png .93`, a copy of `holo.png` as `ART/apple.png`, `python3 icon2.py ART OUT holo` (and `phone`, `apple`; needs mitsuba, pyoidn and mapbox_earcut; `q` and `m` are faster and smaller), `python3 pack.py OUT/holo.png OUT/phone.png OUT/apple.png REPO`, which writes `icon-192`, `icon-512` (plain, never maskable: Samsung frames those in white), `icon-apple` and the Android app's. Change the `?v=` with it (`index.html`, `manifest.webmanifest`, `tests/buildtb.py`; now 7). **The owner's phone has the Android app, whose progress lives in the app: never tell them to remove it.** Its icon needs a new APK over the old one.
  - *The home-screen icon, the first takes, turned down:* "Either that first one with just the M, or that third one, but instead of the red square, it's the data pad or a comic book or a movie screen or something ... I don't want this to be the Marvel app, right? I want this to be this app", then, before seeing the finished one, "push everything else, because I have notes on the app icon". Made: the datapad, its screen red, MCU on it (Claude's pick), and three more takes: a tall one with the M, a comic, a movie screen. `mockup-data/icon/`: `node art.mjs ART`, `python3 icon.py ART OUT [q|m] pad padw padm comic movie`. **Turned down, 2 January 2027: "Theyre not great because its 4th wall breaking and not an icon for this app in universe"** (no MCU, no M, no titles of ours).
  - *No small picture before an opening* ("I dont want there to be a small picture that the app opens on that it's outdated isn't it"): the browser's launch screen used to be drawn once more and faded, on the plain start-up and on S.H.I.E.L.D.'s everyday opening. Gone (`bootSplash`); every opening starts from the dark, and `ct104 icon` checks all six. What the phone itself shows while an installed web app loads (its icon on a plain color) is the browser's and can't be turned off.
  - *The icon on any phone, 2 January 2027 (Android app 1.3 (4) sent, not yet heard how it looks on their phone; the iPhone's is LIVE since main `0d20a9a`, "Yea push"):* 1.2 went on over the old one and showed the new icon, "but the corners are cut off", and then "But I also want this to work universally". Every maker cuts its own shape, so the metal now goes on past the picture's edge and the glass is let into it (`phone` in `icon2.py`): a circle, a squircle, a rounded square, a teardrop or a Galaxy's (measured from the owner's home screen) all end in metal. **One bright metal, never a dark one outside a bright rim ("No not the darker metal").** An iPhone takes a plain square and rounds it itself, and would have painted the see-through corners of `icon-192` black, so it gets `icon-apple.png` of its own (`apple-touch-icon` in `index.html`; `ct104 icon` checks it; never seen on a real iPhone).
  - *The Android app 1.2 (3), signed with the owner's key and sent to them on 2 January 2027; it installed over the old one, so the key is the right one; not yet heard whether it starts with nothing in the middle:* the new icon, and nothing in the middle of the screen while it starts (`values-v31/themes.xml`; Android 12 and up puts the app's icon there, which is where the old eagle still shows). It was built here with a throwaway key and builds clean; then with the owner's `datapad-release.jks`, which they attached with its password (neither is kept here; ask again for the next one, and pass them as `ORG_GRADLE_PROJECT_dpStore` and `ORG_GRADLE_PROJECT_dpPass` so the password is in no command). The key's certificate: SHA-256 `19:86:FD:DF...6D:98:0A`, made 30 October 2026. Setting up: command-line tools from `dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip` into `/opt/android-sdk/cmdline-tools/latest`, `sdkmanager "platforms;android-36" "build-tools;35.0.0"`, then the build line under "The Android app" below (`mirror.gradle`: a `beforeSettings` block that puts the mirror first in `pluginManagement` and `dependencyResolutionManagement`).
  - *The Sony Spider-Men's Doomsday entry* ("Can you also read doomsday entry in the sony spidermen log"). Its first sentence had no verb, and it never said why Peter fights them: he had a deal with the X-Men to save both worlds. Rewritten against the wiki's pages on that Peter and on the end of Earth-1127. Every other box's Doomsday entry was read too; none needed it. Checked: `content.js`, same report as the live app. Then "The last sentence needs work": it ends on Magneto pulling the bomb "just beyond the reach of Peter's webs".
- **LIVE (main `fd9d64a`, 2 January 2027, overnight, on their "those should be pushed when ready"): three things they found last thing at night.** The test app "Themes" is the same build (version `1798875150-73f4`).
  - *The Themes page:* "the Shield tab broke during the animation into the theme. And then from Shield to Mystic Arts, same thing." In their recording the row let go of, and every row under it, was gone while the next theme opened. A pressed row shrank and sprang back; that gave it, and the rows under it, layers of their own, all to be painted afresh at the very moment the page was held still for the switch. It was in all six themes. A pressed row only dims now (`switch.css`). The switch is the only place in the app that holds the page like that (`startViewTransition`), so nothing else needed it. Check: a row's `:active` forced over CDP must not change the page's layer count (`LayerTree`); before, it went up by two.
  - *The Atlas's zoom:* "when the atlas is full and I go from one to zoom in to zoom out all the way, it stutters ... At least in Shield". S.H.I.E.L.D. traced the whole coast, 13,929 corners, eight times a frame; the others once or twice. Now only the coast that's on the map is drawn, with fewer corners while it moves (`atlShore`, `atlMoving`), S.H.I.E.L.D. traces it once and lays that tracing down for its edges and glow (`trace` in `screen/atlas.js`), and which names show is worked out when it stops, not every frame (`atlNaming`). One frame in S.H.I.E.L.D.: 117 ms before, 20 after; every theme gets more pictures a second. Standing still it's drawn whole: S.H.I.E.L.D. looks the same side by side, HYDRA (which draws the way Wakanda, the TVA and Fantastic Four do) is the same to the pixel but for a few at the very closest.
  - *Field reports:* "I think we should cut the briefing part of the field report. And just keep the debrief." One window, always the Debrief, its name standing on it as a heading; `msSide` and the second tab are gone. A chapter log's own Briefing and Debrief are something else and stay.
  - *The run:* the 51 lines that open the Atlas, a report or the Themes page; 4 failed. Three were one real fault, mended before it went out: put away halfway through a zoom, S.H.I.E.L.D.'s map had no size and its tracing couldn't be laid down. The fourth was the "On your left" test looking before the last row had settled; it waits now. Those lines and the Atlas's others again on the final build: none failed.
- **LIVE since main `9b28f75` (2 January 2027; "push everything else, because I have notes on the app icon"): the profile emblems, the messages to you, one HYDRA symbol, what's on your card to be read, the name box and Mystic's blink.** 45 lines that cover it, none failed; the live files were compared with the build and are the same. The icon is the one part that isn't in the app.
  - *The messages to you (Comms):* "other messages that are directed to you, the agent, because of the data pad you hold, that should be translated to in-theme messages. Now, those shouldn't be confused with messages that are tied to movies. But how is that going to work for messages that do both?" Three kinds, in every theme but S.H.I.E.L.D.'s, which keeps its own:
    1. *About your place in it* (`MSG_MINE`, 7 titles, 8 in the TVA): the theme's own people write it, with the same news, and a real line from the film stays word for word (Stark's evaluation). `themes/msgs/<theme>.js`, `MSG_OWN`: `[from, to, clearance, re, text]`.
    2. *Only telling what happened* (`MSG_HEARD`, 23): Natasha's Red Room, Darcy, Woo, Fury. Words and writer stay; it's to somebody else now, and the label says how your side got it: "Intercepted transmission", "Read in astral form", "War Dog report", "Timeline record", "Signal from another Earth". Four that were for everyone anyway keep their own label.
    3. *Never to you* (telegrams, intercepts, notices, the TVA's): untouched.
    Your side has its own channel chip (`cmChans`), and the line that read "Rank" or "Standing" ("Rank: Burn after reading") says "Marked". A new message to the user needs a place in 1 or 2, or `ct103` fails. Facts checked: Strucker's "age of miracles", Sitwell naming Strange among Insight's targets, L1130 and the Gobi, T'Challa reaching for Okoye. Lines nobody could confirm aren't given as quotes.
  - *One HYDRA symbol:* "of course, use the cleaner one and be consistent throughout the app". The fresh trace is in `HYDRA_D` (`hydra/mark.js`, `wakanda/cloth.js`, scaled to the old box), the realm page (straight from `EMBLEMS.hydra`), Fantastic Four's and Mystic's Secret Empire boxes (`tubes.mjs`, `scribe.mjs`) and HYDRA's doors (badge, file, hall: `doors/hydra.py`; it needs mitsuba, shapely, mapbox_earcut, pyoidn, opencv and scipy from pip on `PYTHONPATH`, and Montserrat in `$S/font`; the badge's edge is .0045 now, or the thinner arms tear).
  - *What's on your card to be read, and your number (the doors' egg starts there):* "it doesn't make sense now looking at the sorcerer's page for there to be a barcode and an AI number ... shield keeps the barcode, which by the way, the lines of the barcode need to be fixed because they like move on a 3D plane ... whatever you change it to needs to be recognizable enough as a like activation point for that egg." S.H.I.E.L.D.'s bars were one pattern repeated, which the eye reads as ridges turning; it's a real Code 128 now (HAIL HYDRA). `idStrip()` in `index.html` prints it on both cards (the Agent File's and the Level 7 reader's), `ID_NO` writes the same six digits each side's way: S.H.I.E.L.D. `AI-`, HYDRA `ASSET` (its bars say SHIELD), the TVA a letter and a number as it calls its hunters (B-15), its bars slipped out of line and falling back in as they're read, Fantastic Four `FLIGHT`. **Mystic and Wakanda have no bar code and no figures:** a sign for each digit, three either side of what answers, a seal among runes and the lit bead on a strand of Kimoyo beads (`.hf-strip.six`). Those two come and go in light, as anything live does there; held, the light runs out from the middle. Colors and beam: `bars:` in each theme, `SKINFX.code` in `paint.js`. The egg's clue says what's on your card. Your AI number itself is never changed (`ct93`).
  - *The name box:* "the default text when you click it is code name. That's left over from Shield." The list of words had it, but the box is put on the page by itself and only boxes inside something were looked at (`say1`, all three copies). "Name" everywhere but S.H.I.E.L.D.
  - *Mystic's blink:* "when I click to unseal ... a chapter page, it blinks". The cover wore the fire's picture as its mask from the moment of the tap; until that picture was drawn the cover wasn't there, so the line under it showed for a frame or two, blurred. The mask goes on when the fire does, and an all but invisible piece (`.bnw`) has it drawn by then. Characters had it too. Every other theme, chapters, characters and Extras, filmed on a slowed processor and read frame by frame: none has it.
  - *Their size:* "In Mystic ... the emblem leaves a lot of negative space in the orange circle space that the emblem should take whole ... the circular emblems just looks small. And I'm not sure about other themes." The circle had been made bigger and the emblem hadn't; S.H.I.E.L.D., Wakanda, the TVA, the list to choose from and the Archives had gaps of their own. One rule now, for every frame in every theme: the frame says how far its inside reaches (`--er`, in px), the emblem's measured size does the rest (`EM_SEAT`, `emSeat` in `index.html`): a round one fills it to the rim, one with corners goes to 93% of it, each centered on its own width and height. A new emblem needs its line: `themes/check/emblems.js` prints them all. On your card it's the same size in S.H.I.E.L.D., HYDRA, the TVA and Fantastic Four ("so it's not the only one that's the smaller size"): those three had a gauge, a screen edge or a ring inside the same 58px; their frames are 70, 66 and 70 now. `EM_FIT` stays for the drawings in Fantastic Four's and Mystic's boxes.
  - *Whose they are:* "initially only the shield emblem was unlocked and usable, but that needs to change and be associated with the theme that you choose." Each theme brings its own (`EMB_THEME`, `embGiven`): the eagle, HYDRA's, Doctor Strange & Wong's, Black Panther & Wakanda's, Pruned Characters', the Fantastic Four's. On "noodle on how to make Shield unlock like all the other ones" and "how Hydra's gonna function": an emblem is yours by its theme, by one of its own titles, or by its character's box, whichever is first. The eagle's title is The Avengers, as its theme's is. HYDRA has no box, so it's the theme or The Winter Soldier, which is the same title. It goes one way: an emblem never opens a theme, and a theme never names or opens a box (in the list its emblem goes by the theme's name until its box is known). **Claude's answer, waiting for their word.**
  - *HYDRA's emblem:* traced from the picture they sent ("This one"), rings at its own proportions, in the finish of the others (`hydra_emblem.py PICTURE index.html`). They added that it's the one the app already uses: it is, but that older trace had lost the teeth and joined some arms; it's gone now (above).
  - *Checks:* `ct102`: the rule through all six first starts, and every emblem measured in every frame in every theme. An old save keeps every emblem it had; HYDRA's turns up as new once The Winter Soldier's been watched.
- **LIVE (main `27acd8d`, 2 January 2027, on their "push it once the tests pass"): the new first start, and with it everything under "what's locked, and how it opens" below.** The test app "Themes" (version `1798865142-6714`) is the same; to see a first start there: Agent File, Reset datapad (it goes back and forth between a brand-new app and a part-way one).
  - *The run:* one full run on the exact build, 118 lines, 3 failed, all three in the tests and none in the app: `ct86 gate` knew only S.H.I.E.L.D.'s old first start, and `back` (the Accords, Level 7) and `ct56` opened boxes for somebody not met yet, which are locked now. Mended, run again alone, passing.
  - *Somebody's own app, before and after:* what the old live app saved, opened in the new one, at four points (nothing watched, six chapters in two themes, everything): no box locks again, nothing watched is lost, the theme stays, nobody is asked to choose. An act already finished counts now even with one of its boxes shut (Act I, 30 XP), filed without a pill.
  - *Their words:* "we need an app-wide standard initialization screen and then a choose your own theme ... then the other ones are unlocked as they are, and so Shield would be unlocked with the Avengers." · "not a shield themed blank data pad, right? It needs to, like the OS needs to boot up. Then a OS style selection screen for each theme. Then that theme initializes. Then we get started." This turns round the older "a new start is always S.H.I.E.L.D., no choosing screen of any kind".
  - **The order:** a plain grey self-check, "Choose your theme" (six real front pages, side by side), then that theme's own first start, then its first message. The sentence under the choice is cut on their word ("Cut that sentence, the others open as you watch"). The theme picked is home (`state.home`); S.H.I.E.L.D. opens with The Avengers for whoever starts elsewhere. Saves from before keep S.H.I.E.L.D. and are asked nothing.
  - **Each theme's own:** S.H.I.E.L.D. as it was. HYDRA hacks S.H.I.E.L.D.'s ("is it hacking the Shield one"). Mystic Arts "an old leather thick spell book that like cracks open" (after the Book of Cagliostro). Wakanda a dark glass pad: Kimoyo beads light round a stone, then crumble into the sand that makes the mask. The TVA's TemPad opens dark, "like you press to turn it on and then it boots up a new agent". Fantastic Four's was left open ("I don't know"): a console with H.E.R.B.I.E.'s reels counts 1, 2, 3 and the 4 becomes the emblem; **Claude's idea, not theirs yet.**
  - **The first message is from that theme's own people:** Red Skull, the Ancient One, King T'Chaka, Mr. Fantastic, as they named them. The TVA's they left between He Who Remains and "the three heads": it's the Time-Keepers, because He Who Remains is a secret until the end of Loki S1.
  - *How:* `themes/first.js` and `first.css` (`FIRST`: `post`, `choose`, `take(k)`, `own[k]`, then `play` into the everyday opening or `done` onto the page), a `first.js` in each theme, previews in `themes/pages/` (made by `shots.js`), `WELCOME_BY` in `index.html`. `hold()` keeps the choosing screen's looks while the theme goes on behind it: a theme repaints every button and heading in the app.
  - *Checks:* `ct101`, in seven parts: each theme's whole first start, and `more` (old saves, no motion, no signal, nothing kept). Looked at 360, 412 and 1280 wide and on its side. `p.reload()` isn't an app start; open a new page.
  - **Their second look (2 January 2027):** "There was a jump in mystic", "Check all openings too", "The spell and surrounding circles of mystic sets everyday opening and maybe new to i haven't seen aren't correct and proportional and up to the visual language".
    - *The jump:* putting the theme on held the screen up for a third of a second, and the fade to the opening was lost in that wait. Now everything heavy is done first, `caught()` waits for a few quick frames, and only then does it fade; `hold()` keeps every look on the choosing screen but sizes and places. It was in all of them, so it's fixed for all of them. The book also swings slower and evenly.
    - *The spell:* `mystic/skin/cast.js`, one drawing for the everyday opening and the glass of the book. It's the shield he casts (the film's, and `MY.SEAL`), worked out instead of traced: true circles, one space (`GAP`) between all lines that run together, a small circle on the middle of each side of the two squares, a band of writing round it; it stands upright when it's finished. The ring round it is a true circle with its fire lying along it (it had lumps). On the book, the seal and what's pressed round it sit in the middle between the rails (they ran under the left one).
    - *All twelve openings* (six everyday, six first) filmed and gone through frame by frame. Found and fixed: Fantastic Four, HYDRA and Wakanda began with their dark snapping from the loading screen's color to their own; Mystic's sparks flew before there was a ring. The TVA's first start showed the page without its dock for a moment, then the dock popped in. S.H.I.E.L.D.'s and HYDRA's typed "DOWNLOADING" over "AUTHORIZED" before it had gone.
    - *The dock is part of every opening:* an old rule in `index.html` hid it until an opening was marked as uncovering the page, and each new opening had to know about it. The owner: "That's a stupid rule ... If it can be part of the opening thing, it should." The rule and Mystic's way round it are gone: the opening lies over the dock, and it's simply there when the page shows.
    - *No words that say what to do (2 January 2027, later):* "I don't like touch the seal to open or something ... you know my rule, I don't like the touch, press, swipe, zoom language." None of the first starts has any now. The TVA's glass stands by with a picture of its red key in its own pixels, going down and coming up, the real key lighting as it goes ("a pixelated picture of the red button"; `over` in `tva/first.js`), and wakes from that picture outward. The glass in Mystic's book and Wakanda's stone come and go in light. A tap anywhere still starts each of them. `ct101` keeps every word the first starts draw and fails on touch, press, tap, swipe, hold, pinch, zoom or drag.
- **LIVE (main `27acd8d`, 2 January 2027): what's locked, and how it opens, in every theme.** For a small change here, run only what covers it: `ct91`, `ct95`, `ct97`, `ct99`, `ct100`, `ct63`, `ct90`, and what else opens boxes.

**Since then (2 January 2027, second and third rounds).** **Nothing opens by itself any more, in any theme:** "Oh is it Because they unlock automatically? No, I don't want that. I want to press the unlock." A finished box, and somebody their films have named, gets its Unlock (Mystic Arts: Unseal) and waits for the tap. Where it says below that something opens by itself, this is newer. Settled: "Wakanda is good. Hydra is good." **The TVA's timeline monitor is on every Extra, Incursions too; the Time Door is gone** ("Not door we're doung timeline"), and the branches grow in one natural movement. The owner on the extra layer over Extras: Mystic's scroll "looks great", S.H.I.E.L.D.'s "I like", HYDRA's laser net (switched off beam by beam) they like; Fantastic Four's they haven't mentioned. Waiting for their word on these:
  - **TVA: the timeline monitor.** "timeline stable, then Nexus event detected, then the screen fuzz, quote, screen fuzz, preview page": one calm line between the red ones, and a tap says "Timeline stable." (`warn`); when its time comes the branches go over the red and it **waits there** (`hold`, `.wheld`, `state.wards[id] === 2`) till you tap Unlock. *Turned down:* the ragged glowing edge ("half burnt"), the same in pale blue, Alioth ("horrible. Absolutely not"), the branches shrinking back into the line.
  - **TVA: its own fuzz** (`tva/fuzz.js`): a channel change, snow in bands that cut in and out, and the picture locking in from big blocks to small. They didn't want Fantastic Four's tuning twice ("at least use [...] a different animation"); `tune.js` is Fantastic Four's alone now. There the snow takes the words too: they used to fade into the dark first.
  - **Wakanda: the stuff of the Panther's suit** with the suit's small seal in the middle, standing tall ("long from top to bottom"), ribbed seams and Wakandan letters, all from the film's close-up in Shuri's lab; it goes in scales, the seal last. *Turned down:* plates, the Border Tribe's panes of light and their blanket ("definitely not the flag"), the suit with its collar, claws and chest, and a big made-up seal off to one side ("I don't know if it's authentic").
  - **Wakanda: the sand writes the line.** It used to only get darker under it ("it's just brightness turned down"). The grains run together into the letters, left to right, stand, and come apart into the picture, for chapters, characters and Extras (`words`, `run2` in `wakanda/sand.js`). What's on screen is worked out ahead, a few thousandths of a second at a time: on a processor four times slower the freezes of 100 to 200 ms, over and over, are gone; about 100 ms is left at the tap itself.
  - **A locked box "shows but doesn't show".** The theme's own lock damages the picture under it: S.H.I.E.L.D. glass with the eagle, HYDRA's broken feed, Mystic Arts' one magic seal with the emblem's pieces turned out of place, Fantastic Four's snow, Wakanda's loose sand, the TVA's amber grain. *Turned down:* the picture dimmed, a plain emblem, a card that swings away, Wakanda's parting doors, the wax seal on the spell itself, the spell moving to the middle, its clockwise wipe ("It needs to like fizzle out and amber out and burn out"), the parchment square, the TVA's big dots and corner marks, S.H.I.E.L.D.'s bright borders on locked boxes ("they should all be part of the background for uniform's sake").
  - **Characters are locked and unlocked exactly as chapters are** ("let's have the characters act just like the chapters where unlocking reveals the preview box with the emblem and the name and stuff like that, and the quote"): one tap, their line, then who they are, on the page; a second tap opens them. *How:* `.cover.nw` in `tile()` and each theme's `head()`; `charHush` (who has it), `charUnlock`. Extras are one tap too ("you have to unlock it and then reveal it? That seems annoying").
  - **What opens by itself.** Somebody their films have named (`charsOut`), and since this draft **any box all of whose titles are watched**, in any list, in any order, a chapter or an Extras one: "do chapters reveal when all of their things have been watched, just like logs?" · "does that make sense to leave it alone now?". This replaces "Keep it locked" and "Not on the chapter page" (the entry on names in the Log, below). *How:* `nameKeep` opens it by the Log's rule (`slMet`) and notes it in `state.selfOpen` (1: its lock goes the next time you see it; 2: its line is said the first time you open it); unchecked before you've seen it, it's shut again. Extras still wait for the story. On an old save it's all filed quietly (`state.achSelf`).
  - **An extra layer over the Extras nobody can open yet** (their idea): Mystic Arts a scroll with a wax seal that unrolls onto the spell, S.H.I.E.L.D. a file in cipher, HYDRA a laser net, Fantastic Four a STAND BY card, Wakanda the stuff of the Panther's suit, the TVA its timeline monitor. It goes by itself when the story gets there, or after ten taps and a yes. *How:* `themes/ward.js` and a `ward.js` in each theme.
  - **Wakanda's faults were in the app, not in the recorder:** the lock came back for half a second on characters and Extras, and the picture "reveals faded and then pops in at the very end". The grains now carry their true color and close up as the cloth rises under them (`wakanda/sand.js`, `.cover.gone`).
  - *New files:* `themes/ward.js` and six painters, `tune.js`, `mystic/skin/burn.js`, `wakanda/sand.js`. *Checks:* `ct99` (locks and unlocking), `ct100` (the extra layer, boxes that open by themselves), `ct91` and `ct97` brought up to date.
  - *Theirs to decide:* whether a finished character's pill pops up. Now only when it's finished in its own box; elsewhere it's filed quietly.
- **LIVE (main `9082fc3`, 1 January 2027, on their "Push when ready"): the timeline page: "Hide should hide, and reveal should reveal", its key, and what's crossed out.** Folded, nothing at all stands under Reveal: the branches go too, wherever you are on the line (they used to carry on down regardless, and with Loki S1 watched out of turn they started from nothing: "That doesn't make sense, does it?").
  - **Turned down first:** Loki S1 kept in sight under the button for the branches to grow out of ("quite the opposite of what I wanted ... Why did you add one more thing that is revealed when it should be hidden?"). Don't bring it back, and don't keep the branches out "because they're extras": that was a note in the code, not the owner's words.
  - *How (`brShown`):* the branches are on the page only when Loki S1 isn't folded away. Reveal and Hide draw every line (`tlDraw`), and the button stays where it was on the screen. A focus on a branch goes when it's folded away; a pruned one stays pruned; the percentage still counts all of it. `tlRowOut` lets the line down for a way to a title that's folded away (Jump to, the multiverse pill).
  - **The key to the timelines is one line, always there.** It had gone from before Loki S1 on 28 December 2026 without being asked for: "by removing that, you remove the key for the sacred timeline that was there when it was the only timeline, which I used to hold and select to watch all", and "when Loki is checked off ... everything shifts up and down". The old way (the others' places kept, unseen) was "a weird amount of blank space ... do something proper, so that it works before and after". Now: "Sacred Timeline" alone, or all five on that same line by short names (`KEY_N`, sized to the phone's width in each theme). The line is as tall either way, so nothing under it moves.
  - *Mystic Arts:* the dates stand to the left of the line up to Loki S1 and under the titles from there on (`li.lone`), branches or not; checking Loki S1 used to change every row's height.
  - **Watched is crossed out the same way in every theme:** the title, its date and its timeline; in a box the title and its year. "If a theme crosses out a title and its subtitles ... it needs to be crossed out in every theme." HYDRA and Fantastic Four did all of it, S.H.I.E.L.D. and Mystic Arts the title alone, the TVA and Wakanda nothing. It's one rule in `index.html` (`text-decoration-line ... !important`); a theme may colour the line, not take it away. Wakanda's sheet is made from the TVA's by `port.py`, so what's wrong in one is in the other.
  - "The timeline branches here" under Loki S1 is gone ("kind of useless, I'll be honest with you"). Its twin, "Every timeline converges" under Doomsday, went with it ("Yes, remove that one too").
  - *Check:* `ct98` in every theme: Hide and Reveal in both orders, the key held, nothing above Loki S1 moving, what's crossed out. Run with what covers the timeline, not the full suite: see `ONLY` in its commit.
- **LIVE (main `9d49906`, 1 January 2027, on their "Great push"): a chapter's name in the Log.** Run through the 29 tests that cover it, not the full suite ("You're running another full test just for that? ... Is a full test one required?": **a small change gets only the tests that cover it**, `ONLY=` in `tools/suite.sh`). Their words: "if I choose to watch the thing just by character or just by timeline, in the log, the chapter name will always be redacted"; "If someone watches Strictly Sacred Timeline and they go in the logs, then everything is still just marked classified even though they watched everything, which is kind of stupid".
  - *The rule (`slNamed`, `slMet`):* a chapter's name shows once it's opened on Story, or once its titles are watched in any list, in any order; then it stays (`state.named`). The Log, Paths, the Personal log, the reports and the Agent File all go by it. A scene after the credits doesn't hold a name back (Black Widow's kept Infinity War's until title 99; release order has none of them, so two chapters were never named).
  - *The Agent File* files a chapter as Complete once all of it is watched, opened or not. Chapters finished before this are filed quietly (`state.achShut`).
  - ***The chapter page doesn't change (until the draft of 2 January 2027, above: a finished chapter opens by itself):*** "I'm not sure about like auto unlocking, right? Not on the chapter page". A box stays shut, in its turn, and counts there once it's opened (`isDone`, `available`). "Keep it locked" (29 December 2026) was about the box; the name had been hidden with it.
  - *Along the Sacred Timeline the names come at titles* 14, 22, 28, 42, 49, 54, 100, 121, 142, 144, 149. *Check:* `ct97` (it prints them), and `ct91` part 2 for the chapter page.
- **LIVE since 1 January 2027, later (main `9c82856`, on their "push it once the tests pass"): every theme's own background, and how boxes open.** The live files were compared with the tested build and are the same (33 files). Full suite: 105 lines, 2 failed, both only while the machine was busy and both passing by themselves on the same build (`ct79` Quantum Realm; `ct44`, which gave a line that now folds away 0.4 s to do it: it waits for it now). Everything down to the next LIVE entry went out with it. Where this differs from what's said below about S.H.I.E.L.D.'s History ("the globe alone"), this is the later word.
  - *Their words, in order:* "the other themes timeline page are kind of subpar ... it's just a beige background. Hydra is just red ... I think that page for each theme can be improved slightly ... in their own language. I think Mystic too" · "No, if the answer to Mystic is to have an apple, I hate it ... But the background parchment writing, that's a really good idea. It just adds texture, and that's all I really need ... unless you tell me that the apple is like an egg that pops in and out, and it can be activated and then is removed ... But not if it's a forever element like the globe ... I need something to make it just not a plain single color." · "Even maybe shield. We should remove the globe and just have background texture elements. Like a holographic app texture element. Hydra is that city spy element. Mystic is the parchment. Moons and runes ... The background element needs to fit whatever it is that they're holding" · "it doesn't just have to be stuck to the left-hand side ... It just needs to read cleanly, so don't overpack it" · of the TVA's branches: "I hate it. It's messy ... I like what you had as the time loom or whatever at the beginning ... Just have data pad, TVA data pad texture, not timeline branching". · Then, from the test app: "TVA is pretty weak. The loom doesn't look great, and like the random just pasted on JPEGs aren't super great. Mystic Arts is good, it's fine ... The left-hand side symbols that are a little bit more in the foreground are distracting, and that applies to all themes. Hydra is so looks too much. It's hard to read ... way too many pings ... way too zoomed in ... Shield, none of these little symbols quite make a lot of sense ... I like the background elements ... It seems to be like two different things scrolling ... instead of a single item ... I think subtlety is key." · "Does it have to be 2 separate elements? Can't it just be what it was?" · Of the next draft, as it was being made: "Hydra looks fine. Fantastic Four looks good. But yeah, the Wakanda tree isn't super great because it doesn't fit with the background."
  - *The engine:* `mockup-data/themes/lines/scene.js` (`TLSCENE`). The texture is **the page's own background**: `#tlScene` lies at the top of the page, as long as the page is, and carries one length of texture that repeats down it. It's drawn once for a theme at a width, and nothing of it runs or is drawn again on a scroll. (The first take was a fixed canvas drawn again at every scroll, which trailed the finger on a phone: that's what "two different things scrolling" was. Don't go back to it.) `add(theme, { tall, need, paint, head })`: `paint` draws one length, and whatever crosses its top or bottom must come in again at the other end (`loop()`); `head` is a picture that belongs at the top of the line only.
  - *Its width is the page's, never the window's* (`documentElement.clientWidth`, and `right:0` rather than a width): with a width of its own it held the page open at 892px after the phone was turned on its side and back.
  - *What's on each:* **S.H.I.E.L.D.** the lattice of points and crosses, wide fine rings, the Atlas's coasts in points; no symbols, no globe (its files still stand in `history/`, in no build; `history/built.js`, which checked it, is gone). **The TVA** a TemPad's glass: a field of amber dots with fine strands of time running down through it, after their own monitors; no loom, no icons, no branches. **HYDRA** Manhattan from very high up, dark, nothing marked on it (`lines/make/city.py`). **Mystic Arts** the same drawings, runes and moons, all at one faintness, on parchment that scrolls with them. **Fantastic Four** the plotting board of the Baxter Building's console, 1964: squared paper, orbits, worlds, all faint. **Wakanda** the Ancestral Plane, its tree and panther at the top, drawn into the page's own sky from edge to edge, and that sky on down the whole line (`lines/make/sky.py`).
  - *The apple is an egg, in Mystic Arts only:* hold one of the drawings at the side for 0.65 s; it lights green, the apple is eaten, rots and comes back whole, and all of it goes after 7 s (a tap or a scroll ends it sooner). It isn't in `EGGS` or `EGG_AT`: ask the owner whether it counts with the 73.
  - **Next round (1 January 2027, evening), also draft: one ground per theme on every page, and opened pages in the look of their own box.**
    - *Their words:* "In Hydra, the character and chapter page background isn't the same as the rest of the app with like the red dots. Can you make all of that consistent? ... I want the Fantastic Four timeline background with the planets and the sketches and things like that to be the background over the entire app for that theme ... Same thing with Mystic, the runes and things like that over the entire app ... have it also appear in the middle or the right-hand side ... I don't know if I want the shield timeline background to be over the entire app. I think that'll be distracting ... Wakanda, I think, definitely the timeline separate ... TVA is good. The timeline background isn't my favorite ... But I don't know if it's bad per se." Then: **"The character and story pages of these themes need to be in the theme of their preview boxes. So I'm looking at Mystic right now. And I don't want, for example, the Avengers Disassembled story page to be in that regular theme." "Now granted, TVA and Hydra doesn't have specific character and story themes per se, so that's fine."** And of Mystic's Falcon box: "Why are the falcon feathers different colors in mystic blue And white. It should be blue for both sides" (both are blue; `mystic/spells/spells3.js`).
    - *Grounds:* `skyall` in `lines/scene.js` puts a theme's timeline texture on every page (Mystic Arts, Fantastic Four). S.H.I.E.L.D., HYDRA, Wakanda and the TVA keep the timeline's for the timeline; their other pages are all the same one.
    - *Opened boxes and their logs (`#panel`, `#dossier`):* **Mystic Arts** `mystic/skin/boxes.js` and `.css`: the page is the box's own dyed leaf (`MYINKS`), its picture across the top, its metal for ink; Avengers Disassembled is torn all the way down; someone not met yet is on the sealed box's dark leaf until their name comes (`.unmet`). **Wakanda** `wakanda/pages.js`: `WKPAGE(id)` gives each one's cloth (ground, inks, and a figure from its own picture, tone on tone); the rules are written by `page()` in `wakanda.js`. **Fantastic Four** `ff/ff.css` ("an open box and its log"): the page is the box's own tube screen, blue, green, grey or the board of bulbs (`face()` in `ff/ff.js` says which). S.H.I.E.L.D., HYDRA and the TVA weren't touched.
    - *Unread writing on a log* takes that page's own inks (`code` in each theme's js, `pale()` in `mystic/skin/quill.js`), and so does the line that plays when you first meet someone (`--bln`, set in `kit.js`).
    - *Eggs that copy the page:* `layer()` in `paint.js` now knows `repeat-x` and `repeat-y`, and `pageSheet` in `index.html` passes the repeat on.
    - *Found on the way:* in Mystic Arts the Falcon page's star (an egg) lay under the Close button where it couldn't be tapped. It's just below it now.
    - *Checked:* every word on all 49 opened pages against what's behind it in the three themes; 412x892, 360x740 and sideways; first meetings; logs; pages as the eggs paint them; then the test app under claude.ai's rules. *Not yet:* the suite, and a real phone.
  - **Then how a box opens and closes, 1 January 2027 (live).** Their words: "Mystic and Wakanda, I think the story in the character boxes, when I open them, it just pops open. There's no transition animation. On that note ... I don't like that the preview shifts, or that when it closes it pops back in after the animation. It's very strange. And also the animation should change based off of the theme. Not a whole lot, but slightly. I don't think Shield and Hydra necessarily need a lot of changes ... Fantastic Four may need changes unless it doesn't look like a screen turning on. But like Mystic and Wakanda could use a little bit of work, and TVA maybe a little bit of Time Door style to it, Fantastic Four Monitor style to it, Hydra and Shield, you know, that blue and red holographic style to it", then "Maybe not sling ring but spell magic or spell book".
    - *What was wrong:* Mystic's and Wakanda's pages had lost the animation to a color fade of mine in the same draft. Everywhere, the box was swapped for a blank piece of its page as it opened, and the real one was only put back when it had closed.
    - *Now (`BOXGO` in `index.html`):* the box never moves and is never swapped. Its page comes up over it and is gone again before the box is needed, so nothing changes at the end. Each theme's own way is `BOXGO.ways[theme]`, in its own file: S.H.I.E.L.D. and HYDRA a pane of blue or red light with lit corners; TVA a Time Door's amber slab (`tva/film.js`); Fantastic Four a set switched on and off, a line across the box's glass that opens into the picture (`ff/ff.js`); Mystic Arts a spell in the order the Ancient One's is drawn, two squares, the circle and its runes, the lines between, with the page inside it (`mystic/skin/boxes.js`); Wakanda woven out in strips (`wakanda/wakanda.js`). Battleworld's regions keep their own.
    - *Mended on the way:* S.H.I.E.L.D.'s "Complete" stamp came up on a finished Fantastic Four box once its page was closed (that one is live too).
    - *Checked:* each theme a frame at a time, chapters and characters, upright and sideways; real taps, where the box is the same to the pixel after; shut while opening, another opened while one shuts, back, a box half off the screen, a title checked inside, first meetings, motion off, Battleworld; the tests that cover boxes. `themes/check/box.js` films one, `boxtap.js` taps one. *Not yet:* the whole suite, and a real phone.
  - **Then steadier openings, and headers behind the words, 1 January 2027 (live).** "Sometimes the opening animations bug and spazz in every theme. Also some themes, because of the header, push everything down, so not everything is aligned at the top, which I don't really like. If possible, the headers can be made into background element so that the top content can go back to the top."
    - *"Opening animations" was read as both:* a box opening, and the app's own start (they'd used the same words of the start on 28 December 2026). Both had a fault.
    - *A box opening (`BOXGO`):* a late frame made it leap, up to a quarter of the way; counting what's new (`newDots`) and the texture landed in the middle of it; the hole in the page's mask was put on and taken off as it ran. Now the page is put together and drawn first, too faint to see (`warm`), and only then moves; no frame moves it more than 34 ms on; no mask at all (`all(k)`, how solid the page is, in place of `hole(k)`); anything else waits for `BOXGO.calm(f)`. Fantastic Four's pages were drawn again whole for every frame: the last layer of their background lacked `local`, so the page wasn't a sheet of its own (this was also why they scrolled at half speed), and their fine lines were svg (now pictures).
    - *The app's start, every theme but S.H.I.E.L.D.:* only the very first start had the fix. `gateClock` now moves on by what the last few frames took, so one long one never makes it leap and a phone that's slow all along still keeps real time (ct86 holds it to that). A theme's start waits until its texture is there (`TLSCENE.ready`) and its opening has been drawn twice out of sight (`rehearse` in `switch.js`); the eggs' pictures are unpacked after it, a few at a time (`SKINFX.paint.soon`). It costs about a quarter to half a second more of dark in Fantastic Four and Mystic Arts, nothing in the others.
    - *Headers:* every name now starts within a few px of the top, in every theme, pages and logs. Fantastic Four's screen is behind the words (`--ah` its height, `--fx` how far along the picture its subject stands, set in `ff.js` `face()`, `--ax` where that goes on the page); the TVA's recording too, starting just under the Close button so it covers no emblem (`tva/film.js` `screen()`), without its two lines; Wakanda's name went from the foot of the cloth to its top, with the cloth's color under it, the band and what follows where they were; HYDRA has no gap under the name. Mystic Arts already was like this. First rows, Iron Man at 412x892: 187 to 206 in all, where Fantastic Four was at 310 and the TVA at 291.
    - *The eggs' painter* knows a background with faded edges now (`faded` in `paint.js`); their copies match the page.
    - **The rainbow line is gone**, on the Watcher and on Beyond the MCU (the same line), in every theme: "I don't like the multicolor line in Watcher, in Hydra, or in Wakanda, or in TVA, or in any theme for that matter". It was `accent` in `DATA`.
    - *Checked:* every chapter's and character's top in the four changed themes, logs, sideways, every word's contrast, Falcon's star and the two seals still under a finger, first meetings, the awkward taps, and boxes the same to the pixel after closing; the test app under claude.ai's rules. New: `themes/check/start.js` (how far the app's start moves from frame to frame on a slow phone), `tops.js` (the top of every page), `heights.js` (where each top starts). The 16 lines of the suite that cover starts, boxes and the Network: 15 ok; `ct78`'s Killmonger failed once while three other checks were running on the same machine, then the whole line passed twice and that part three times on its own. Those lines ran just before the last two small changes (the eggs' painter, and how dark Fantastic Four's far left is). *Not yet:* the whole suite, and a real phone.
  - **Then "It's not fixed", 1 January 2027, with a recording of their phone (live).** Mystic Arts, the Hulk box opened and shut three times, 120 frames a second, in the Claude app. What it showed, and my films here hadn't: every time it began to shut, all the words on the page were missing for 1 to 4 frames and a gray scroll bar flashed up; and the opening hitched for 25 to 33 ms as the words first came in.
    - *Why:* three things happened in the frame a box began to shut. The words became a sheet (layer) of their own, blank until drawn. `bodyFree()` put the page behind from pinned back to scrolled, 0 to where you were, which made its whole background again. And the page's background was drawn again for every frame, because the cut (`clip-path`) was on the page itself.
    - *Now:* the page behind is **held, not pinned** (`bodyLock`, `bodyFree` in `index.html`): it can't be scrolled, and its scroll is never touched; only an iPhone is still pinned (`PINNED`). `lockY` still says whether it's held. `#panel` stands in **`#panelW`, the window BOXGO cuts and fades**; the page inside is drawn once. `#panelW`, `#panel` and its `.pin` are sheets of their own all the time it's open, and nothing on them ever goes to exactly 0, or the phone lets go of what it had drawn. Square cuts aren't rounded any more, and the others (`BOXGO.poly`) are never bigger than the screen: a stencil has to be drawn again for every frame. The TVA's and HYDRA's frames round the screen are sheets of their own, or they were made again too. The TVA's old faint emblem no longer fades out behind its page.
    - *Drawing while it opens, before and now (software, 2x):* Mystic Arts 384 ms and 17, Fantastic Four 344 and 14, HYDRA 133 and 0, Wakanda 120 and 43.
    - **To check any change to how a page opens, run both of these; a film made here can't show it, because this browser waits until everything is drawn:** `themes/check/sheets.js ROOT theme [id]` (as it starts to shut, only `#boxGo` and the cut may be made, and "the page behind jumped: no") and `themes/check/late.js ROOT theme [id]` (what's drawn while it moves: nothing but the cut; `WHY=1` says what set it off, `CSS=` tries something).
    - Battleworld's own way of opening a region (`.bwreg`) still cuts the page itself.
  - **Then ticking a title, and Mystic Arts' circles, 1 January 2027 (live).** Their words: "I think this only happens in Mystic because of like the spell thing that happens in the background, which, by the way, how is that going to be adapted when boxes get more and more and more movies? ... Maybe it's not a circle within a circle per movie. Maybe it's something that's consistent, and it's just the amount of that thing that is drawn per entry ... Anyways, because of all of those moving pieces, checking and unchecking ... a entry in a box, is kind of jumpy and spazzy a little bit. I didn't check it in other themes." And: **"you know that I use this on my phone, and this is like a phone app, so it should be built as such."**
    - *The circle (`mystic/skin/skin.js`, `figOf`, `amount`):* one drawing per box, its shape from `MY.SP[id]`, never from how many titles there are. It's a single long line (rings, runes, ticks, star, petals, middle), and what's inked is the watched titles' share of it; the rest shows faint. The frame round it comes only when the box is complete. Adding films changes how much each one draws and nothing else (ct94 adds 40 and compares the picture). A pen draws and takes back with one movement that can be turned round at any moment (`go`), and only the small patch under the pen is painted in a frame.
    - *It was jumpy in every theme, not only Mystic:* the whole list was made again at each tap (5 or 6 rows); the "Rate it" strip pushed everything below it down 30 px in one frame; and the dock's dots and the hidden Network were worked out again in the middle of it.
    - *Now (`index.html`):* `panelRows` keeps every row that stays, and only slides in or out the one that comes or goes. `evenly` is the movement (not `glide`, which scrolls a log: a second function of that name broke it for an hour, and `tests/check.js` now looks for two with one name): it goes on by what each frame took, 20 ms at most, so a late frame never makes a leap; use it for anything whose height changes. `BOXGO.hush(ms)` holds what's out of sight until the page is still, and the Network asks `astir()` before it does any of its own work.
    - *No `:has()` in a theme's styles that looks into `#panel` from above:* one in Fantastic Four and one in Mystic Arts made a phone look at the whole app again for every row that came or went. An egg's picture behind the words is `#panel[data-cv]` now (set in `kit.js`).
    - **Measure at a phone's speed.** `themes/check/tick.js ROOT theme [id] [times slower = 4]`. Before: 5 or 6 rows made again, leaps of 29 to 30 px. Now, in all six themes: none, 8 px at most, a tap answered in 12 to 31 ms.
    - *Also:* "Rate it" on an opened page in Mystic Arts is in the page's own ink; it was dark red on dark green.
  - **Then a way out of the indexes, the TVA's dock, pages that slid sideways, and a slower spell, 1 January 2027 (live).** Their words: "It doesn't look like field reports and the themes, and I'm not sure about the other indexes, have a close button, so I don't know how to exit it. Also, the dock of TVA, when I open a box, kind of bugs out. I think the wood part disappears and some other corner appears ... The field report for TVA, you can kind of scroll left and right for some reason ... The magic that is built when you check off an item in Mystic should keep the emblem dimmed, or at the very least, the last check should be what lights the emblem and then activates the whole spell ... the drawing of the magic is way too quick as well. It needs to be intentional and magical."
    - *Close:* none of the four indexes (Field Reports, the Compound, the Raft, the Collector) had one, in any theme. It's `#collBack` in the title's row, in each theme's own look. In an opened record it goes back to the list, on the list it shuts the index. The name keeps to one line (`ixFit`). On its side the line of counts stops before it. **A page that opens over another needs its own Close, in every theme.**
    - *TVA's dock:* the frame round the screen (`#tpf`) jumped in front of everything the moment a box opened, over the wood and the keys. Each box has its own frame now (`#tpg`, in `#panelW`), cut and faded with it; the screen's stays where it was. A Log opened from a box uses the screen's.
    - *Sideways:* the TVA's reports by 2 px (a button), Wakanda's indexes by 2 px (the picture), Mystic's reports by up to 462 px (a long cast that couldn't wrap). All mended, and the index can't be pushed sideways at all.
    - *The spell (`mystic/skin/skin.js`):* the emblem is at `DIMMED` until the box is complete. A title is drawn in 1.5 to 5 s by a steady hand (`PACE`): a glowing tip, sparks, and a line that cools behind it, on a canvas of its own (`.mypen`) that's there only while it draws. The last title is drawn, then lights the emblem (`alight`), the light goes out along every line, the frame comes, the circle comes forward, and sinks back. Unticking turns it round wherever it is. With motion off it's simply there.
    - *Checks:* `tests/ct95.js` (Close by finger, upright and on its side; nothing slides; the dock to the pixel; the emblem's order); `themes/check/side.js ROOT theme` and `dkd.js ROOT OUT theme`. `ct79 web` waited a fixed 0.9 s for a box to shut and failed on a busy machine: it takes 0.5 s on a quiet one, webs or not, and the test now waits for it.
  - *Looked at so far:* all six at 412x892 and sideways, Wakanda at 360x740; `lines/check/stick.js` (texture and page together at 40 scrolls, nothing drawn), `rot.js` (on its side and back), `tile.js` (the join between two lengths); the apple held with motion on and off; then in the test app under claude.ai's rules Release Order, every tab, the Log and back, and themes picked from the list. *Still to do after approval:* eggs that copy the page (`sheet.js`), then the suite.
  - **Then the skips, 1 January 2027, and a yes to push ("push it once the tests pass").** Their words: "There are few skips and jump in nystic iron man when I close the page after I deselect and reselext a title and switching between themes and opening field report in shield. I wonder if these will be fine in the main app if pushed." Then, of the first: **"Does that hold in every character and chapter page as well? Because I don't have to point out every character and every chapter page individually, right?"** So a fault named on one page is checked on all of its kind, in every theme, before it's called fixed (`themes/check/every.js ROOT theme [from to]`).
    - *Closing after a tick, every theme:* the "Rate it" stars under the title folded away as the page began to shut and slid the rows up (`closePanel` calls `blStop()` and forgets them now; they go with the page). In Mystic Arts the box outside had its gold repainted 0.38 s after Close, in the middle of the spell: now through `BOXGO.calm`, once the page is gone; and a whole spell that's playing is paused while the page opens or shuts (`me.held`).
    - *Opening a report (and the other indexes):* `earthOfFile` counted every Earth at each call, over a thousand times. Counted once (`earthN`). At a slow phone's speed: 1.2 s, now 0.1.
    - *Changing theme:* three things landed on the animation. All of the new theme's small pictures were unpacked at once (`paint.soon()` now takes turns of 4 ms); a theme with its texture on every page painted it after it was on (`TLSCENE.ready(k)` is waited for before, and the list of themes gets each one ready while you look at it); and the Network, loading again out of sight, had its whole room worked out only to learn who shares a bubble (`netMerged()`), and its picker of titles counted everybody again at every comparison (`stepN`).
    - *A character opened for the first time with everything watched:* "the quote plays, dims, and then the checked off list appears. There's skips and bugs there" ("It could happen also in other themes, I don't know": it did, in all six, the code is the app's). The line started 0.38 s after the tap, with the page still on its way; now it waits for the page (`BOXGO.on`). Each row was cut in by a moving edge, which a phone draws again for every row and every frame, a hundred rows at once in the Incursions; now the rows on the screen are drawn first, then only moved and lit, and the rest is simply there (`listLet`). In Mystic Arts the leaf every page is made of was dyed during the first opening of the day; now ahead of time (`leaves()`), and a circle is drawn once its page is up.
    - *Nothing in a page moves while it's on its way in or out:* `evenly()` holds still while `BOXGO.on`.
    - *Fantastic Four's open pages* drew ten times slower than any other theme's (gradients as tall as the page, drawn whole again whenever its length changed). They're tiles of a fixed size now; they look the same. **A ground with `local` takes sizes in px, never the page's own height.**
    - *Checking and unchecking a show:* "There are still skips that happen, but I think they happen on the shows because of the episode button", "Not when I press the episode button, but when I check and uncheck the title as a whole". They were right. The line "9 episodes" under a title was put in and taken out at once, so every row below jumped 20 px: it opens and closes its space now, in step with the stars (`epChipSync`). Two more of the same kind turned up with it, for films too: **the Complete button** went at once and made the page 75 px shorter under your finger (it goes dark now and its place stays), and **on the timeline page** the line at the top ("Up next", or all of it watched) changes height, which moved the whole page by 5 to 15 px, and by 73 px with the list half watched; near the end, the titles folding away left the page too short, and it slid by up to 190 px. `tlStay` keeps the tapped title where it is on the screen (it puts room at the page's foot for a moment, `#tlRoom`, and keeps only what's needed). **Anything that comes or goes with a check opens or closes its own space, never at once.** Checking one title after another, the stars under the last one now close at the pace the new ones open (`rcGo(c, swap)`), so the rows below both stay still; they dipped 16 px and came back.
    - *Fantastic Four's unread logs are recordings:* "the encrypted code for the logs for Fantastic 4, I don't think match the theme ... Maybe alien language, because that's what they do in First Steps", then "like when I talk, the lines that go up and down because of volume and voice". They were punched tape (columns of dots, and the TVA's idea too). Now each line is a strip of sound, as the Zenn-La transmissions Johnny works out are in the film (they're only ever heard there; the one thing written is his own notes): bars tall where the letters are loud, jumping as it plays, and settling into the words (`ff/ff.js`, `code`).
    - *Fantastic Four's Logbook:* "for me, I just see a blue square and nothing else". A chapter that's still shut had a switched-off screen beside it, which said nothing; it shows a still recording now, its own for each chapter (`VOICE(k)` in `ff/ff.js`). **The sound bars themselves play inside a chapter, in an entry not read yet (red dot).**
    - *The label in the Log:* "It's not just chapter 4, right? It wraps because of the rating." It did, in every rated chapter: Fantastic Four at any width, S.H.I.E.L.D., HYDRA and the TVA at 360. One line everywhere now. In Wakanda the count and the stars were printed on top of each other.
    - *Each theme's own word:* "Classified is not the appropriate word for other themes as well." S.H.I.E.L.D. Classified, HYDRA Encrypted, Mystic Arts Secrets, Wakanda Sealed, TVA Redacted, Fantastic Four Uncharted. It's in each theme's word list (`say`, `SAY`), on the covers, and in the Network's chart, where it's drawn (`hid` in `kit.js` and `tva/net.js`, `said` in Mystic's `net.js`). **The app itself still says `[ Classified ]` and compares with it: a theme changes what's shown, never that.** Any new place that says it has to go through `say1` or a wrapped drawing function.
    - *The Network's chart of stories:* the names had S.H.I.E.L.D.'s dark edge round them, which the other themes turned pale, so they were hard to read. The edge is the page's own ground now (`HUES.bg`).
    - *Check:* `themes/check/words.js ROOT theme ...` (suite: `ct96`): the word, on every page, in the picker, the messages, the Network and what's read aloud, and the Log's rows at 412 and 360.
    - *To measure:* `themes/check/late.js` and `sheets.js` take `ALL=1` (everything watched) and `TICK=ms` (untick and retick before shutting). `ct95` fails if a row moves while a page shuts, if a report counts the Earths again, or if the Network has to be laid out to say who shares a bubble.
  - **It's in the test app** since 1 January 2027, now version `1798846199-366c`, opening on Mystic Arts: https://claude.ai/artifact/JivRP17UagBNHofFxWxRPV. The owner asked "Where's the test build so I can actually see these?" when only pictures were sent: **put a draft in the test app as it's shown, and give the link.**
- **LIVE since 1 January 2027 (main `fe776ec`; the owner: "I don't like it just do the globe alone and push everything", "push it once the tests pass"): five things, and a fault found on the way.** The live files were compared with the tested build and are the same.
  - *Tests:* the full suite, 98 lines, 2 failed. Both were a long press that started nothing, and it was the app: the Network loads out of sight once, soon after the start, and holds the page for most of a second here; a press that began just then and ended before it was over was lost (main had it too, by luck of timing the test passed there). Now a press counts by how long the finger was down: `after()` and `due` on the Atlas's map, and `cxHold` (News, the Tesseract), in `index.html`. Then, on the new build, the 45 lines that cover maps, holds and Comms and the general checks: 0 failed; `history/built.js` all ok. The holds in the character boxes, the timeline button and Paths still go by the clock alone.
  - **1. The top of every page is flush with the top of the phone, in every theme.** "the top of the app is always below the camera, so there's a lot of wasted negative space, and I don't like that. It should be flush with the top of the phone."
    - *How:* `--st` (was the camera strip's height, now 0) is what every page's top counts from; `--cam` is the strip's real height. `html.cam` is on when the strip is over 20px and the phone is upright. The app's title goes on two lines and a box's title starts beside the camera and goes on under it in whole words (`camTitle`, `camTitles`, `.bycam` in `index.html`): called from `pinTop()`, at the end of `renderPanel`, once more on the next frame, and by the TVA before it measures its picture band (`tva/film.js` `screen()`). Each theme has its own `html.cam` lines (title sizes; Wakanda's 7px top).
    - *What still keeps clear of the camera:* chips that stick while you scroll, full-screen viewers' buttons, the egg's REC line.
    - *To check:* `SAT=37`, and `node themes/check/under.js ROOT theme` (nothing to read or tap is under the camera on any page, all 16 boxes, profiles, records). Camera hole on their phone: about 21px across, middle at 206, 18.5.
  - **2. S.H.I.E.L.D.'s History.** First: "It's like a page on top of a page" (it still wore the frame it had before every page got one: its second emblem, edge, rails, lights, top strip and ruled glass went; the page's own are used, so changing tab moves nothing). Their answer: "History looks right i think. The top holographic should move slightly up and the world and radar at the moment mustn't touch. Is a radar the best use for the below one? Isn't there more unique fun in theme?"
    - The hologram is higher, and the thing at the bottom is well clear of the Earth. The radar only said again where the Earth already points. Then a tilted map of the place: "A tilted map table when we already have a world? I don't understand what you mean." **No second map there.** Then a small glass pad that played what happened: "I dont like the bottom hologram still". Then, of the turning object or flat map above it: "without a bottom hologram the top one looks useless you know". I took that as "take the top off too" and did; their answer: **"I mean i guess unless we can find something fun to fill the top and bottom. I didnt ask you to cut those"**. (A remark that something looks useless isn't a request to remove it.)
    - Then a pair was built for above and below: the thing from the film turning on top (nine of them) and everyone who was there, by their marks, in a ring of light underneath, acting the film out. **"I don't like it just do the globe alone and push everything". Settled: the Earth is the one hologram on the page, and nothing goes above or below it again.** It's larger and stands in the middle of the column (`R`, `cx`, `G.mid`, `G.lead` in `history/globe.js`), and the dial's year is read a little below the title's line (`LOW` in `history/screen.js`). The turning objects are in git only (`history/models.js`, up to `55dec7c`).
    - "why is the recording so choppy": that was the recording, made live on a machine with no graphics chip, and not the app (about 2ms of work a frame, 95% under 7ms, of the 16 there are). **Never record a moving page live for them: film it a frame at a time** (`themes/history/film.js`, `PART=k/n` in parallel; eggs with `tools/clip.sh`).
  - **3. The Atlas.** "I don't like the lines that connect the dots" (S.H.I.E.L.D.: gone). "when a new dot comes in, the shade that it lands on is already visible" (a place's glow is now only ever as bright as its dot is there, `lit()` in `screen/atlas.js`, `atlCome` elsewhere). "In every theme ... that dot on the map should be highlighted a slightly different color" (`--pick`, with a rim in `--prim`, in each theme's css: amber in S.H.I.E.L.D., yellow HYDRA, red Fantastic Four and TVA, blue Mystic Arts, gold Wakanda).
    - **S.H.I.E.L.D.'s maps are a hologram standing in the page.** "Atlas map looks like a blue print and not a holographic map that is part of the app". It had a filled blue panel, a ruled grid, rulers down the side and a frame round it: all gone. The page shows through; the land is thick glass with a lit coast, made of the same stuff as History's Earth, which they like; each place stands a thin beam; the picture fades away at its edges; and a bright strip along the foot throws it, in each map's own colour (`--h` in `screen/atlas.css`). Same for the cities, Cosmos, Dimensions, Multiverse and Incursions.
    - Their answer: "Atlas looks good." And: **"Remove the continuous scan line from the app i think it plays in shield and hydra".** Three were running and all are gone: the band down every S.H.I.E.L.D. page (`scBack b`), the bar over HYDRA's Soldier file, and a faint one on the new Atlas maps. None in the other themes. **No scan line may run on a loop, in any theme**; ones that play once (loading, letting a file open) are fine. `node themes/check/loops.js ROOT shield,hydra` lists everything that keeps moving on every page.
  - **4. The Network's card** ("when I tap on their card to bring it up, it bugs a little bit"): its glass edge was drawn over by its own contents and changed as it grew, and it slid up under the title's shelf. One border now, and it stops under the shelf. Found with it: S.H.I.E.L.D.'s Network styles had leaked into every other theme's Network once it had been worn; `bare()` in `screen/glass.js` takes them off.
  - **5. I'm the Mandarin, one still picture of him, and then the stage it was shot on.** "update it to a still image of the mandarin ... grainy video tape hostage video style thing and then the cut to natural light trevor but the image never changes". Of the lines after the cut: "It doesn't look convincing ... just do like the, the director cut black stick thing". Of the next one, which cut to the same picture relit by hand: "Mandarin egg is pretty weak". **Of this one: "Mandarin looks good".**
    - *Now:* a worn tape, close on him, three lines (the second jumps in on the glasses). Cut: the tape drops and the same picture, in the same place, is clean on a screen close to. The sticks snap. We walk back, and it's a shot on a monitor on a stage: green cloth, lights, a boom, a camera, his green cans on top of the monitor, and the chair in front says TREVOR. It holds, and burns away from the finger. Nobody speaks after the cut.
    - *The picture is never altered.* It's the owner's, sent by them with "I got their permission to use the picture"; `mandarin/pack.py` only crops it, clear of the clip's logo they asked to lose. Don't relight, repaint or animate his face: it was tried, it looked it, and it's a real man's face.
    - *The stage* is modelled and rendered in Blender, `mandarin/set.py` (pip's `bpy`; no people in it), in layers, so the walk back has real depth: `back`, `boom`, `mon`, `chair`, with `slate` and `stick`. `pack.py` cuts them down and prints `AT`, where each one lies, which goes in the player in `index.html`. `split.py` puts them on main as `mand-*.webp`, sent for once Comms has been opened, and `sw.js` keeps them. Not Canva, no drawn or made-up man ("That's not him, though, and I didn't ask for you to use Canva").
    - Flashing: 11.3% of the screen at most (the limit is 25%), no red. Seen at 412, 360, sideways and 1280.
  - *Seen, not touched:* on Mystic Arts' connection card "On screen together" is very pale on the parchment (it was before).

- **DRAFTS WITH THE OWNER (31 December 2026): two takes on a Scarlet Witch theme, not answered yet, and how S.H.I.E.L.D.'s History page came to be (answered; what it led to is the next entry).**
  - *Their words:* "drop the magic. And what I meant about the Westview one is that Atlas eggs used to and kind of somewhat still have a language about them, which is they live in the Atlas and they're holographic. And this one is cut to a scene ... Unless there's nothing else, drop those 2 eggs, I think, and then draft up 1 page in what would be a Scarlet Witch theme. I'm not saying Westview theme, I'm not saying like TV theme, right? But don't ignore those. I'm saying Scarlet Witch, magic, chaos magic, red magic, reality bending powers, Wanda Maximoff, Scarlet Witch." Then: "maie sure it isnt just chaps magic from when she was bad in murliverse if madness. This is supposed ti be the entire character. She also has a quick but nice looking fight scene flash back in doomsday"; "maie sure it isnt just RED or else it'll clash with hydra"; "Snowstorm? Why ? Is that wanda themed?" (dropped).
  - *Scarlet Witch, take one:* `mockup-data/themes/wanda/` (Story > Chapters only). Her sky, seven things held in pieces, her crown for a dock. `film.js` films it, `shot.js` photographs it.
  - *Scarlet Witch, take two, beside the first and not instead of it:* `mockup-data/themes/wandatv/`. "a version where it is like a TV that turns on and then you step into it, like you're stepping into the hex ... with like the screen and stuff and the different decades, but her magic, her red magic and reality bending stuff and Scarlet Witch iconography is still spread throughout, with the Wanda Core mountain and the Darkhold". The opening is `open.js`.
    If either is liked: the title that opens it is theirs to choose; then the other pages, the doors and Deadpool's words, Network, Atlas and the rest of `themes/CHECKLIST.md`.
  - *S.H.I.E.L.D.'s History page:* `mockup-data/themes/history/`, a globe. **Take one is in the test app (with the spin they no longer want); take two was turned down; take three, the whole page as the holographic screen, is a draft with them.** "Because we moved away from the TVA screen, that history timeline tab looks very boring and bland. It's just a line on a blue background. It is the weakest of all of the themed history page, which is unfortunate because I really liked how it looked before".
    First shown in orange, as Fury's own screen in The Avengers (commit `9f3f5fa`). Their answer: "Doesn't it run counter to atlas? I mean I like and build it maybe but shouldnt it be blue ti match the theme of the app and how does it work for when the timeslines split? Any other ideas? I do like it i think. It is the most high tech of the pages compared to the rest which might be feel off."
    Two were shown then: the blue globe, and each title's emblem across the line from it. "Emblems is much worse and looks slapped together" (gone; it's in commit `187ff84`). "Globe fits rhe best right now. Remember, this is the first and default theme sk there shkuld be a reason for this page [...] if it's like a case file, a geolocation globe thing, that's fine, unless there's another idea." And: "I like when it stays where it is and then just changes colors based off of which multiverse it is, like you had in that other video" (so it never moves or shrinks at the split).
    *What it is now* (`globe.js`, `history.css`): S.H.I.E.L.D.'s record of what happened, when and where. A title's place is found when it's watched: tick one and the Earth turns to it, and stays on it until the page is moved by hand (`held`). The place is named with the Atlas's own words (`n`, `r`), under the globe while there's one line, across from the title after the split (`across`); `drop` keeps the pin clear of the name. No coordinates: the Atlas has none on show, and for places like Wakanda they'd be made up. `MAIN` says where a title mostly happens when the Atlas alone would pick wrong. Every timeline has an Earth in its line's colour. Built from Jayse Hansen's screen (pushing-pixels.org/?p=7447).
    *Take one, the globe alone:* "Okay, pretty much perfect, except for when you click a title, the spin to where it happens, like where the marker will be, is way too quick. It needs to be a little bit more like slow and natural." Slowed, built in (`split.py`, S.H.I.E.L.D. only; commit `ede6e14`) and in the test app (version `1798754023-1637`). **Not on main; no "push" for it yet, and no full suite run on it.** `built.js` checks it on a build.
    *Take two, turned down (its files are in commit `6213e49`):* "do another take on history for Shield, for it to be a little bit like, not mission reports per se, but it's a timeline of events as they're recorded. So yeah, the globe is good, but if you were a Shield agent and you're reviewing a timeline, it's not necessarily just a ping on a globe, right? There should be other graphics. Even on the globe that you used as reference in that frame, there was other information and other graphics in there that made it a little bit more interesting." The globe stays; over it, stuck to the top, what's on record for the title you're at (`record.js`, `record.css`, `models.js`), laid out as the pane on Fury's screen: the incident's class on a tab, its name and year, where, what else was recorded, who was involved, a line up from the marker, and on the right a turning object drawn from stills (five so far: shield, first arc reactor, Mjolnir, Helicarrier, Triskelion) or a map of the place (city, coast, or the Atlas's stars off Earth). All of it is what the app already has (`DC`, the Atlas); `NOTE` holds a line for the seven with neither. `FIRST` says which incident leads when the first listed isn't the one. A title with nothing on record leaves the one before it up; with nothing watched there's no pane. Clips sent: `history-record.mp4`, `history-record-split.mp4`.
    Their answer to take two: "No, I don't like the card just pasted on top. It looks exactly like that. It looks like it was pasted on top and not built for this thing. I was thinking more like the globe is its own thing, and then I was thinking there'd be also like lines and dials and the emblem and bips and bops. And maybe just texture to it, like in the frames when a holographic screen from S.H.I.E.L.D. is shown. It has texture, it has bits and bops and wobbles and gobbles, and it has all of that stuff. Not just a card pasted on top with text. Also, I don't really understand the spin thing. The spin is slow. I want the spin of a new title being checked off to be the same speed as when I just scroll down from one title to the next, if that makes sense."
    *The spin now:* one motion for scrolling and for ticking (`PACE` in `globe.js`: gathers, goes, settles, under a second). In the source; the test app still has the slow one.
    *Take three, a draft in no build* (`screen.js`, `screen.css`, over `globe.js` and `models.js`): the page is the glass. Nothing is in a box. The emblem in its ring at the top left with the year, the title's number and what kind of event it was; tabs with how many are on record in each timeline; rails down both sides (the right one is the whole list with where you are); a dial round the Earth with every title's year that turns as you scroll; loose orbits and broken rings; the event's name on a line joined to its place; a flat map, or the thing itself turning, above it; a round close-up of the place under it, with its real coordinates; the glass ruled with fine dark lines, a band going down it, small jumps. After the split the name goes across from its title and the map and the close-up go, as there's no room. Built beside the stills of Fury's screen (The Avengers) and the Agents of S.H.I.E.L.D. ones. Everything shown is from the app and only from titles on the page. Checked at 412, 360, sideways and 1280 wide; `film.js` films it (`PART=k/n` films a part, to run several at once).
    Their answer to take three: "I like the idea, but I think it's a little too good. It doesn't match the aesthetic of the rest of the app. Or like the rest of the theme, I mean. Nothing else has that border and that scan line and those bits and bops. Yeah, I don't know." And right after: "Or do we bring the rest of the app up to that level, since now we have themes?"
    **Two ways out were drafted; they picked 2 (the entry below this one).** *1, History comes down to the theme:* `history/event.js`, `event.css`: the globe as it was, and only parts the other pages have (the year as a page's title, the event and its place as a row of the Atlas, the Atlas's own map under it). *2, the theme comes up to History:* `themes/screen/story.js`, `story.css`, the Story page as part of the same glass (edge, emblem and title on a shelf, lit number, cut buttons, the dock as the lower rail, the list's place on the right rail). The boxes and every word stay as they are; the ruled lines are behind everything, never over text. Only Story is drawn, for phones held upright; Log, Atlas, Network, Comms, File, the opened boxes and sideways aren't. My advice to them was 2. ("What do you mean, calm, the fine button, stock, and headings?" they asked when I put it in words: show it, don't list it.)
    *When they pick:* 1: `event.css`, `event.js` go in `split.py` after globe.js. 2: `screen.css`, `models.js`, `screen.js`, then every other page in the same glass, one at a time, before anything is built in; at the top of History the emblem would be there twice (the page's and the screen's), so one goes. Either way the eggs that copy the page (`themes/sheet.js`) need it in them, then the suite and their "push".
- **LIVE (main `00fdee5`, 1 January 2027, on their "Push if all the tests pass"): THE START, AND EVERY PAGE'S TOP ON ONE GRID.** Their words, with two phone screenshots: "The top part of the app isnt aligned. The opening screens: the first one is a little too slow on the loading and the seal loading looks like water not holographic load. / The every day loading of the actual page is too quick and not textured enough and a sweep down not a loading- now whatever textural change would need to be applied to both / Build the loading screens".
  - *The load: the app's own original scan, back at their word.* Shown a level going up ("looks like water"), round points of light (`aa0f290`), then pixels (`df9a8cd`); of the pixels: "Eh not a fun of the pixel transition, I liked the original initialization scan". So both starts now come up the way `homeInit` always did the first one: each part's outline is drawn where it stands, a box types `> MOUNT CH-1` and its name, then one bright line runs down it and it's real, from the top down, outlines ahead of scans. The emblem is traced, its light comes up evenly with the download and the same scan passes over it; the scan takes it off the middle as the corner one's ring is drawn. Don't offer pixels, points or a filling level again.
  - *How* (`mockup-data/themes/screen/boot.js`, `rise(k, first, big)`): `part(elements, shapes, out, rev, code)` is outlined from `out` and scanned from `rev`, in `homeInit`'s own beats times `k` (.66 the first time, .56 after); `words` frames each line of letters (not the layout's boxes), `boxOf` a box with its cut corners; `veil` keeps what the scan hasn't reached out of sight (an inline clip-path, taken off by `bare`). History's head, screen and globe are one part with one scan across their own width; a box's "new" dot waits for its box. If the phone stalls, the loading waits for it (`late`).
  - *Times:* first start: 2.2 s to AWAITING AUTHORIZATION, 1.7 s of download, 1.8 s of the page coming up (`FAST`). Every other start: the page is finished 2.7 s after it opens. A press counts from the moment it asks (`gateSkin.ask`, used by `gateTap` in `index.html`).
  - *The other themes, measured the same way* (they asked "do all the themes have the same boot up time?"): Fantastic Four 2.5 s, Mystic Arts 2.5, TVA 2.7, Wakanda 3.3, HYDRA 3.5. Not changed; offered to bring Wakanda and HYDRA down to the others.
  - *Found on the way:* the Network got itself ready the second the gate lifted and froze the page for half a second in the middle of its loading. It waits for `window.padUp` now.
  - *In the app:* two lines in `index.html` (`gateFrame`, `bootFrame`, S.H.I.E.L.D. only; Battleworld and the other themes keep their own) and `screen/boot.js` in `split.py`.
  - *The grid:* on every page the emblem's ring starts 20px in, the shelf and every row end 20px in, the shelf is at the same height, and the first row under it at the same height (58 since the tops went flush, 1 January 2027). To see a page as their phone does: `SAT=37` with anything that uses `check/lib.js`'s `boot`. Also fixed: on a small phone held sideways the front page's title was cut off ("THE MARVEL CINEM"); that one is live now.
  - *Checked:* 412, 360, sideways 892 and 640, 1280; opening on Chapters, History, Characters; a tap to skip; in real time, no part goes away once it has started to come, no black frame. The full suite found two small faults, both fixed before the push: a press just after the start could be lost while the Network got itself ready out of sight (it now waits until nobody has touched the page for a moment), and an outline could be asked for with a negative corner. A third line (`ct78`'s Monaco) was the test's own: the map is a few pixels shorter since the S.H.I.E.L.D. redo, so it holds elsewhere now. On the fixed build: 98 lines, 97 passed and `ct78` failed with a second program running beside it; on its own, same build, it passes. The live files were compared with the build and are the same.
  - *What led here (kept so none of it comes back):* a start with a camera pulling back from a glass seal: "Absolutely Absolutely HATE the starting screens holy shit. It's supposed to be a boot up screen [...] a slam of the logo, which by the way looks tilted, doesn't even look centered [...] It just reads like a CGI scene that plays for whatever fucking reason." Then on the booting device: "The top left logo bugs in both" (it vanished and popped back) and "I dont like the blink after the loading to the front page".
  - *In the test app* everything is already watched, so only the everyday start plays there; the first start is in the clip.
- **LIVE too (main was at `728133b` then, 1 January 2027, on their "The shield theme can be pushed"): S.H.I.E.L.D. brought up to the level of the film screen, on every page.** They chose it over toning History down: "Yes bring the theme up".
  - ***"Pick your path" is cut, and S.H.I.E.L.D. stays the first theme.*** They first thought of a neutral start where you pick your theme, and settled it: "you can make the argument about all of them. So maybe not. Maybe let's stick with Shield is the default first one, and it's the Shield initialization screen. But yeah, maybe we cut the choose your watch order, since the orders now talk to one another." Don't offer a theme choice at the start again.
  - *Where it is:* `mockup-data/themes/screen/`. `glass.js`/`.css`: the frame every page shares (edge, rails, a ring with the page's sign and its title on a shelf, cut-corner tabs, search, chips, headings that run into a rail, the dock). `atlas.js`/`.css`: the Atlas, from the lit map in Agents of S.H.I.E.L.D. `pages.js`/`.css`: Log, Agent File, Comms and the four indexes (each keeps its own color; add a box by putting it on `--cix`, `--cut`, `--cutgold`...). `net.css`/`net.js`: the Network, which is a page in a frame (`HUES.on` draws the discs). `eggs.js`: the eggs' copies of a page (painted by `themes/paint.js`, which every theme now shares from the page itself). History's globe and screen are in `themes/history/`. `split.py` puts them all in (`GLASSCSS`, `GLASSJS`). The boxes, their order and every word stay as they are, and the opened boxes keep their own designs. The dock's picture in the list of themes: `themes/docks-shield.js`.
  - `GLASS`, `GLOBE` and `SKINFX` are consts, not on `window`: test with `typeof GLASS`.
  - Suite: 98 lines; what failed was two tests out of date and one real fault (the Network's circles were skipped when its page was still loading), all mended and run again, 0 failed. On the test app too.
- **LEVEL 7 IS A SCANNING WINDOW NOW (LIVE, main `7d74038`, 1 January 2027, on their "the level 7 scan with the new words is good. So that can be pushed").** "instead you swipe the card into the initialization screen. So it's not really a screen, it's actually like a scanning window, right? And then like it scans it once, twice, and then approves it or denies or whatever it is." The reader is S.H.I.E.L.D.'s in every theme, because the egg belongs to S.H.I.E.L.D.'s character box; the card is the theme's own, and so is the line when it lets you in (`L7SAY`).
  - Their answer to the clip: "That's all great. I don't like the purple line when it scans up. It should be the same line, like a scan down, scan up type of thing. And I don't like the words used for the other ones. I think I like Hydra, and I like Fantastic Four, but TVA, Mystic, and Wakanda, I don't like those words." Done: one light both ways; HYDRA "Security bypassed" and Fantastic Four "Visitor, Earth-828" stay; Mystic Arts "Mystic override", Wakanda "Diplomatic immunity", TVA "TVA jurisdiction" (approved). Turned down: "Lock not found", "Reader outdated", "Already opened".
  - Mended with it: the Mystic Arts card was see-through in the reader (that one is live), and the date ran into Files on the card held sideways.
  - Asked and not answered: should the metal ring on the Level 7 doors (`l7Ring`) match the official seal? Don't change it unasked.

- **LIVE (main `d824684`, 31 December 2026, on their "Great push"): the doors in every theme's own style and Deadpool's words per theme. The two for Scarlet Witch are out of the app and DROPPED for good (their words above); don't offer them again.** After seeing the clips: "In Wakanda, why is there a slide, like a circular slide? Can you replace that with like the DNA helix from the opening of Wakanda Forever? And then in Hail Hydra, the prison gate opens the wrong way. The lock's on the right hand side, and so it should slide left [done, both]. Everything else looks great. The Wanda magic one, I don't know. It's kind of weak. It's kind of boring. Westview is like really good, a little too good. So let's park both of those. Get the Deadpool ones out, and then revisit if we should continue with the two Wanda ones." What they asked before that, word for word:
  - "Actually ask the doors need to be in theme. This will be the big theme egg. So shield has shield blast bunker vault doors, mystic has magic barriers, sling rings, Wakanda has invisibility walls and other doors, so on and so on. Wanda build one and 2"
  - "The shield one why is it a paper bag? And why is it on a trunk? It shiuld be on some table and the camera goes up to it and then pans over and down onto the table the file opens and its the drawing . Mystic irs a spell book in the library / Hysra ks the same as shield but hydra / Wakanda it's a touch screen iPad lile device / Fanatic 4 its a file or a 60s screen as well"
  - "Also the the emblem in ths bunker is wrong. It shoudnt be a bunker it shoud be likr a situation room and it should use the shield emblem and long name"
  - "Deadpool egg the egg stays too long on the note. It's in front of a pedestal not on top? The pedestal moves to bring the note closer i dint like that. The exit is way too fast"
  - "Deadpool's line should be different based off the theme. It also reminded me that Deadpool's line should be different in his comms depending on the theme."
  - *The doors:* `mockup-data/doors/`. `engine.js` is the ride (three pictures of the last room: `room0` from the door, `room1` at the table, `room2` straight down; the way in between is made of `way1`/`way2` boxes), and `<theme>/show.js` is each theme's own doors, lines (`SAY`) and times (`END`, `OUT`). The pictures come from `<theme>.py` and `rooms.py` (S.H.I.E.L.D.'s and HYDRA's) through `kit3d.py` (Mitsuba; `q` after the output folder = quick), and live in `<theme>/art/`. `pack.py` packs them; `split.py` writes `doors.<hash>.js` (the ride) and `doors-<theme>.<hash>.js`; only the theme that's on is sent for.
    S.H.I.E.L.D.: blast door, lift doors, the vault, the eagle door, the situation room, a Level 10 file. HYDRA: its own, and a file. Mystic Arts: a ring burning in the page, window doors to the mountains, the folded city, the seal, the library, a spell book. Wakanda: the page falls away in triangles over the jungle, the dome, the lift, the panther wall, the lab, a tablet. TVA: time doors, the loom's gangway, a TemPad on a desk. Fantastic Four: the page burns through like film, the star hatch, the hall, the energy field, Reed's lab, a color television.
  - *Deadpool's messages:* `DP_BY` in `index.html` (two messages, five themes; S.H.I.E.L.D. keeps the first ones). What the ticker says is the message's own subject. Test `ct81 wade`.
  - **The two Wanda eggs are dropped** (her magic on your finger; Westview held in the Atlas). They were in commits up to `56407eb`; "Wanda's two parked" (`74a2b6d`) took them out of the app, and their folder (`mockup-data/wanda/`), tests and tools went on 31 December 2026. Git has them. WandaVision's own egg (the Hex and its decades) stays exactly as it is.
  - *Tools:* `mockup-data/doors/tools/` (they're written for a scratch folder `$S`: change the path at the top). `wfilm.js` films the doors in the real app at 30 a second on its own clock with a real finger, `run.sh` photographs a theme's doors at given seconds, `dpc.js` the messages, `fullt.sh`/`queue.sh` the full-size renders.
  - Not picked, and not to be offered again unless they bring it up: the toy helicopter, the rewind, the crown.
- **THE FIVE THEMES AND THE BARCODE'S NEW EGG ARE LIVE** (31 December 2026, main `ba0c6d3`). The owner, going to bed: "So overnight, finish all this up, then run, obviously, the test, and just ensure that these themes work as intended ... Run all of the checks. And then, if ready, push."
  - *What was checked before the push:* the full suite on the build with the themes in it (95; the two that failed were tests whose pretend server didn't know the doors file, mended and passing); **every egg's own test with each of the five themes on** (182 runs, `themes/check/worn.sh`); every page at 412, 360 and sideways; motion off; contrast; switching, closing and reopening; the Snap and Battleworld in each; Loki S1 ticked in each; the live version turning into this one with everything watched, with and without a signal (`themes/check/upg.js`). The tools are in `themes/check/` (its README says which does what).
  - *What that found and mended that night:* the note with motion off shut as the finger lifted; a mended timeline left the page a screen away with motion off; Wakanda's pop-up threw an error if something was said while the page was hidden; names over pictures at 360 and sideways (TVA, Wakanda, Mystic Arts); the TVA's notes on its red line; a chapter's first quote ran through the COMPLETE stamp; Mystic Arts' Level 7 door said "Level" beside a card that says "Circle"; a finished map or log left colored plates behind in HYDRA, TVA and Fantastic Four. Captain Marvel couldn't be flung up from a name near the very top (the TVA, Wakanda), so her swipe asks for 16 px at least now. Most other failures with a theme on were a test's finger landing on a pop-up or on a title: look at what is under the finger (`elementFromPoint`) before believing one.
  - **Live since 31 December 2026 (main `06c2a42`): the phone's back on the list of themes.** "swiping back on my phone doesnt close the page it closes the app". The list had no history step of its own, so back shut the Agent File under it and the next one left the app. The Infinity Stones, the Accords, the Level 7 reader and Deadpool's note had the same fault. **Anything new that opens over a page and waits for you calls `layerUp(kind, close)` when it opens and `layerOff(kind)` when it closes**; `tests/back.js` (in the suite) presses back on every one of them and counts the steps until the app would close.
  - *For their morning:* a clip of the egg and a sheet of HYDRA's changed boxes were sent in the chat. The egg is filed as "Maximum Effort"; the lines on the note are in `SAY` (`doors/draw.js`), a different one each time. HYDRA (Winter Soldier), Mystic Arts (Doctor Strange), Wakanda (Black Panther), TVA (Loki S1), Fantastic Four (First Steps). No more after these: "Fantastic Four is a good last one."
  - **Both votes are read and done.** Their words: `mockup-data/boxvote/votes-1.md` (the boxes, theme by theme) and `votes-2.md` (HYDRA's places). The rule behind the first: the same idea in two themes is fine, "It's just when it's the exact same thing recolored that it's bad." The vote pages are `mockup-data/boxvote/`.
  - **HYDRA's boxes have a story: Project Insight's satellite has found them.** They asked for a new start ("Hydra doesn't have a reason. What's the story being told with these boxes?"), liked this one ("Ok I like this hydra saying on the areas") and voted on the places. Every box and archive is a real place from the films seen from one height, one tilt, one side, a ring always at the same spot (800,205 of 1176 x 450), and **no words**. Turned down before it: a dossier page with words, emblems taken apart at different angles, Loki's scepter, a 3D Watcher.
  - *The renderer:* `themes/hydra/sat/`. `sat.py` (camera, meshes, light, grade, ring), `places.py` (Avengers, Iron Man, Thor, Doctor Strange, the four archives), `places_a.py`, `places_c.py`, `places_d.py`, `places_b.py` (characters), `places_ch.py` (chapters). `python3 places_a.py OUTDIR [q] name...` (`q` = quick draft, 5 to 20 s; full 25 to 60 s). It needs `pip install --target DIR mitsuba mapbox_earcut shapely scipy scikit-image opencv-python-headless pillow` on `PYTHONPATH`; the two real cities (New York) come from `fetch.sh`. Pack: `python3 hydra/pack.py DIR...` (later folders win; names `cx-<id>.png`, `ch1`...`ch11`, `beyond`, `spider`, `fox`, `pruned`, `incursion`, `a-raft`, `a-compound`, `a-coll`, `a-reports`).
  - **Every place is built from the film's own frames, and checked beside them** (31 December 2026: "Stop drawing from memory. Always goddamn look up references."). Hulk, Wakanda, Falcon and the Winter Soldier, the TVA, the Red Room and Infinity War had been drawn from memory or street photos and were built again; Blockbuster was turned down for Captain Marvel ("no, that's not gonna work"), who has the fight over Earth: Ronan's warships and her light going through one. The tools: `themes/refs/` (`wiki.py` gets the stills, `refsheet.py` lays them out, `versus.py` puts a picture beside its frames; run with `PYDIR=<opencv folder> python3 -I`).
  - **Their ten notes on the set, all done the same night** (`places_d.py` has the bridge and the Watcher; the rest are in the files they were in). Captain Marvel's support ships are plain thick blades with blunt tips ("The wing of captain marvel support shot look paper thing and too point"); Ant-Man's lab has its handle folded down; the whole Hex is in frame; Falcon's bridge is Prague's Troja bridge, true to its measures, with land at both ends ("It just cuts off"); Eternals has no hand and both horns; Werewolf by Night has no maze; The Defenders is the real tower the show used, on fire (no pit); Sony's train ends over a street, the city carrying on; the Fantastic Four's launch pad and the Baxter Building's tail are built from the film's night shot.
  - *The Watcher's place is theirs:* "this location between universes without Ultron", from their own frame of What If...?. **They picked one picture of it ("This version of watcher is good"): keep `watcher` in `places_d.py` exactly as it is.** Turned down before it: his head drawn in stars.
  - *Settled:* "Keep the vault" (the Thunderbolts), "the Fantastic Four opening is good".
  - *Somebody met for the first time* (their report: "The quote played, but the top art didn't show"): the picture at the top of the page comes in with the name (`known()` in `kit.js`, the same in `tva/film.js`). Test: `node meet.js HTML OUT THEME`.
  - *The opened page of a box* uses the same picture. The veil under a name on a busy picture: `BUSY` in `hydra.js`. All of HYDRA's edges are red now, Infinity War's stones line and Loki's blue one too ("why does the Watcher have a colored line underneath his name in Hydra? That makes no sense").
  - **Fantastic Four's voted boxes**: `ff/screens/readings7.js` (loads last in `tubes.mjs`), packed with `python3 ff/pack.py SCREENS NONE`. No theme logo at the top right of Story in any theme. The opening is the emblem itself (approved).
  - **TVA:** Iron Man centred, the Watcher shot from his new emblem. **The Watcher's emblem** in the default app was redrawn (`EMBLEMS.watcher`). **Thor's emblem** is his hammer in a ring.
  - **Sideways and at 360:** Wakanda's and Mystic's boxes show their whole picture with the name clear of it (the last lines of `wakanda.css` and `skin.css`); a character's first line lands under the bar in every theme (`.blline`), and Mystic no longer shows it twice.
  - **The barcode's egg is new, their idea (31 December 2026, before bed):** "When you scan the thing, it scans your barcode, access granted, and then it opens up like 4 or 5 different layers of security through like doors and accesses, and it just opens and opens and opens, and then at the end it's a funny message from Deadpool". It takes the place of the one that turned the page into HYDRA's. `mockup-data/doors/`: `doors.py` renders the places (`kit3d.py`; needs Mitsuba and its denoiser, `pip install --target`), `draw.js` is his crayon drawing, `engine.js` runs it, `pack.py` packs it; `split.py` saves it as `doors.<hash>.js`, sent for once the Agent File is opened. Five doors: your own page splits like blast doors, then the O.X.E. vault's slab (Thunderbolts), the laser wall in Pym's (Ant-Man), the Fridge's round door (S.H.I.E.L.D.) and Odin's Vault's lattice (Thor), each built from the film's frames. The plinth in the vault is empty but for a sheet of paper taped to it: a blank one, till he looks over the bottom of it, comes up, waves and says his line. A tap shuts all of it. Seven lines, a different one each time (`SAY` in `draw.js`). Listed as "Maximum Effort" (`access`). Seventy-three eggs still. Tests: ct81 `access`, ct83 `access`, both on the live form.
  - *After the themes:* more Scarlet Witch, "interactive things, just for me to play with": tell them the idea in words first ("let me know what you're thinking before you draft something").
- **Before it, `5a75287`** (30 December 2026, evening). What's new in it, all five of the fixes that were waiting ("Go ahead and push the fixes simultaneously, why not?"): no stutter when a title is checked, the timeline stays put when an earlier title is checked again, Paths runs at Wakanda's pace, rows come back whole after the Snap's return, and an egg lifts a slanted box whole. Suite 94 of 94, live files checked.
- **And `b86c1b3`** (30 December 2026). What was new in it: one check for a title in every list (below), the agent number made from when you started (below), paths that draw without a jump, an opening that no longer skips, the Network laid out five times faster, and Damage Control's egg called "Department of Damage Control" without the beat that showed the incident report first. Live files checked against the build. **No theme is in it**: they go live together, "when we have at least one naybe two more done (hydra and wakanda)".
- **The TVA theme: built on the working branch, being gone through egg by egg (30 December 2026).** `mockup-data/themes/tva/`. It's a TemPad and nothing else ("Tva PAD theme not tva office theme", "Also not loki themed either"). Unlocked by Loki S1. The owner's words on it so far:
  - Boxes: "Loveee those box designs". Every emblem and scene faces left, into the box. Chapters are scenes, characters are their emblem. "Subjects should be Variants".
  - Pop-ups: a lit line draws across, opens into the TemPad's window and types itself. A time door was tried for them and turned down: "Prefer your original pill temdoor doesn't fit the pill".
  - Atlas: a new place's own square is the door: "the square itself is the temp door. So it opens up as it is. Maybe with a slight glow, but there's no like size or design difference". Not a door that turns into a square.
  - Network: two ways shown; **"Network: 1"**: the person's own circle opens the same way, their name last. Nothing of them may show before it ("the circles and name are seen before the door opens").
  - Clips: "The recording wasn't great age cut and repeated": whole screen, one clean take of each, no crop, no repeat.
  - Hawkeye's arrow: "Did the hawkeye arrow look OK?" The page behind it lost its picture, frame and checks as it hit, and so did every egg that copies the page; `themes/paint.js` copies all of it now, and `themes/sheet.js` puts the copy beside the real page to check.
- **Overnight, 30 December 2026.** The owner: "Bed time", after "when it is continue on tva if needed then the other themes so I can have something for review in the morning". So: TVA finished off, then **HYDRA** (`themes/hydra/`), then **Wakanda** (`themes/wakanda/`), each to the standard of the TVA's boxes, all in the test app with clips. Nothing goes to main.
  - *HYDRA, one object in one sentence:* the Winter Soldier's archive in the Siberian bunker, everything done by hand: red files with a black star, surveillance photographs in black and white, typed paper, red label-maker tape, a red pencil, drawers for a dock, a red and black wall map, telegrams. It opens on the cryo chamber's frosted window while the ten words are typed.
  - *Wakanda, the owner's own reference* (a picture of the Panther's mask: black ground, fine purple lines in triangles, diamonds and spirals, white-silver eyes, a circle of spikes, the claw necklace): "For reference this is what I mean by wakanda theme. Purple silver black and other color afro futurism". Use that language, drawn from scratch; the picture itself is somebody's design and isn't copied.
- Before it, **`4786f72`** (29 December 2026; the owner: "figure it out, fix it, push it"). What's new in it, all from their notes the same day:
  - *Doctor Strange's embers* ("The final sparkles that fall just dissappear, can they either fade out as they fall or fall all the way off screen? Make it less sudden"): they go on falling, cooling as they go, until each has burned out or left the bottom of the screen; the page is already back underneath (`fly` in `strangeRunes`).
  - *The Agent File's dots and holds, and every report's emblem*: under "The Agent File's four indexes" and "Every field report has an emblem" below.
  - *Double tap on Sacred Timeline finds Loki S1 again* ("Why doesnt double tapping sacred timeline bring me down to loki s1 anymore?"): the list folds away after your next title, and Loki S1 was behind the fold; `jumpToNexus` opens it first.
  - *Wakanda, one object in one sentence:* the owner sent the look with a picture ("For reference this is what I mean by wakanda theme. Purple silver black and other color afro futurism"): black vibranium plates with silver edges and violet lines, woven Afro-geometric bands (eight of them; each box wears one, in a color of its own), rings of points, claws, black sand, and Kimoyo beads. The picture is somebody's design and isn't copied: every line is ours. Dock: Stories, Journal, Sand Map, Tribes, Kimoyo, Warrior (see "Wakanda's dock, redrawn"). Timeline: "Ancestral Line", down out of the acacia of the Ancestral Plane. Ranks Outlander to Black Panther. The system speaks as "Griot". Progress is a strand of Kimoyo beads (it was the claw necklace, which is the dock now). Notifications are thrown up by a bead. A log's text is under black sand that runs off. Anything shut is shut along a seam of teeth.
  - *Wakanda's files* (`themes/wakanda/`): `relief.py` cuts every box emblem in relief from fine-line drawings; `materials.py` (sand, the Ancestral Plane), `sandtable.js` and `archive.py` (the four archives' pictures), `claw.py` and `dock.js` (the dock), `wakanda.js`, `wakanda.css`, `net.js`, `boot.js`, `faces/` (Megrim, Nova Cut, Reem Kufi, all OFL). HYDRA's are the same shape in `themes/hydra/`. Both stand on `themes/kit.js` (`SKINKIT`: words, pop-ups, reveal, dock, Paths, Network, opening) and on `themes/port.py`, which turns the TVA's sheet into a new theme's ground; `themes/pieces.py` lists what goes into the draft; `WEAR=wakanda bash themes/draft.sh` builds it in half a second.
  - *Found and mended tonight, in the themes only:* the seal in Doctor Strange's box couldn't be opened in HYDRA or Wakanda (their sheets took the app's faint mark away; it's back, unseen, over each theme's own emblem); the middle of the Infinity Stones line couldn't be tapped in HYDRA; when Paths finished drawing, every line lit up for half a second in TVA, HYDRA and Wakanda (the lit window now has a clip of its own); the strip that rates a title was dark on dark in HYDRA; a third of Wakanda's characters had no medallion (a negative number in picking their color). In the app itself: Thor's quote is lit only as wide as its words (`Qx` in `THOR_FRAG`), which looks the same in S.H.I.E.L.D.
  - **The morning after, 30 December 2026.** The owner on the boxes: "All the theme story boxes are the same kind of with the emblem. My og one had a design or box. Wakanda is are colored tva and mystic. Hydra is plain awful". So no emblem template any more in those two: every chapter and character has a full design of its own, as S.H.I.E.L.D.'s do. **HYDRA: propaganda posters** (`hydra/posters.js` 16 chapters, `posters2.js` 33 characters; red, black, bone, on paper; sealed under a red sheet with the black star that's peeled off). **Wakanda: woven cloth** (`wakanda/cloth.js`, `cloth2.js`; each its own pattern and colors). TVA's stay ("Loveee those box designs"); **Mystic Arts: paintings** (`mystic/skin/plates.js` 16 chapters, `plates2.js` 33 characters), from one tried first as an old star chart: "Ok do them all like this one".
  - **Mystic's boxes, third and current set: spells** (30 December 2026, `mystic/spells/`). The engravings and museum pieces below were turned down, in Mystic and in the Fantastic Four drafts ("medieval AI and away from Spellbook", "a bunch of Greek statues and dragons and alligators and raccoons"), and so was the star chart that had been kept. Each box is now a page of the book: a dyed leaf, gold or silver ink, runes, and the part of the spell that's been cast lit up. `scribe.js` is the pen, `spells*.js` the 49 pages, `leaves.js` the writing behind the wax and on page heads; `node spells/scribe.mjs DIR [ids]` draws them, `python3 spells/pack.py DIR` packs them into `spells/done` with their colors (`inks.json`). Unwatched is written but not lit; the light goes across as titles are checked. On the ten drafts: "Yeah, much better"; on the first full look: "Make sure [they] make sense in what they're presenting, are proportional and intentional and accurate", which every page was then gone over for.
  - **The people and animals in them can't be mine** (30 December 2026, on the drawn ones: "when you draw animals and people its flat and foenst interact with the background and its judt circles and triangles on top of one another its not proportional or laid out properly [...] it looks like it was quickly out together in ipaint"). So `mystic/plates/` prints real old engravings and paintings instead (out of copyright, `CREDITS.md`), recolored, lit from one light and set in a scene: `press.py` is the tools, one short file a box, `out/` the prints. The owner on the first four: "Yes redo them all like those four, keep the star chart". **All 49 are in the theme** (30 December 2026): 16 chapters and 33 characters, Chapter II still the star chart drawn in code (`mystic/sample-box.js`). `scenes1.py` to `scenes5.py` paint them (`python3 scenes3.py ch-9`), `pack.py` packs them into `plates/done/` (AVIF, 1.3 MB for all; this is what the build uses, `out/` isn't kept), `inks.json` has each box's ground, its two inks and whether its name goes on two lines. In the box: the painting drained of color, and the full painting over it as far across as you've watched. Someone not met yet is dark foliage under wax with their name in runes; the wax breaks and the painting comes in. Sealed chapters as before. The emblem and its gold square are gone from the front of the boxes; the emblem still heads the open box. `themes/wallof.js HTML OUT THEME all|part|new [W H]` photographs every box on the real page.
  - **Paths draws itself a different way in each theme** (30 December 2026: "Paths in tva bug a bit when drawn. The other themes shouldn't use the same drawing sweep animation wasn't that done for a theme?"). `themes/grow.js`: a tip travels along every line, so a line that drops straight down is drawn, not shown at once (that was the flashing). TVA keeps the rule with the year on it, and the lines chase it; Mystic Arts paints one person's color at a time and gilds the stops after; Wakanda sends a light along every strand and they come in to each stop together, which answers with a ring of points. HYDRA (parked) still has the TVA's old sweep and wants its own.
  - **Paths runs at one pace everywhere, the app itself included** (30 December 2026: "The speed at which the paths are drawn in wakanada is great and ahoukd be applied to all themes and app wide"). It was how Wakanda's was built, not a bug: every line comes in to a stop together and the stops fall on an even beat, where the others raced through the middle and crowded them. Now `mapGrow` in `index.html` sets the beat (110 to 330 ms a stop, by how many are new) and draws; `mapPen` holds the lines, and a theme sets `mapHow` (in `themes/grow.js`) for its look only. Measured in all four: the same beat. (On main since `5a75287`.)
  - **Wakanda's dock: the necklace, refined, and its words** ("Im not a fan of the icon design of the wakanda dock or the words used theyre kind of confusing. Tribes is good warrior is good. Kimoyo [...] im guessing it's lore accurate comms"). A version that took the hanging claws away was turned down the same day: **"No i liked the necklace designed although it needed a bit of refocus and improvement"**. So: six claws on one woven collar, curving in to the middle, small ones between, a violet drop at the heart, the page's sign cut into each claw, the one you're on lit from inside, "new" as a lit bead on the collar. `wakanda/claw.py` models the claws as curved metal (`art/claw.webp`, `clawon`, `nub`), `wakanda/dock.js` has the collar and signs. Sideways the collar runs down the side and the claws lie out from it. Words: Stories (was Legacy), Journal (was War Dogs; not "Reports", which the Agent File has), Sand Map (was Sands), Tribes, Kimoyo (the bead bracelets they call each other with), Warrior.
  - **Wakanda's archives have their own design** ("Archives in wakanda is the same as tva but recolored", and it was). Covers: four real African museum pieces came first and were turned down ("I dont understand what you did for the archives logos they make no sense"): a cover shows the place or the thing itself. Now each is raised out of black sand as on the film's sand table: a city after a fight, the Compound with its A, the Raft at sea, a relic in Tivan's glass. `wakanda/sandtable.js` builds and lights them in 3D, `wakanda/archive.py` turns them to grains (`node sandtable.js DIR` then `python3 archive.py DIR`). Small labels are plain: Mission records, The people, Threats. Lists: the picture heads its page, rows strung on a cord with beads, the Collection in doorways. Records: a bead in a ring of points that opens once. The HYDRA scene was played again on the new covers; the other four scenes on these pages were played just before the pictures changed.
  - **Wakanda's dock is the Panther's claw necklace** ("Wakanda dock i feel like should be the necklace? But then the progress bar shouldn't"), and how far along you are is a strand of Kimoyo beads. `themes/clip.js` films a stretch of the real app as it runs.
  - **Wakanda's pop-up is a Kimoyo bead calling** (`themes/wakanda/bead.js`, the bead itself modelled in `bead.py`). Owner, 30 December 2026: "i get the pill design but its not my favorite look it can be improved. Look up references on the bead comms thing they use". As in the film: a dark metal bead comes up over the necklace, its ring lights, strands of light rise from it and a six-sided pane of glass stands on them; the words gather out of vibranium sand, and it all goes back down into the bead. "Mission Report" (my wording for a finished mission, and it read as a Field Report) is "Mission Completed" again.
  - **The Snap's return, every theme** ("the left part becomes visible before they come back"): each row hides out to its neighbours sideways as well as up and down (`mx` in `snapWalk`, `index.html`), rows on a theme's own floor no longer come back as hard rectangles, and the dust passes behind the news bar and the dock. (On main since `5a75287`.)
  - **Wakanda, the opened page and two boxes:** the emblem further in, at 40%, behind the words; Close in its corner; names on one or two lines. A box's picture is there the moment it's unlocked (`pic` in `wakanda.js` left it out of a locked box and the app never draws the box again; HYDRA had the same). Secret Empire is HYDRA's own emblem in its wheel; the empty throne under a sun gone out, first drawn for Dark Reign, is **Secret Wars** now ("I like the dark reign one but thats very dooms chaor so if anthing that should he secret wars chapter design"). **Dark Reign** is a chessboard: the black king standing, the white one down, the rest of the black pieces behind. **A Space Odyssey** ("also not great", on wheels of points) is a ringed world of cloth laid round a real sphere, and a ship going past. On a narrow or sideways phone the main picture of those four draws in so it isn't cut off (`fit`, `thin` in `wakanda/cloth.js`). In every theme, a page that closes fades as it folds, so its box is there when it lands (it used to be an empty slot, then a pop), and S.H.I.E.L.D.'s "Complete" stamp no longer lands on a finished box in the TVA and Wakanda.
  - *Found while wiring them in:* after a check, the color never ran on across the box in Mystic Arts (closing a box brings every box up to date, and only the last one was remembered). Mended.
  - **HYDRA is being done again (30 December 2026), as its own datapad.** The owner: "Let's do hydra again. Take 1 page and fully design it better with the idea you had and then a second pass as an envil version of the shield one". The first pass, the Winter Soldier's bunker (steel frames, concrete, 3D objects), is out for good: "Its ugly and I hate it and absolutely not". Then: "look up Hydra tech and screens and like evil red screens, Hydra screens. Still like a data pad, right? Not a physical fucking bunker."
    - *What was looked up:* Alexander Pierce's boardroom map in The Winter Soldier (black, hairlines, one red track with a red target), the red car display in the same film, and the villains' tablet and red point scan in Black Widow.
    - *The page they liked* was the Story page as S.H.I.E.L.D.'s own, on black glass in one red, pale white only for a target lock; every chapter a different surveillance picture in true perspective. Then "Build hydra", and it's built.
    - **HYDRA is done and in the test app (30 December 2026, night), for their review.** Every page of it, on `kit.js`: `hydra/hydra.css` (the sheet), `hydra.js` (`HSKIN`: its keys, rulers, watermark, words, scrambled feeds), `net.js` (Targets: glass discs in a scale; a newcomer's ring closes in turning and they come up inside), `boot.js` (S.H.I.E.L.D.'s eagle is lit, taken over band by band, HYDRA's emblem in lit points, "Hail HYDRA", then the ring round the skull comes undone and its lines become the frame of every box, which light up one by one while the skull goes to its place in the header: "That's good"), `GROW.lock` in `grow.js` (Paths: each line is tracked, brackets close on every stop), `art/pic/` (53 pictures: 16 chapters, 33 characters, 4 archives) made by `screens.py`, `people.py` and `pack.py`. A log is decoded letter by letter out of red noise, in target brackets. The four archives have a design each. The third watch order is called **Sequence** ("I think the century should be renamed Sequence").
    - *Checked:* every page upright, sideways and at 360 wide; 40 eggs played in it; unlocking, switching, sealed boxes; the clip against the flash limit (11% of the screen at worst, a quarter allowed); speed beside S.H.I.E.L.D. (the same but for the Collection's list, a third of a second against a quarter at a 4x slowdown).
  - **The themes are files of their own now** (`themes/split.py BASE OUT [draft]`): the page carries only the list and what S.H.I.E.L.D. calls things; `kit.<hash>.js` and `t-<theme>.<hash>.js` come the first time a theme is worn (`load` in `switch.js`) and are there again at the next opening, which waits for them on the dark (`bootSkin`, `launch`). If a file can't be had, the app opens as S.H.I.E.L.D. and keeps the choice, and the list says "No signal." It's what lets all four fit in the test app, and it's the way they'll go live: main's page stays under its 3.7 MB. `sw.js` keeps them the way it keeps `data.<hash>.js`: from the phone once they've been fetched, a new version clearing out the old of the same name (`tests/swtheme.js ROOT THEME`: worn, no signal, a new version). `themes/split-check.js` opens the result as claude.ai serves it. For looking at one theme, the one-file build (`draft.sh`) still works.
  - **The last round before the themes go live (30 December 2026, night).** All in the test app and on the working branch:
    - HYDRA's emblem on the front page has a place of its own at the right of the meter (`.meter::after`; the count, the bar and Jump to stop short of it, at any width; `boot.js` flies the emblem to that same box). It used to sit over the percent.
    - (Round frames go by `EM_SEAT` since 2 January 2027, see the top; `EM_FIT` is for drawings only.) Insignias with corners are drawn smaller inside round frames: `EM_FIT` beside `embOf` in `index.html` gives each its scale, and every frame's CSS multiplies by it (`--f`). A new insignia that reaches farther than 29.6 from the middle of its 64 box needs a line there.
    - One quick reply over another (the taps on a locked box, "5 to go", "4 to go") changes the words in place in every theme, as S.H.I.E.L.D. always did: `kit.js` (with `talk.keep` for what should stay standing, Wakanda's sand), `tva/hud.js`, `mystic/skin/spell.js`.
    - *Openings.* Turned down for HYDRA: a bar sweeping down, a zoom into the emblem's eye, a screen that goes off to come on ("you csnt turn on a monitor that is already on"). The dock is there from the moment the page shows, in all five.
    - *"New" dots* are one rule (`--dot`, `--dotr`, `--dots`, `--dotk`, `--doton` in `index.html`): the same size and place in every theme, only the material changes.
    - *Logs* come in letter by letter in every theme through one engine (`UNCODE`), Mystic Arts included (it was slow at it: a median frame of 50 ms at a 4x slowdown, now 17). S.H.I.E.L.D.'s too; its old waiting labels and the solid box went with it.
    - *Wakanda's boxes, straightened* ("The tria gle isnt aligned or proportional", "Black Widow isn't centered from top to bottom", "remove the two squiggles"): every cloth sits on its own middle, nothing floats over a name or runs under a bar, and the big marks fit a 360-wide phone. The Avengers (six threads meeting in one A), Hulk (a raised fist), Thor (Mjolnir) and the Thunderbolts (the emblem's asterisk: "Thunderbolts shouldn't use thunderbolts") are new; Spider-Man has no eyes. `themes/wakanda/cloth.js`, `cloth2.js`.
    - *A bug the suite caught:* S.H.I.E.L.D.'s own Hail Hydra egg broke when no theme file was loaded (`shieldPass`). Mended before it went anywhere.
    - *S.H.I.E.L.D.'s boxes stay as they are.* A draft with 3D objects in the emptier ones: "I don't like the new unopened boxes with those 3D models. If that was the only change that was needed, then I mean, I don't care." Closed; don't bring it back.
  - **S.H.I.E.L.D. gets a second pass** (30 December 2026: "take whichever ones you think are empty. Give me a draft of what you would do. Keeping in mind what's already been done, what the whole page is like, what the intent of the original ones were, and tell me how you would better the current ones"; then: "it just makes the shield default one substantially different ... The reveal of text for like logs in shield is a single slide down, while in other themes it reveals like word by word, letter by letter, which I prefer ... it just highlights how different Shield now is", and "they have to be done properly with focus and reference check and like detail, not half-assed assets like I sometimes keep catching"). **Closed the same night: the log changed, the boxes did not (see above).**
  - *What was said before that:* asked the same day ("I'm wondering if the shield ones need to be redesigned ... or am I just getting recency biases?"): the answer given was to leave the chapters, and at most add one small drawn detail to the plainest character boxes (Hawkeye, Hulk, Iron Man, Daredevil, Captain Marvel) if they ever want it. Nothing changed.
  - **HYDRA was parked** (30 December 2026: "Hydra is pretty weak as a theme right now we'll park til the others are done"). Finish Mystic Arts, the TVA and Wakanda first; then come back to HYDRA with a stronger idea before touching it.
  - **A tick froze the page for a moment, in every theme and on main** ("In tva when I check off a title is spazzes in a one two beat idk why"): each tick had the Network, out of sight, pack its whole room again just to know whether the dock needs a dot (290 ms here, more on a phone), in the middle of the rows sliding. Now it says who's new at once and works out where they stand in turns of 4 ms, or all at once if you open it first (`cutting`, `turns`, `setOut` in `network/src/hub-src.html`). Same people, same spots, measured. (On main since `5a75287`.)
  - **Checking a title further back on the timeline ran the page all the way down** ("if I unclick a title earlier in the lidt and reclick it it then scrolls me down so fsr down"), in every theme and on main: the small lift that keeps the Reveal button clear of the dock went after the button wherever it was. It only lifts now if what you just checked stays in sight. (On main since `5a75287`.)
  - **The TVA's pictures were missing on the owner's phone** ("I like the character pages with the screen but I can see the emblem. Have it on top in also pixel art. Chatacter and chapter preview boxes also look like this"). claude.ai forbids a page to `fetch` anything, even its own `data:` pictures, and to `eval`; our tools opened drafts without those rules and saw nothing wrong. The pictures are unpacked by hand now (`tva/film.js`), the Network page is reached by `SKINFX.run`/`val`, and every tool serves a draft with `themes/csp.js`. The same block could leave you stuck on the theme list when switching to Mystic Arts. In an opened TVA box the picture has its own screen under the name, the whole emblem in it, nothing over it (`screen` in `tva/film.js`).
  - *Each theme's sheets are on only while it's worn* (`SKINFX.hold`, `dress` in `paint.js`): left on, one theme's box rules reached another's after a switch.
  - *In the app itself:* the painter that copies the page for an egg (`index.html`, "cs.clipPath.match") couldn't read a corner measured from the far edge (`calc(100% - 8px)`) and cut boxes off on a slant. Mended. (On main since `5a75287`.) Rebuilt with it and the full suite run: 94 run, 0 failed.
  - *Clips:* `bash themes/film3.sh THEME plan-tour.js 56800 NAME` films one take of the whole screen through any theme, opening first, in three parts at once and joined (about two minutes).
  - *The test app* (https://claude.ai/artifact/JivRP17UagBNHofFxWxRPV, private, called "Themes"): version `1798740154-13e5`, all five themes and their doors: 20 files made by `WEAR=hydra python3 -I themes/split.py out/datapad-test.html DIR draft`. It opens on HYDRA; the others are in the list at the top right of the Agent File. Names have changed hashes at every update, so remove the old ones.
  - *Tests:* the full suite on tonight's build of the app underneath: 94 run, 0 failed. It runs in S.H.I.E.L.D. and doesn't touch the themes' own code, which was checked by picture, film and the small tools below. Rebuild and run it again before the themes go to main, since they'll be in the build then.
  - *Small tools* (`themes/`, each says how to use it on its first line): `probe.js` ask an open draft anything, `boxes.js` any box opened, `still.js` every page with motion off, `frames.js` frame times theme by theme, `profile.js` where script time goes, `timing2.js` every page of every theme beside S.H.I.E.L.D. (it now really wears each one).
  - *Speed, 30 December 2026, on a phone slowed to a quarter, 17 pages and scrolls added up (longest pause / all work):* S.H.I.E.L.D. 4.4 s / 9.6 s, Mystic Arts 5.6 / 13.7, TVA 5.4 / 10.5, HYDRA 5.9 / 10.4, Wakanda about the same as the TVA. Paths draws at full speed in all five. Mystic Arts is the heaviest: folding a log open and scrolling it.
  - *Checked in HYDRA, Wakanda and the TVA:* every page upright, 360 px and sideways; every box; a brand new start; motion turned off (nothing moves, nothing missing); every egg scene in stills, all in the theme; Snap's white is the egg's own (S.H.I.E.L.D. does the same). Not done: a real phone; the eggs as full films in each theme.
- **Before it, `6c68c2f`** (29 December 2026; the owner: "Push what can be pushed and we'll do the theme push later when we have at least one naybe two more done (hydra and wakanda)"). What it holds:
  - *Battleworld counts a check from every list.* The owner had finished the Sacred Timeline and found Battleworld empty: "Is that intentional? Did we decide on not carrying the watch list over?" It wasn't: carrying over both ways was decided, but only the chapters' own checks were read. `bwKeys`/`bwSet`: a title counts if it's checked in any list; a check in Battleworld goes to its chapter and to every other list you keep; taking it off clears it everywhere, and checking it again puts back exactly what was there. Tests in `ct90`.
  - *One finger is one finger.* "using only one finger ... I could only zoom in and out but not tap": Battleworld ended while a finger was still down, so that finger was still counted the next time and every single one was a pinch. The same guard is in the Atlas's map, the big map viewer and the Network.
  - *Doctor Strange's egg is drawn new* (`strangeRunes`, `SEAL_FRAG`, `sealArt()` draws the seal once as a picture). Owner: "this should be used for the dr strange egg" (the Ancient One's seal), and of the clip that shows how she draws it: "a good reference on how that insginia is drawn in what order and through what movements". So: a spark, one line turning, the two circles, the star, the square, the second square, the eight circles. Notes on the first cut, all in: "Dont like the insignia stopping to turn to the side"; "it should face forward soth minor turns and tilts to give it life but not major side turns"; the background. A city of the page that rose, folded and leaned over was built for "a little more dimensional sifting and fun stuff" and **turned down**: "The background gets too messy and unruly. The spell is supposed to he controlled and elegant. Maybe the original background was better wjth just an extra spin from a different center point so like a 2d Rubix cube?" That was built next, with a circle above and one below that crossed under the seal, and the middle suffered: "The center gets hard to read with the other centered circles. Either move the centers elsewhere or drop that and go back to the 2nd set of circles in opposite direction". Then two sets of rings a quarter at a time, where one set undid the other: "they just go back and forth and back and forth. Doesn't look very mystical". So now (`rings` in the shader): rings round the seal, each turning the opposite way to its neighbors, slowly up to speed, once all the way round and to rest, **never back**; they're engraved as they turn, small seals in one, letters in the next (`rune`), so the spell fills the page; the pulse runs out through them and takes the writing with it. **Keep the middle clear: no line runs under the seal**, and the page is dark behind it; "it shouldn't draw itself oht backwards it should end in that pulse then fizzle ending like in the scene in the movie". Clip: `runes` in `tools/rec.js`; flashing 9% of the screen at worst (limit 25%).
  - *The Network's card rises over the news strip* as the Atlas's does (it lay under it): `fit` in `index.html` puts `strip` and `--foot` on the frame's page.
  - *The Network's colours are in one place now*, `HUES` in `hub-src.html`, so a theme can change them. Nothing looks different in the app.
  - Three more tables moved to the data file (`mainsplit.py`); the launch page is 3.61 MB (limit 3.7).
  - *Battleworld's opening begins on the dark*, with its sunrise; the emblem that went to pieces is out ("Do we need the shield logo? Same with battleworld like do we need to start the opening app with the logo?"). The phone shows the emblem by itself while the app loads and fades it out over our first frame.
  - *Tests:* all 93 passed over two runs (the first 40 on `87e0c97`, the rest on the build with the Network's changes); on the final build the ones that cover what changed after: ct90 twice, ct86 `endgame gate`, ct35, smoke, content, check, swtest, and one build earlier ct79 `radar runes quantum` and feat: 0 failed. The owner on the egg: "Great egg is fine". Not tried on a real phone.
  - **Not in it: the themes.** They go live together, once Mystic Arts, HYDRA and maybe Wakanda are done.
- Before it, **`7dde5eb`** (29 December 2026; the owner: "Push the battleworld fix"): Doomstadt and The Warzone end where the story does, Marville is a town instead of toy bricks, and a credits scene that comes right after its own film has no row of its own. Checked with the tests that cover it (ct78, ct83 `worlds`, ct90 twice, smoke, content, check).
- Before it, **`b33ea7e`** (29 December 2026; the owner: "Great push what can be pushed"): Battleworld's own pill when you come back out, and every region's titles in story order. Checked with the tests that cover it (ct78, ct83 `worlds`, ct90 twice, smoke, content, check: all pass), not the full suite. The live files match the build.
- Before it, **`f533aaf`** (29 December 2026; the owner: "Push when ready"): the incursion no longer freezes as it begins, and the page stays out of sight when Battleworld is ended. All 92 tests pass on that build: 90 in the full run; ct73 is a timed check that missed while pictures were being drawn on the same machine and passed alone; ct78 ran the Multiverse beside two Network scenes, and that map now builds Battleworld ahead, which starved the other pages' holds here, so it runs that part last and alone (the two scenes pass on both the old and the new build). Not tried on a real phone.
- Before it, `bccc3fc`** (29 December 2026; the owner: "Then push", "Keep the alert in too"): Battleworld taking the whole app, its alarm and its loading screen; mutual connections across universes in the Network. The full 92 tests ran on that build before the alarm went in: 89 passed at once, and the three others were the tests' own (ct90 tapped after the loading screen had gone, fixed; ct64 was the new check on the old Network copy; ct73's speed check ran while the machine was full and passed alone). Then the 14 that cover the alarm and the 19 that touch the Network, all passed on the final files. Nothing is waiting for "push". Before it, `e1e6a3a`: Earth-1438's Atlas line.
- **Battleworld takes the whole app: approved ("Its pretty sweet!!", 29 December 2026) and live since `bccc3fc`.** It lives in `index.html` now (the last `<style>` and two `<script>`s before `</body>`, about 111 KB); the drafts are out of `mockup-data/secretwars/`.
  - *What it is:* dropping a world on another in the Atlas's Multiverse ends every world, the page breaks into solid blocks that slam together, BATTLEWORLD lands big with the last piece, then settles as a small line at the foot. After that there is only the title and the planet (the film's own, made of pieces of continents; NOT the white and gold marble one): turn, pinch, touch a region and its ground opens into its list; its outline fills in as you watch. No dock, header, tabs, counters, emblems or how-to lines (owner: "it should just he the battle world title and the world itself"). It ends by holding a region and pulling it out, which plays the making backwards. `state.reign` keeps it on through a reload.
  - *28 regions, all 246 titles in exactly one* (`secretwars/regions.py` is the table and checks itself; `fit.js` drew the land). Spider-Island is the live-action Spider-Man films, Arachnia the animated ones; the Avengers films are split by villain. Ticks are the chapter boxes' own (`src` in `ck`), so they carry over both ways and nothing is lost by ending or restarting it (the owner asked; told so).
  - *The "spazzes" at the break and at the end (owner, same day)* were real: a shake that grew when played backwards, a painted page that differed from the real one, and a clock that jumped when the phone was busy. Now one blow, a painted page that matches (`pageSheet` with `sheetAll`), a clock that waits (`bwPlay`), and the cracks close over the real page.
  - *Its own loading screen* (`bwBoot`; owner: "I would like the reloading screen when you open the app to he different when you're in battleworld mode"): the eagle cracks apart, sunrise over the planet, ALL THAT REMAINS. About 2.5 s, a tap skips it.
  - *Its pill* (owner, 29 December: "I don't like the pill saying multiverse detected ... I want it to take over for the incursion egg, and so when you exit Battle World and come back to it, the pill should read Battle World"): nothing pops up going in; coming back, `bwPill` says Battleworld, from the Agent File (that's when the egg is filed now). Done and tested, **on the working branch, not on main yet**.
  - *Three later corrections (owner, 29 December 2026):* "First step doomsday and secret wars should be at the bottom of foomstadt since secret wars is the end of battleworld not beginning. Infinity war, endgame and encore shoud be at the bottom of war zone" (`END` in `BW_REG`). "Marville I dont like the Lego theme too 4th wall breaking meta": it's a crooked little town now, on the planet (pattern 3 in `BW_BAKE`) and on its page; no bricks, no toy figures. "If emd credits follow the movie immediately after ... then the end credit shouldn't be listed separately nor should the market to watch it later be there": `own` in `BW_REG` folds such a scene into its film's row (`with`), drops the "Skip" note, and one check marks both. Today that's only Captain Marvel in Hala Field; Sokovia's Black Widow scene comes two titles later, so it keeps its row and note, and Endgame Encore keeps its own row (the owner named it). The Chapters and characters don't have the case anywhere (checked).
  - *A region's titles* (owner, same day: "I don't understand the order of them, if there is one ... Should it be organized chronologically? ... or just keep it as is?"): they were in release order. Two redesigns were drafted and **turned down: don't restyle this page again**. The region's land cut into plots: "a very rudimentary picture of a brain". The titles as poster type: "just a giant wall of text, exactly like the list, except much ... uglier". So the list stays exactly as it looks, and is now in story order (`at` in `BW_REG`: the main story, then the other worlds' own, then what no timeline has, by release). On the working branch, not on main yet.
  - Tests: `ct90 x`, `ct90 x still`, and the worlds parts of ct78 and ct83. Clip: `bwall` in `tools/rec.js`.
  - *Two bugs the owner found on the live app (29 December), fixed and live since `f533aaf`:* "Theres a slight spazz when the incursion animation first begins in atlas": the planet was built in one go half a second in, which froze everything (1.3 s here) and then the scene jumped to catch up. Stepped-clock clips can never show that: time a scene in real time as well. Now the builders are generators (`bwPlanetG`, `bwEdgesG`, `bwWedgesG`, `bwChunksG`, `bwMakingG`) run a slice a frame by `bwSlow`, starting 0.9 s after the Multiverse is on the map (`bwSoon`, `bwWarm`), let go when the Atlas closes (`bwLet`); `bwFin` finishes one on the spot. The scene runs on `bwPlay`, so it waits for a slow frame. The two worlds and Battleworld's own dot change by degrees. And "when you pull the region to stop battleworld the main page pops up in the background for a few frames": the page was put back while the dark in front of it was still fading in; it's dark from the first frame now, and the sky and the name fade over it. ct90 checks both.
  - *The alarm* (`bwAlarm`; owner: "Should there be an app wide warning alert light while the incursion happens? Its kind if a shock when the whole thing breaks apart", then, on the clip, "Keep the alert in too"): a red light round the whole screen that grows as the worlds run out, under one pulse a second, and goes out over the breaking page. ct83 `worlds` checks it.
- **ONE TITLE, ONE CHECK (29 December 2026): built and tested on the working branch, NOT on main; waiting for the owner's "push".** They asked twice whether a check in one list should count in the others; asked what a chapter does when its titles are checked somewhere else, they said: **"Keep it locked"**.
  - *What it does:* a title checked in Chapters, the Sacred Timeline, release order, a character box or Battleworld is checked in all of them, and unchecked the same way. `setAll(title, on)` is the only thing that writes a check; `twins(title)` lists its keys. Every list still has its own key, so old saves read as they did.
  - *Locked stays locked* (**its name and its place in the Agent File: changed on 1 January 2027, see the top; the chapter page is still this**): a numbered chapter that isn't open keeps its cover, and its name is hidden on Story, in the Log and in the Agent File, however much of it is watched. It counts for nothing yet (`shutBox`, `isDone`): not in "of 16 chapters complete", no award, and the next chapter waits for it to be opened. Opened, everything in it is already checked, and if that's all of it, it says so there and then. Sealed character boxes work the same way. (Before this, watching all of a chapter anywhere named it in the Log; only the Extras do that now, since the timeline names them.)
  - *Shows one list has whole and another by season* (What If...?, I Am Groot, X-Men '97), and the Encore cut (Endgame and its end scenes in one): `wholes()`. The whole checks its parts; every part checks the whole; a part off takes the whole off. `state.had` remembers what was checked before the whole was, so taking that back leaves it.
  - *Episodes too* (`epPut`): 4 of 13 in one list is 4 of 13 in all, and between a show and its seasons.
  - *An old save* is merged once as the app opens (`shareAll`, `state.shared`): whatever was checked in any list is checked in all. The lists as they were are kept in `state.listsWas`. No pile of pop-ups (`achShare` in `checkAch`).
  - *The folded timeline keeps what you've watched in sight* (`tlLast`, `tlBetween`, `tlPart`): it used to fold away right after your next title, which with shared checks hid everything a chapters follower had watched. Folded, it shows your next title and everything watched, as a box does; Reveal opens the others up among them.
  - *One check can finish many boxes now*: past two, they share one pop-up ("The Avengers and 22 more", "23 Characters Completed").
  - Test: `ct91 x`.
- **Three notes on Mystic (30 December 2026), done on the working branch and in the artifact.** The normal app looks the same.
  - "locked/hidden characters shouldnt have their emblems shown": on Characters, someone whose box has never been opened (`charAnon`) has wax over plain gold and their name in the book's script (`hush` in `skin.js`). Their box keeps the emblem back too, on the strap and in the circle, until the name comes (`meet`). Back on the page, the wax cracks off and the emblem and name come up (`unhush`). The locked Extras already had wax.
  - "Enter code name should be mystified": "Inscribe your name" (`SAY`), and the box you type in says "Name".
  - "Atlas new dots should be sling ring styled", then "No not atlas, network": the Atlas has its soft spark back exactly as it was. In the **Network**, whoever is new steps in through a sling ring, close to as a person or far off as their crew; the marks on the universes' tabs are the same ring, small. The ring turns slowly ("Slow down just the sling ring animation spin": a third of the first speed; its timing is as it was). It starts as a spark and grows, and they're seen only through it as it does ("start small and grow to reveal the name. Dont change the time"): `HUES.open`, in the same 0.42 seconds the plain one takes to pop in; a crew you already knew keeps its name showing while the ring grows over it. `fresh` in `mystic/skin/net.js`; the Network itself only gained a place for a theme to draw it (`HUES.fresh` in `hub-src.html`; nothing changes without a theme). When more than 40 arrive at once (the first time it's opened) the rings are quicker and single, so it stays as smooth as the plain ring (232 frames against 232; the full ones halved it). `themes/netsl.js` photographs it.
- **The agent number (30 December 2026, owner: "Is your ai nimber always 00265? Why?").** Normal app, on the working branch, not on main yet. The number is made from the exact moment you started. A save from before that was kept had none, so it always came out AI-000265, and its Recruited date was always today. Now such a save is given a start once, as the app opens, and keeps it. Test: `ct93`.
  - `themes/lockc.js` photographs every character and the Agent File from a new start or part way.
- **The timeline's Reveal and Hide are back where the live app has them (30 December 2026).** The owner, of the test app: "the timeoine receal and hide is broken in the test app but works fine in the regular app. Hide and reveal goes ti the latest watched and not the earliest unwatched like in the app I think". It came with the shared checks (watched titles further on were kept in sight, with the button after the last of them). `tlFoldAt` is the live app's again: the line stops at the first title not watched, the button right after it, the rest behind it, watched or not. Checked against `origin/main` side by side; `ct91` part 8.
- **Taking the TVA out of S.H.I.E.L.D.: asked, a mock-up shown, waiting on the owner (30 December 2026).** "Ok so for themes if we're doing tva then we need to cut tva stuff from the main one and redo the sacred timeline part of shield - is there a way to reword in in shield and mystic to he on theme? Amd have sacred timelike bw the tva version?" Nothing in the app is changed yet; `themes/names.js` draws the mock-up.
  - "Sacred Timeline" is two names at once: the page, and the main universe (the page's key, Network tabs, field report filters, "Completed"). Proposed for the page: Mission History (S.H.I.E.L.D.), Study of Time (Mystic; what the Book of Cagliostro is about), Sacred Timeline (TVA). For the universe: Main Timeline, Our Reality, Sacred Timeline. For "Pruned Timelines": Lost Timelines, Lost Realities, Pruned Timelines.
  - *Their answer:* "History" (the page), and "Where does main timeline and main universe come in? Pruned timelines too? Like for the egg? Some things are MCU and app wide so be specific in what would change and stay the same." So only the page is renamed; "Sacred Timeline" and "Pruned Timelines" as names of universes stay everywhere (key, Network and field report tabs, Completed lines, mission, chapter, eggs). Main Timeline, Our Reality and the Lost names are dropped.
  - *"Would the tab name stay the same? Should it stay the same?"*, then "No not that rab sorry go back. O mesnt in atlas and network. Sacred timeline": so the Story tab is History / Study of Time / Sacred Timeline, as in the table they were shown. The Atlas has no Sacred Timeline tab (Earth, Cosmos, Dimensions, Multiverse, Incursions); the Network and the four indexes do, for the universe. Told them it should stay in every theme, like Beyond and Spider-Verse beside it. Waiting on their yes, on whether Loki S1 opens the TVA theme, and on pushing the work that isn't a theme.
  - Moves to the TVA theme: the amber monitor look (S.H.I.E.L.D.'s goes the datapad's blue), the "TVA · Alert" heading and "Nexus Event Detected" (still unreworded in Mystic). Stays everywhere: TVA messages in Comms, the Loki box, the TVA in the Atlas, the eggs, and "Incursions".
- **How a theme is earned: decided and built (30 December 2026), on the working branch with the themes.** The owner: "Unlocking themes are fine after watching a specific movie. Mystic arts is dr strange".
  - S.H.I.E.L.D. is everyone's. Each other theme names one title in `L` at the top of `mockup-data/themes/switch.js`; checking it in any list opens the theme, with a pop-up (its name, "Theme Unlocked") and a dot on the Themes button and the Agent File until the list's been opened. Until then the list shows the app's own sealed box, "[ Classified ]", and a tap says "Locked. Clearance required." Once open it stays open if the title's unchecked; Reset datapad shuts it. State: `themes`, `thSeen`, `theme`.
  - The titles for the other themes aren't chosen: ask, one line, when each is shown.
  - `mockup-data/themes/unlock.js` walks through all of it, from Start over on.
- **The Damage Control egg left a line up (30 December 2026; owner: "The damage control had a leftover line that didn't fall").** Fixed on the working branch, NOT on main. It was the line under the tabs, but also a chapter row's arrow and slivers of button edges. `breakIt` now compares the page with every piece taken out against the bare one: a sliver goes with the piece it belongs to, anything bigger falls by itself. So whatever a theme draws on that page comes down too. "[ Classified ]" also fits the small chapter boxes in the Agent File now.
- **Four notes on the last clip (29 December 2026, late), all done on the working branch, NOT on main.** The app parts wait for the owner's "push"; the theme parts go with the themes.
  - *"when the paths draw, they bug. Like literally in the video that you sent"* (app and theme). Two things. The jumping back was the recorder's (an animation the app pauses and then plays runs on real time between the recorder's steps); the app's own lines never went backwards, measured. But they didn't draw evenly either: each line raced along its own length, so they arrived at a stop at different times. `mapGrow` now has **one edge that crosses the map**, everything behind it drawn, and each stop and name comes in as it passes; the map moves along on the same clock. A single new title draws from the stop before it. 105 frames, 1.7 s, never backwards, biggest step 8 px.
  - *"The loading animation when you first turn on an app still skips and bugs. Will that be fixed if it's pushed to live?"* Pushing alone would not have done it: the live app does it too. The opening's clock counted the time the page was still loading, so the first thing it did was jump about a second into itself. `gateClock(frame, ready)` holds the first frame until the page has finished loading and three frames in a row came on time (at most 1.2 s, first start 2.5 s), then never steps more than one slow frame at a time; the dots (`newDots`) and the Network wait for it. Measured at normal speed: no gap over 40 ms once it starts, in the app or the theme.
  - *"what does it look like when the app initially starts with that select screen for which watch order to choose?"* Shown with pictures (normal and Mystic). The theme had never dressed that screen: it's a page now, with three entries and a small painted square each (`.ordpick` in `pages.css`).
  - *"logs revealing with the runes just scanning downwards is not at all spellbook theme. The runes should like individually reveal the letters and the words ... Like that's just shield."* `skin/quill.js`: what's new waits in runes, one for every letter and always the same one for the same letter; each catches, turns over and is its letter, still hot, then dries to ink. The writing itself never moves: it is hidden and shown a letter at a time with `CSS.highlights`. The app's order, pace, tap to skip and "seen" marks are its own (`window.dnewInk` in `dPlay`). **Any later theme needs its own reveal here, never the scan line.**
  - *"Some scrolls don't close up before they go down."* Every scroll rolls right up, drawn, before it drops: quick replies, tapped ones, ones another takes over from (`shut` in `spell.js`). A quick reply over an open scroll waits for that one to roll up and opens in its place. One you swipe still follows your finger off.
  - *"the egg for field report should cut the beat where it reveals the incident report for this page. And then the egg should be called Department of Damage Control, not you break it."* Done: when the page is whole the three drones leave over the top, and that's the end. In the theme it had been painting the rows pink (a ruled line stretched across the page by the page copier, `sheetSkin`) with blue dust and edges; `window.fxRubble` gives a theme its own.
  - *Start over in the draft* is the app as anyone first meets it: S.H.I.E.L.D.'s own start and Pick your path, with Mystic Arts sealed (see the entry above). A first start in Mystic was built and taken out again: nobody can reach one (owner: "I guess that's not really needed, right? ... because you'll never reach it").
  - *Tests:* the full 93 on this build, 88 at once; the other five were the tests' own (ct77 and two of ct80 began holding while the opening, which no longer skips a second, was still up; ct79's webs and ct90 still expected separate lists) and passed on the same build once put right. Launch page 3.62 MB. A test that starts with `goto` and a fixed wait should wait for `#gate` to be hidden instead. The artifact is at version `1798604383-e73c`.
  - *Shown:* a clip (runes, a scroll, paths, the egg) and pictures of both first starts.
  - *Found on the way:* turning the phone while runes were waiting froze the page (a list refilled while it was being walked); fixed. The news strip said COMMS in the theme; it says LETTERS.
- **Two style rules made the whole app slow to open pages (found 29 December 2026; the fix is in the same branch, good for the normal app, not on main yet).** `body:has(#whih.in:not([hidden])) .mapact` and `html:has(#rateSheet)` made the browser look at every element again each time anything small changed. Paths opened in 667 ms at a 4x slowdown and takes about 270 now. Never write `:has()` on `html` or `body` with something deep inside it.
- **THE NEWEST ON THEMES: Mystic Arts is being remade as one spell book, page by page (29 December 2026).** The owner's verdict on the draft described further down, word for word: "I keep pressing start over to try to get the main bootup screen but that loading screen bugs and it doesnt come back as new. / Sealed classified ine uses rhe wrong words and two the fint is too big for the scrolls. / The zap on atlast look like lightning bolts, I kesnt like a zappé or spark around the dot like it magically appeared there not a little electrical zap. / The elements of theme dont really know what they are. ... I think a spell bookm so the elements need to be spell book themed and shaped (as much as they can while still being the same app) / Network has a terrible ugly distracting background on it agsin it doesnt know what it is / I dont lile thr long loading between themed with that waiting screen in the middle it buggs and spazzes anyways / Sokovia egg is good but it turned the lightning and iron man beam black and green ... / Why doesnt double tapping sacred timeline bring me down to loki s1 anymore? / Everybody's home egg changes the emblems and initials back tj standard / Atlas fit and lost fall out of the box. / Its very very draft 1. ... It feels very retro fitted. Unless all these can be fixed and we can delivery as good an experience with this theme as the normal one then we shoukd cut it which is unfortunate because themes are really the next and final thing I wanted".
  - *Promised:* the bugs first, **then one finished page of the book shown before the rest is touched**; "If it's slower, it doesn't go in."
  - *Done:* every bug on that list; live switching with no waiting screen; and **the Story page**: a contents page. Chapters and characters are illuminated headings (gold leaf over color, more of it the more is watched; `head()` in `skin.js`), sealed ones are a wax seal on an unfinished drawing that cracks open; the Sacred Timeline is a chronicle roll (years in red, wax and ink nodes, a gold-leaf line); an open box is a written page with the chapter's circle drawing itself one stroke per title. The marks are one fine line inked into the gold ("the lines are too thick, so it looks messy. Thinner lines ... will look more elegant and read clearer", `lineOf`). The dock is ribbons. Network is plain paper with ink rings.
  - *The rest of the pages, done 29 December, night* (the owner on the Story page: "Keep it locked, and do the rest of the pages"), shown with a clip and in the artifact (version `1798586161-fd3a`): **Chronicle**, contents lines with dotted leaders, then written pages with a painted first letter; **Paths** in pigments with gold-leaf stops; **Stars**, maps folded into the book; **Letters**, news as pasted clippings and messages as sealed letters; **Sorcerer**, the owner's bookplate on a paste-paper lining, the four indexes as books, finished chapters in gold and unknown ones under wax, the Infinity Stones as gems; **the four books**, ruled registers with a red margin line; every file with a painted heading. Paper tabs in each ribbon's color, Group and Sort as ink words underlined in red. All in `skin/pages.css` and `skin/pages.js`; `themes/pages-shots.js` photographs every page.
  - *Not done:* sideways has never been looked at; not tried on a real phone.
  - *Speed, worst frame at a 4x slowdown, normal / theme (29 December, night; one run, so give or take a fifth):* Log 150/173, scroll 17/33, Paths 267/283, Atlas 383/483, News 176/283, Messages 50/139, Agent File 267/317, Compound 933/890, a file 1205/1794, Raft 750/717, Collection 400/432; every scroll the same. `themes/timing2.js` measures it (`TH=shield` or `TH=mystic`). What made it slow and how it was fixed is in the checklist, "Keeping it quick".
  - *Two small changes in `index.html` wait with the theme* and change nothing in the normal look (Sokovia compared to the pixel): `window.fxInk` and the split of light from drawing in Sokovia's shader, and `window.fxBadge` for Everybody's Home. Two more since: `window.dnewInk` (how a log's new lines come in) and `window.fxRubble` (what the field reports' egg breaks into). Run the tests that cover them before they go to main (ct80 `damage`, ct86 `gate`, smoke).
  - *Watched in the theme:* Sokovia, Everybody's Home, Endgame's scene, Loki, the snap, Wanda, Lucky, the Raft breach, Civil War, the dance and Killmonger (the last three had muddy light; `net.js` lets the people scenes keep their own). *Not watched:* the finger-drawn portal, Secret Wars' held scene, the Sony villains.
  - *The gold foliage* is real engraving, public domain, from the Metropolitan Museum: collection/search/422504, 422674, 416691, 422526, 425397, 422525, 422672. The Sorcerer page's lining is an 18th-century blue paste paper (824539), its headpiece 422674 again, as printed ink (`art/art2.py`). The look is the Black Hours (Morgan MS 493).
  - *To film it:* the plan of the Story clip is in `mockup-data/themes/film-story.js` (`node film-story.js DRAFT.html OUTDIR FROM TO`, a frame every 40 ms); the other pages' is `film-pages.js`.
- **Which themes: still being decided (29 December 2026).** They asked for "major sort of corners of the MCU" with "their own identity ... rooted in the movies and shows". On the TVA, the Streets, Space, Asgard and Wakanda, and X-Men: **TVA "is a good one"**, but "we would have to sort of remove all of the TVA components from the shield one, like the sacred timeline and the TVA warnings, not the messages, but the warnings, and just make it a unique singular shield theme so that we can preserve that look for the TVA. What do we do with the sacred timeline part? I don't know. We'll figure it out if we go there." **Wakanda "is a good one. Vibranium, purple, Afrofuturistic."** "Asgard and space, that's redundant"; "maybe Space and Asgard combined, like a deity, God, Marvel, space. I don't know. I'm not a huge fan so far, unless you can convince me otherwise." Streets "doesn't really translate into an app theme unless you do like police scanner, which at that point ... it'll look pretty identical to the shield one". X-Men: "in terms of app thematic language, what would that translate to?" Then: "Hydra could be a good one ... the red, evil theme. ... it could be maybe Cold War based ... in the like evil red military bad guy type of way ... I think it has a unique visual language that could translate well to a theme. Potentially. I'm not sold on it, but I'm just saying don't discount it outright."
  - *Answered, not confirmed by them:* S.H.I.E.L.D., Mystic Arts, TVA, Wakanda, HYDRA (one object: the Winter Soldier's bunker, everything by hand: red leather file with the star, typed paper, tape reels, a pinned wall map, telegrams; HYDRA's own marks only), and Space with Asgard as one only if they like the pitch (Heimdall's observatory: a golden machine that looks out on every world). Streets and X-Men dropped. TVA next. For the Sacred Timeline: every theme draws its own (Mystic Arts already does), S.H.I.E.L.D.'s would be a case-file timeline, and nothing comes out of S.H.I.E.L.D. until the TVA theme is there to hold it.
  - *Shown to them on 29 December, late:* a clip and pictures of the Story page, and the Mystic Arts artifact updated (version `1798584242-a665`).
- **Before starting or changing any theme, read `mockup-data/themes/CHECKLIST.md`** (owner, 29 December 2026: "Remember all these bugs and notes when we build the other themes so it can go quicker"): what every theme has, where a theme breaks, and what to look at before showing it.
- **Mystic is called Mystic Arts now** (owner, 29 December 2026: "Mystic draft and this goes for all future themes, the app opening animation needs to also be mystic. Change the name to Mystic Arts."). Their notes on the draft: "Some eggs break the theme ullusioj like sokovia and snap (create a black box around the dissapesing charafter boxes), network still looks blue and datapad like, the boxes for networks are transparent for some reason, atlas os spazzy because of all the building and drawn elements. The pills look loke pills and not spells being cast"; "The Infinity stone color line and mcu title at the top of story was off". Where each stands: *the Network* is a room of the Sanctum now (`skin/net.js`: parquet, parchment and leather medallions, solid vellum); *the page's own painter* for eggs is written (`skin/paint.js`), the eggs still have to be played one by one; *Sokovia and the others that redraw the map* (`skin/eggs.js`) are written, not looked at yet. *Notifications come on a scroll* (`skin/spell.js`; "maybe have a scroll instead so not everything in sling ring magic so a roll up scroll comes up like the pill, unscrolls, with or and then ink written, rescrills, down and gone"). *The Atlas* (`skin/atlas.js`) holds still, and **every place on it is a dot**, nothing drawn beside it ("Color appropriate dots will do just fine"; for all themes); a new one is left by a quick zap ("Not too much to overload the machine"). *The title line* has room and the Stones' colors lie in a groove under it. *The opening* (`skin/boot.js`): a spark runs a ring open, the seal is drawn in it, who's back is written under it, and the ring opens onto the page; no emblem. **Battleworld is its own thing in every theme** ("the opening is the same whatever theme you choose. The region oages are the same whatever theme youre on"): the theme is off altogether while it's up (`turn` in `skin/skin.js`) and on again after; the region pages keep the look they have.
- **Themes: Mystic is a working draft of the real app, not in the app yet (29 December 2026).** The owner on the spell book before it: "this looks pretty sweet. I kind of like it ... I think it went too far in the other direction. Maybe a stylized dock with different icons and buttons. But like the structure of the app probably should stay the same. Like maybe the atlas looks like a old map, but it's still formatted the same way." So **a theme keeps every page, layout and the dock where they are, and redraws what everything is made of**: icons, boxes, map, buttons, pills, words.
  - *Theirs since:* the dock reads Story, Chronicle, **Stars** (Atlas), **Sanctum** (Network), Letters, **Sorcerer** (the Agent File: "Wizard? Apprentice? Idk"); the eleven clearance levels are ranks from Novice to Sorcerer Supreme, and Level reads Circle. "Mission complete, recruited, agent ID etc all those little words spread throughout need to get a mystic treatment too": `SAY`, `PAT` and `RANKS` in `skin.js`, whole lines only, so names, quotes and the record are never touched.
  - *The chapters' marks* ("Why is infinity war using WandaVision emblem? And not the infinity stones?"): each chapter has its own, drawn from its own box (`skin/marks.py` makes `marks.js`): the A, a ringed world, HYDRA, the A broken in two, the Defenders' D, the six Stones in their colours, a line branching, a hall, a sunrise, an eclipse, an incursion, a prism, worlds on worlds. "Hydra looks bad and crown looks childish": HYDRA is traced from the real emblem, the crown became the eclipse. "The hydra symbol shouldn't have a box it should be line drawn like the A": **every mark is lines.** **"The character emblems i dont think need to change per theme": they stay the app's own.**
  - *The switch* (their design: "in agent file on the same row as the page title on the right side of the screen some button or emblem ... in the current theme which opens a list of long rectangle previews of the dock of the different theme with their names"): `mockup-data/themes/switch.js` and `switch.css`, the docks as pictures in `themes/docks/`. Choosing one opens a ring from that dock (sparks for Mystic, a scan ring for S.H.I.E.L.D.), the page reloads behind the new theme's mark, and the ring opens again on the Agent File. `state.theme` holds it. Themes not earned yet aren't shown in the draft; how each is earned is not decided.
  - *Files:* `mockup-data/themes/mystic/` (`book.js`, `seal.js`, `skin/`). `python3 -I mockup-data/themes/mystic/skin/build.py mockup-data/out/datapad-test.html OUT.html` makes the page the owner holds (the Mystic Draft artifact, which used to be the spell book). The spell book itself is still here (`stage.js`, `more.js`, `sample.js`, `build.py`).
  - *Not done:* sideways was never looked at; not tried on a real phone; to go in the app it needs a file of its own, loaded only when worn (the launch page has about 5 KB left).
  - *The line-up shown, not confirmed:* S.H.I.E.L.D., Mystic, Asgard, Wakanda, X-Men, Fantastic Four, Hydra. Out: Awesome Mix, Daily Bugle ("aren't big enough parts of the mcu").
- **Themes: the first looks (29 December 2026) were turned down as a coat of paint.** The owner, the same day: "It shouldn't be a new coat of paint and call it a day. It should be a new theme. Right now, the entire app's visual language is built around shield. Look at the dock. That there even is a dock. It means datapad. The icons on the dock are datapad themed. A mystique theme would be like a spell book with the different chapters. And instead of a hologram map, it's an archaic drawn map with entries in the book. I'm talking like real damn themes." So each theme is a different object holding the same record. **Mystic, a working draft, is in `mockup-data/themes/mystic/`** (`book.js` draws the leaves from the app's own data, `stage.js` is the cover, the page turns and the casting; it isn't in the app): a chained book with an amber seal, no dock, marks sewn to the page edge, a spell circle for every chapter with one stroke a title, an Ortelius map; the Network as a star chart, Comms as sealed letters, the Agent File as a palm reader's hand; what isn't known yet is written in the book's own script and turns into words when it opens. Shown 29 December 2026 as a 34 second clip and a private page to try ("Mystic Draft", artifact `8f85c5f3-0f6c-4e0f-aea6-1db3b779e7c0`, made by `themes/mystic/build.py out/datapad-test.html OUT`; nothing done there is kept); **waiting for the owner's word**. Not in the draft: sideways (idea: both pages open), character boxes, timeline, Archives, the Multiverse and city maps, searching, sound; the stars hold one person (`sample.js`). At most four leaves turn at once, because more broke the flash limit (54% of the screen; 18% now). Their first words, for the rest of the idea: Their words: "different themes for the app. So this is the shield theme. And as you watch and you click things off, you collect different themes that you can then toggle if you wanted to in the agent file, like settings ... it'll change the whole look of the app, from like the visual language, the pills, the words used ... you can have a collection of 5 to 7 themes but idk what they would be (shield, mystical, hydra, wakanada vibranium, retro futuristic fantastic 4...anything else?)". `mockup-data/themes/looks.js` puts six on the real Story page (`node shots.js OUTDIR`): Mystic, Asgard, Wakanda, X-Men, Fantastic Four, Hydra (Asgard and X-Men are mine). A cassette (Awesome Mix) and the Daily Bugle were turned down: they "aren't big enough parts of the mcu (multiverse included) to be a whole theme". Boxes keep their own designs in every theme; everything round them changes. They're pictures: only the Story page, nothing switches yet. The TVA and Wakanda skins were cut in October 2026 ("I had an idea before and it didn't work out, but I think we can make it work now"), so this is the owner bringing the idea back; it is not on the cut list any more. Fonts come from Google Fonts in the pictures; in the app they'd have to be in the file, and the launch page has only about 11 KB left, so themes need a file of their own, loaded when one is worn.
- **Network, 29 December 2026:** two people from two universes always said "none as far as you've watched" under Mutual connections, from either side (Logan and Wade have 11 in common): `tiesNow` in `hub-src.html`. Two who share no one now say nothing. The owner on that line: "another 4th wall breaking nonsense like tap here and pinch there thag I hate"; the other lines in the same voice were reworded, and ct64 checks both. A raised card now hides the universes' tabs (the last one stuck out from behind it).
- **Secret Wars, second draft:**
  - *Secret Wars, planned, not built (`secretwars/one.js` is still the first draft; the owner turned it down: "everything combines not just mutliverse graying out. Right now in functionality nothing changes ... the way endgame has a trigger qhen watched for an egg so should secret wars"; `flip` there needs a guard for `reignOn()`):* ticking it plays its scene at once, like Endgame, and holding the title replays it. After it the seams are gone: one box and one list of all 246 titles in the order they came out; one timeline line, no lanes; every version of a hero in one character box (ticks keep their own key through `src`, so unticking puts everything back); the Network one room with versions merged (2,443 people become 2,061; Peter Parker alone is 16; laying a room out takes about 3 s, so it must be made faster); the Atlas's Multiverse and Incursions tabs go and the other Earths' places land on the one Earth (197 places in `ATLAS_UNI`; about 80 worlds that are only one dot still need a place by hand). One button at the foot looks at it as it was before; unticking undoes it all.
- **App text: short, trusting the reader** (owner, the same day, on a draft that explained the incursion and the distress call: "you don't have to be ... explicit, and every ... detail needs to be spelled out"). One or two plain sentences, the event and the payoff; name someone the title reveals.
- **Before it, `87b7a42`** (29 December 2026; "If all the tests pass push it"). New in it, from the owner's "run that second thing to fix things", "Yes move him" and "Keep going":
  - Every live-action show connection that tells more than one event read against its episode: 2,803, of which 680 put right (with the sample before it, 2,903 and 700). The numbers and the kinds are in `mockup-data/audit2/gaps1229/GAPS.md`, "The second sample".
  - Mayor Morris in the Raft ("At large"). Earth-1438 and Earth-1127 on the Atlas's Multiverse map; the Incursions tab is the 52 worlds of its box only.
  - The Doomsday lines checked against a scene-by-scene summary; no stray capital after "In episode N,"; swapped connection cards on the right page.
  - The full 90 tests on that exact build: 89 passed at once. The other (ct84) started while the start screen was still up and its button lay over the pill; the live app failed it the same way. It now waits for the start screen to go, and passed 15 times out of 15, then whole.
  - **The tab stays "Incursions"** (owner, 29 December 2026: "Keep Incursions."). Don't raise it again.
  - What this week's reading has not covered line by line: about 6,200 Network lines (3,700 of them films) and about 4,300 record entries (3,600 of them films). They had November's audits and random samples (0 to 1.5% wrong), not a full read. The owner, 29 December: "We'll read the rest later", so wait for their word. To do it: split them the way `gaps1229/sample2/epjoin3.py` does (about 220 a reader), rules in `sample2/READ.md`, films first; each `OUT_*.json` goes in with `chain.sh`.
- **Before it, `b39872d`** (29 December 2026; "Push what can be pushed and then run that second thing to fix things"): the filled gaps, the second accuracy sample with its fixes, Iron Man's and Spider-Man's connections back on their bubbles.
- **New in `94a8715`: sideways, the dock stands where the bottom of the phone is; Venom's bubble in the Network opens Eddie Brock's file** (see "The newest pieces"). The 33 tests that cover it passed on that exact build (`ONLY=... bash mockup-data/tools/suite.sh`); all 78 scenes in `turn.js` were turned over mid-play.
- **New in `bc57820`: the title under every entry of a record opens that title's field report**, in the Compound, the Raft and the Collection (owner, 28 December 2026: "field report links to other indexes and they all link together but I dont think they link to field report do movie titles in the service record (at least for compound idk about raft and collection) should link to field report"). `stepRep`/`repOf`, `fileGo("R", title)`; it opens on the Briefing, back lands on the line you left (`ky` in the history step), only titles seen are links. A file is redrawn with its Connections picture in the same go (`renderColl`), or back lands off the line. Checked: all 6,708 entries, partway through the list, over the Network, 432 / 360 / 832 wide. The line "File transferred to the Raft" still opens the other index, not a report.
- **Also in `bc57820`, bugs found in a sweep of every page** (owner: "Are all the bugs found? Can we oush those fixes too?"): no signal after a single visit was a dead screen (`sw.js` saves the data file on install); 11 people missing from 9 incidents (`dcF` looks in both indexes; three old file ids corrected in `DC`); two dead names on field reports (`msBoard`); an error on tapping a title while its box slid shut; the start screen's labels overlapping below 350 px (`gEnc`); a title, description and picture for a shared link. Test `ct88` covers them, `swtest` now also goes offline after one visit.
- **Everything on the owner's list of 28 December is done:** the sideways pass, the design pass, the accuracy audit, and the new thing (the field reports). So are the notes that came after it: turning the phone, the Endgame hold, the first start's emblem and its lines.
- **The full suite on the branch's build (29 December, evening): 89 of 90.** The one that failed (ct62) found a hand-made link from the Neogenic Recombinator to a holder it no longer has; the link was taken out of `CX_HOLD_PICK` (nothing else differs) and the tests that cover it were run again on the new build.
- **The full suite before that: 88 of 89, on the build that is `bc57820`.** The one that failed (ct85 `boards`) counted Eddie Brock and Venom, two people with one shared file, as someone listed twice; the test was corrected and passed on the same build.
- **Not tried on a real phone by me:** turning it mid-egg, the first start's drawing, the pills' touch area, the field reports. The owner is the one who tries those; a note about one of them comes first.
- **73 eggs, all approved:** Story 41, Atlas 15, Network & Comms 6, Character logs 4, Archives 4 (one on each index page), Elsewhere 3.
- **The launch page is 3.58 MB (the maps' data moved into the data file); its limit is 3.7.** Before adding anything sizeable, move another big table into `data.<hash>.js` (`MOVE` in `mainsplit.py`).
- The only `MOCKUP` block left is `snapstones`, which hands the test build all six Infinity Stones; main never gets it.
- **Known and left:** nothing in the browser version backs up or moves someone's progress (the owner's Android app does it for them; the save code was cut in October 2026). Safari on an iPhone has never been tried.

**What went live on 28 December, newest first** (the owner's words, the reasons and the tests are in the Reference, "The 28 December 2026 round"):

| main | what |
|---|---|
| `4786f72` (29 December) | The Agent File's dots lead to what's new, a hold on an index marks it read; an emblem on every field report; Doctor Strange's embers fall all the way; Loki S1 from the Sacred Timeline button again |
| `6c68c2f` (29 December) | Battleworld counts checks from every list; one finger is one finger; Doctor Strange's seal; the Network's card over the news strip; Battleworld's own sunrise at launch |
| `7dde5eb` (29 December) | Battleworld: Doomstadt and The Warzone end where the story does; Marville a town; no separate credits row right after its film |
| `b33ea7e` (29 December) | Battleworld's own pill; its regions' titles in story order |
| `f533aaf` (29 December) | The incursion begins without freezing; no page showing behind Battleworld as it ends |
| `bccc3fc` (29 December) | Battleworld takes the whole app, with an alarm and its own loading screen; mutual connections across universes |
| `e1e6a3a` (29 December) | Earth-1438's Atlas line reworded |
| `87b7a42` (29 December) | Every show connection read against its episode; Mayor Morris in the Raft; Doomsday's two lost Earths on the Multiverse map |
| `b39872d` (29 December) | The gaps filled in every universe; the second accuracy pass; the two misplaced sets of connections |
| `94a8715` (29 December) | The dock stands where the bottom of the phone is; Venom's bubble |
| `bc57820` | Titles in every record open their field report; the bug sweep |
| `9e22626` | The first start's lines name the datapad's own pages; nothing denied, no title count |
| `266f432` | Turning the phone midway; Endgame plays again on a hold, its old button gone; the first start's emblem |
| `69b2b23` | The old Paths page back, its names a step larger |
| `28efff3` | The sideways pass, the redrawn emblems, the Story tops, the Agent File, the opening, the audit, Logan's files |
| `7979614` | The field reports |
| `45a18db` | Pills take a touch only where you can see them |
| `95a87dc` | Six eggs no longer wait for their film |

## What's next

**In this order (31 December 2026):**
1. **Whatever they say about the themes and the egg** once they've had them on their phone. To put a change live: `tools/rebuild.sh`, then `python3 -I themes/split.py out/mainroot/index.html DIR`; main gets `out/mainroot` with DIR's files over it (index.html, `kit.*`, five `t-*`, six `dock-*`, `doors.*`) and `sw.js`, and the old hashed files go. index.html has to stay under 3.7 MB (it is 3.65; `mainsplit.py` moves big data out of it). Test on that form (`SRC=DIR tools/suite.sh`), not on `out/mainroot`.
2. **The three drafts that are with them** (top of "Where things stand"): two takes of a Scarlet Witch page, and S.H.I.E.L.D.'s History page. Build on only what they pick.

**The gaps from the completeness check are filled and live (29 December 2026, `b39872d`).** The owner on `mockup-data/audit2/gaps1229/GAPS.md`: "Sure go for it also check the other things not just sacred timeline too right beyond, spiderverse, xmen, pruned etc". What went in:
- **173 people** (Sacred Timeline 46, Pruned 49, Spider-Verse 39, FoX-Men 35, Beyond 4), each with a bubble and 474 connections between them: 2,443 bubbles. **91 objects**, on 47 battle reports. **59 entries** added to files that were there, and 55 more put back where a rewording had dropped a step. **57 map pins, 114 entries**, with maps of their own for Spider-Noir, The Spectacular Spider-Man and Your Friendly Neighborhood Spider-Man; 370 older entries linked to pins.
- **Every file names its Earth**: about 700 written since November never got one, and Doom's and the Four's things said Earth-199999 (they are Earth-828's), as did the Peter Parker of Earth-1127 and the Tony Stark of Earth-1438 (`gaps1229/earths.py`, `earth_who.json`).
- **Mistakes found on the way, fixed**: a credits scene ranked after everything, so 17 files had the wrong Last seen (Steve Rogers: Captain Marvel's credits, not Doomsday; `seenRk`); an entry on a credits scene opened no report (`repOf`); the purebloods' conclave is in Toronto; Harry Heck, Tombstone's prison, Molten Man, Marcus Van Sciver and a few more (`fixes.json`).
- **Then the owner asked: "Were the pages (including logs) a second time with a different sample to ensure accuracy?"** So a second sample of every kind of page was read against sources (370 items), and wherever it did badly the whole kind was read in full: every battle report, every line of every cartoon (files, objects, pins and connections), every log, and all 1,507 live-action entries that tell more than one event. About 6,000 readings; the tables and what stays debatable are in `gaps1229/GAPS.md` ("The second sample"). Not read in full: 2,802 live-action connections (1 in 5 of a sample of 100 had the habit below, none a false fact); the owner was asked. The live-action one was mostly one habit: "In episode 10, X does A, B and C" where only C is in episode 10. The rule since: **the number is the episode by which everything told has happened, and what is earlier reads as background ("X, who has done A and B, does C").**
- **Iron Man's and Spider-Man's connections were on the wrong bubbles, on the live app too:** the Network build looks the older ones up by name, and Doomsday's two doubles (the Tony of Earth-1438, the Peter of Earth-1127) had taken 117 of them. `BY_ID_ONLY` in `relbake.js` lists everyone who shares a name; two people of one name who aren't on it now stop the build (`tools/rebuild.sh`), and so does a correction it can't place.
- **How it goes in, all rerunnable**: `bash mockup-data/audit2/gaps1229/chain.sh` (the readers' findings, entries put back, `merge.py`, `earths.py`, `cases.py`, `text2.py` twice; stops at the first problem), then `tools/rebuild.sh`. A correction goes in `fixes.json` (a file's entry), `text2.json` (anything written straight in `index.html`, or a connection) or `sample2/review.json` (to overrule a reader). `merge.py` needs the dump of every file (`kit/dump.js`, in a scratchpad: `DUMP=...`). `pick3.py` (places, from `picks.txt`) ran once. Checks: `kit/bubbles.js`, `kit/atcheck.js` with `kit/atdiff.py`, `kit/tiediff.py OLD/network.html NEW/network.html` (every old entry and connection is as it was).
- **Left out on purpose, with reasons**: each batch's `dropped` list. The owner's rules decide (one-episode guests out unless the episode turns on them). Your Friendly Neighborhood Spider-Man season 2 (13 January 2027) is not in the app.

Besides that, **nothing is owed.** Assignments was shown and turned down (see "Done and closed"). They did ask for features, playability and content on 28 December 2026, so an idea is welcome when they ask; one at a time, shown from the real app, and first ask yourself whether they'd ever open it a second time. No rounds of review, redesigns or eggs unless they ask.

Only if the owner asks: another pass on the Watcher's New realities pages ("Well improve them later. Good for now"), and splitting the Multiverse Saga into seven chapters (their answer to it on 28 December: "Why splitting multiverse? Also i mean it's fine the app is good").

**When they ask for something new:** on 28 December 2026 they did: "I mesnt more features, playability, content and again features". "Has to help the watch list" and "no new writing" are **not** rules: "No new writing? Help the watch list? I mean I don't think those were necessarily my hard rule". They were single answers about single ideas. New writing is welcome, and something can be there for fun. What does hold: check "Done and closed" first, spoiler-safe, story facts checked, and show it from the real app. The Network is still the best example of one they loved (explicit, means something, grows with what you've watched).

## The newest pieces, and what to know before touching them

All in `index.html`; search for the names.

- **Sideways, the dock stands where the bottom of the phone is** (owner, 29 December 2026: "Is there a way to when yoh told horizontally the dock is always on the side where the bottom of the phone is? ... if I tilt it clockwise the dock shiuld be on the other side right?"): on the right turned counterclockwise, on the left turned clockwise. `lay()` reads the angle (270, or `orientation` -90, is clockwise) and puts `dkl` on `<html>`; the page's room is `--dkl` on the left and `--dkr` on the right, one of them always 0.
  - Turned straight over from one side to the other the size doesn't change and there is no `resize`, so `turned()` hears the orientation's own `change` as well.
  - **Anything new that lays itself out beside the dock** (an egg on `body`, a fixed panel) starts at `pageL()`, never at 0, and ends at `pageL()` plus the page's width.
  - The camera is on the far side from the dock: a page's right edge needs `env(safe-area-inset-right)` when the dock is on the left.
  - Checks: ct89; `SIDE=1` or `SIDE=2` with `node mockup-data/tour/turn.js 832 384 0 1 OUT` (turned over mid-egg, or started on the left). A Playwright screenshot turns the phone back by itself: take the picture through CDP, as `turn.js` does.
- **Venom shares Eddie Brock's file**, so his bubble in the Network opens it (`netFid`). Every one of the 2,269 bubbles now opens a file, and every person with a file has a bubble. Team files have no bubble on purpose: the Network is people.
- **Turning the phone** (the block "turning the phone while something is open or playing"). Anything new has to survive a turn:
  - A new egg on `fxRun` or `pageFx` is ended cleanly by itself. To have it **start again** for the new shape, add its start function to the `_again` list at the end of the file; one started from a lookup table is wrapped where it's called (`_again(sf)(sd)`). One that a finger holds or steers stays off the list and just ends.
  - A scene that keeps its own time joins with `fxTrack(T, stop)`. Something that sizes itself once registers `turnFit.set(element, fn)`.
  - Lists stay on the row being read (`turnAt`). Tests: ct86; `node mockup-data/tour/turn.js` turns every scene part-way and takes pictures.
- **The opening.** `gateFrame` is the first start (and after Reset datapad), `bootFrame` every launch after it, `gateLog` the first start's six lines. `gateClock` lets the clock wait for drawn frames **only while the emblem is being drawn on a first start**; everything else keeps real time, or a slow phone waits 7 seconds at every launch
  (it did, on the way; the suite caught it). `node mockup-data/tour/opening.js 1,6 BUILD MAINBUILD` times it beside main's.
- **Avengers: Endgame.** Checking it off plays On your left the first time (`onLeftSeen`); holding its title in any box or timeline plays it again (`rowEgg`, `ROW_EGGS`).
- **Pills.** One element, `.hit`, moves and stretches with the pill and is all that takes a touch. Test: ct84.
- **The field reports** (Agent File › Archives, from the first title checked off). One report for each title seen: its Debrief, in one window (the Briefing was cut on 2 January 2027). Damage Control's 243 incidents and its egg live here, so there are four indexes. Nothing in it is written for it: it's read from the app's other tables.
  A name goes to its file only once that index is unlocked. Tests: ct85, ct58. Full notes in the Reference.
- **The emblems** are done, nothing is out for a vote. `EMBLEMS` changes one on its box, its files, the field reports and the Agent File. **Eggs that draw one by hand need checking one by one:** Assemble, On your left, Everybody's home, Level 7, Penny and dime, The shield, the ceiling, the main titles comic, the opening, the FoX-Men's powers.
- **Paths** is the old page, line for line, with its names no smaller than 9.8 px on the glass (`MAP_NF`). No panel behind the names, ever.
- **Logan has three film files on purpose** (Earth-41578, Earth-10005, and Logan's own). Marvel Zombies' Peter, Scott and Katy are **Missing**, not Deceased. Don't turn either back.

## Done and closed (don't reopen, don't offer again)

- New York (web-swinging, folding city) and Cases (the story's open questions): both turned down 28 December 2026 ("it doesn't fit whatsoever"; "Mcu isn't a mystery show"). The New York draft is still in `mockup-data/newyork/`; leave it until they say otherwise.
- **Assignments** (28 December 2026: "No it will never be used ... this feature isnt it"): orders from Fury and others, a watch list with its own ticks made from any file, something to look for in every title. Shown working; the code is in commit `be740e8`. Don't bring it back, or a second set of ticks in any other form.
- A full redesign (version 2.0, steel and slanted tabs): turned down 28 December 2026: "Pretty terrible no thank you." The app keeps its look and its organisation; don't offer pieces of it either.
- Paths with bigger names on a panel ("I can't see the paths"). Drawn objects in the Collection ("looks uncanny in a bad way"; it keeps its line icons, and they may want it done another way one day). An insignia on closed character boxes.
- On the field reports: a map, shelves of covers, a page in the movie's own look, a Briefing/Debrief switch that flips itself, one board with arrows, a way in from a title's name on the Timeline.
- "Play the recording" in Endgame's case file, the chapter on the Archives' egg cards, anyone greyed out in a Debrief, "Access denied" and title counts on the start screen.
- Eggs: no quota for chapters, no eggs tied to one character's file or one line of a list, no list, label or marker pointing to an egg on its page.
- Tile subtitles in the Agent File. The Time Machine and the Play page. The Egg Plan's old picks and backlog. The VisionQuest audit and the October pitches.
- **New York, the web-swinging and city-folding page** (28 December 2026: "it doesn't fit whatsoever"). No games or sims that a datapad wouldn't have.
- **Never propose again:** a build-your-own Avengers lineup, the Citadel at the end of time, a "Previously on" recap, "unlock characters as you meet them", scheduling anything for them.
- **Features the owner cut:** the datapad Home screen (Story is the front page), J.A.R.V.I.S. search, sound and the sound board, the War Room, the TVA and Wakanda skins, the clearance exams, links and replies in
  messages, the paper case-file look. Older cut eggs: every Falcon egg, Ship of Theseus, the Scarlet Witch egg, the touchable cases (the arc reactor, the Aether, the Rolex and the rest).
- Egg ideas the owner turned down are listed in the Reference under "The egg rounds" (whips, the Void, a Compound group photo or check-in, a solid carved Dormammu, a Phoenix for Jean, and more). Look there before suggesting any change to an egg.

## The owner, and how to work with them

- **Never push main without the owner's explicit "push", every time.** A yes for one push doesn't carry over.
- **Show, never describe.** Look up references, make it, then show a clip or a picture from the real app. "Not gonna read. Reference look up a d draft and show always." Text only for decisions, short, no option lists.
- **Fix exactly what was asked** ("Did I ask?"), keep the rest as approved, and prefer a small fix to a rebuild. Fixing something means keeping its intent; start from the owner's own version.
- **Answer every question** in a message, including the ones asked in passing, before or besides doing the work. "How would it work in X?" is a question, not a yes and not a cut.
- **Say what you think,** with one clear pick and why. Admit a miss plainly. When asked what's left, check every page against the list yourself: Damage Control's missing egg was the owner's catch.
- **"We'll move on to" is a plan, not a go** ("never said to get started on overnight stuff but whatever").
- **A note on something they like means:** keep all of it, change only what the note names, and show it beside the version they liked. Moving things are shown as a video.
- **A failed test is a fault until proven otherwise.** Run the live build the same way, on an equally busy machine: that's how the slow opening was found.
- **The owner decides what gets fixed next.** They see screenshots as you work, so say when one is a try or an old one.
- **Accuracy above all:** check story facts against sources yourself and follow a fix through everywhere it applies. **Spoiler-free:** a file's details appear only once their title is watched.
- **No full suite until the look is approved;** then one full run for a push of new work. A small change gets only the tests that cover it, run to their end (smoke alone needs about two minutes), and the push waits for them (the owner, about a full run for six conditions: "A whole suite for turning off watch conditions? Ugh").
- Their phone: Samsung Internet on a Galaxy S25 Ultra (432 px wide, 120 Hz). Don't recommend Chrome.
- Wording in the app: no em dashes. The universes' order everywhere: Sacred Timeline, Beyond, Spider-Verse, FoX-Men, Pruned, Incursions.
- Don't put model names in commits or files; commits end with the attribution lines the session gives you. No pull request unless asked. Use "they" for the owner.

The full list with the reasons is in the Reference: "Standing rules from the owner", "What the owner cares about", "Mistakes not to repeat".

## Design rules (the app's look; read before changing any screen, landscape included)

Gathered 28 December 2026 from the owner's rules in the Reference; the sizes and colours were measured in the live build.

**What a design has to be**
- **It has a reason.** Every shape and gap is there for something ("proportion, intentionality, character"). No arbitrary bars, bands or filler art.
- **Built around what the page is used for.** What people came for gets the room, labels give way ("Think a little bit about actual usability before doing some changes"). What you only read scrolls; what you use stays.
- **It lives in the datapad's own world.** Things look like S.H.I.E.L.D.'s device, and its start screen says what S.H.I.E.L.D. would: no "MCU", no "titles", no count of films (28 December 2026). Text names what's there and never says how to use it: no "tap", "hold" or "swipe to" (only a found egg's own how-to in the Agent File does). Empty states are only their status ("No data", "No signal."), with no "yet".
- **The same everywhere.** A fix for one page goes to every page like it, and to all three Story views ("No standard. I've said time and time again at consistency").
- **Shown before it's approved:** a picture or clip from the app, never a written plan.

**Set values**
- **Page titles:** Anton, 28px, capitals, 20px from the left, 6px under the status bar, with the soft blue glow. The same on every page, upright and sideways. Story's own title fits its width when upright. With a camera strip (1 January 2027) it's 6px from the top of the phone itself, beside the camera.
- **Type:** Anton for titles, Share Tech Mono for labels, status and data, IBM Plex Sans Condensed for reading.
- **Each index has its colour** (`--ix`, `--ixt`): Compound blue #5E9BEF, Raft red #D45A4F, the field reports green #5FAF7E (Damage Control's), Collection gold #D9AE52. Never neon or slime green. Blue is also the colour of anything new.
- **One screen texture** (`--padimg`) behind every page, not flat dark. The dock is solid.
- **Chapter and character boxes are the exception:** each has its own type, colours and mark, with a reason from its story. Never a recolour of another one. As simple as the real ones: one mark, the title, the quote, a rule, the rows; no art along the bottom.

**How things behave**
- A box closes with one thin **Close** pill at the title's right; a character log has **Back** there. Pop-ups have no Back button: back, or a tap off it, closes the top thing only. A pop-up opens the way it closes.
- A page held still never jumps. Nothing sits under the news ticker. No tap flash, and no text can be selected.
- The Compound's and the Raft's files share one layout in two styles.
- The Network stands tight, with no wasted floor, and never opens on a reshuffle, a flash or a blank page.
- Motion needs life, a reason and the right timing; a picture sliding across isn't an animation. What's new is revealed on every page.

**Sideways** (`(orientation: landscape) and (max-height: 540px)`)
- **Approved, leave alone:** the dock as a rail on the side where the bottom of the phone is (right turned counterclockwise, left turned clockwise); Story in two columns with its side panel on the left; the Atlas with its map left and its list right; an open box in one column, its small head scrolling away; the Network's one bar, with a person's card as a panel on the right.
- **Turned down:** an open box split into a head column and a list; Story in one column; the Network's bar as pills with a search field ("looks cheap"); any hard edge or line cutting a page in two.
- Height is what's short, so the titles get it. Check at 832 x 384 with the news ticker running too.
- **Check it turned midway too,** both ways round, with the thing open or playing.

## If an egg is ever touched again

- **References first, every time, for every redraw,** and match the shape and the moment they show. "You reference for every egg. I dont know why you sometimes don't."
- One gesture, one strong payoff, short, with a story reason. An ending finishes what it started; nothing just vanishes; a blow needs a gap, one spot it lands on, and a reaction.
- The app acts it out; no movie props pasted over a page. No drawn people. Things falling must fall like things, not "like jpegs being dragged off".
- The page behind must not move while it plays, and comes back exactly as it was. No camera shakes, no harsh pans, no cracked screen without a reason.
- Atlas eggs happen inside the live map, at the map's own size, with at most a small zoom onto the place.
- Eggs always work: no "after you've watched it" wait, and none that switches off. An egg that replaces an old one must not keep the old one's wait (Battleworld did, by mistake).
- Never more than three flashes a second (`tools/flash.py`). With motion off, the gesture only records it. A hold is not a tap: letting go opens nothing.
- It has to end cleanly and start again when the phone is turned (see "Turning the phone" above).
- Every egg has its Agent File entry (`EGGS`, `EGG_AT`; an index page's also `EGG_CH`). The idle Watcher has none on purpose.
- Marvel's emblems: only those already in the app or given by the owner.

## Build, test, record, push

Everything is in `index.html` (source, with data placeholders) and `mockup-data/` (data, build scripts, tests). Run from the repo's root.

- **Build:** `bash mockup-data/tools/rebuild.sh "note for the test build"` builds main, the Network, the test build (`mockup-data/out/datapad-test.html`) and the split build main gets (`mockup-data/out/mainroot`). It stops on
  a broken op ("no step", "no file", "dup").
- **Test:** `bash mockup-data/tools/suite.sh <name>` runs everything against `out/mainroot`, three browsers at a time, in the background, about 25 minutes; `/tmp/<name>/ALL` (or `$LOGDIR/<name>/ALL`) has a line for each and ends with "DONE, N failed of 88". It copies the build first, so the source can be edited meanwhile. One test alone:
  `ROOT=$PWD/mockup-data/out/mainroot node mockup-data/tests/ct80.js $PWD/mockup-data/out/mainroot/index.html damage` (ct79 to ct86 take part names; each file's first lines list them). Quick syntax check: `node mockup-data/tests/check.js`. `smoke.js`, `feat.js` and `content.js` take no file, only `ROOT`.
- **Pictures of any page:** `mockup-data/tour/tour.js W H OUTDIR groups`; every scene turned midway: `tour/turn.js`; the opening's length: `tour/opening.js`. Their first lines explain them.
- **Record an egg:** `bash mockup-data/tools/clip.sh cleanup 700 4600 8200 13200` makes `mockup-data/out/rec/cleanup.mp4` from the real gesture with the finger showing, and measures its flashing. Scenes for every egg are in
  `tools/rec.js` (`RL`); its first lines explain the rest.
- **Mock something first:** put it between `/* MOCKUP BEGIN name */` and `/* MOCKUP END */` in `index.html`. The test build has it, main's build leaves it out (`KEEP="name"` before `mainprep.py` puts it in). When it's
  approved, take the markers off and fold it into the code it changes.
- **Push main** (only on "push"):
  1. Build, run the full suite (for a small change, only the tests that cover it), and push exactly the build that passed.
  2. **A push takes only what the owner named.** To send some and not the rest, build from a copy of `index.html` with the others taken out, and put the branch's own back after.
  3. `git worktree add --detach <dir> origin/main`; in it, `git rm` the old `data.*.js` if its name changed, and copy in `out/mainroot`'s `index.html`, `network.html`, `data.*.js`, `sw.js`, icons and manifest.
  4. Commit, `git push origin HEAD:main`, remove the worktree. Wait for GitHub Pages, then compare the live files with the build.
  5. On the working branch: `git merge -s ours origin/main`, update "Where things stand", push the branch, and update the test build's artifact.

## Links

- **Live app:** https://rdebraine248-code.github.io/mcu-tracker/
- **Test build** (main plus the six Stones and whatever is waiting for "push"; right now nothing is): https://claude.ai/artifact/LJbjs1D5nCM5BCKhqKdv4s. Update it with `mockup-data/out/datapad-test.html` whenever something new is there to try.
- **Egg review page** (a recording of each egg with the owner's verdicts, all good; Damage Control's came after it and was approved in the chat): https://claude.ai/artifact/XZN8rNx2FhAVKyvsUH1d1G
- **The emblem votes,** all answered: [first](https://claude.ai/artifact/3J8AAwYuqFUcnLtuHR9QBZ), [second](https://claude.ai/artifact/GiQxvcavA4L4FFFqy9g2CK), [third](https://claude.ai/artifact/DUyq1rbVrnu3zmjQCAAXAA), [fourth](https://claude.ai/artifact/C77Ub1VDJdT6zKiCADUXmH). The picks are in `mockup-data/emblems/ideas/`.
- Delete any of these only if the owner asks.

## Open items

- Small slips in the older records, mostly the cartoons' episode numbers and a few repeated steps (in the Reference, "Record slips left for the owner"). They wait for the owner's say because fixing them moves other records. Some may have been settled since: look in the app before raising one.
- Two claims with no published plot to check against: Eyes of Wakanda's episode 2, and Spider-Noir's headline about Silvermane surviving an attempt on his life.

---

# Reference: every older note, word for word

## The 28 December 2026 round (this was the top part until that evening, kept word for word)

Everything in it is live or was turned down, whatever it says of waiting. What still matters from it is in the top part above.

### Where things stood

- **main is at `9e22626`** (28 December 2026; the owner: "Push"): the first start's lines after the tap, and nothing else. Checked with the tests that cover it (smoke, feat, ct83 `sling`, ct86 `gate`), not the full suite. The live files were compared with the build and are the same. **Nothing is waiting for a push.**
- **The push before that, `266f432`** (28 December 2026; the owner: "Yes push all four once the tests pass"): the four things under "What `266f432` brought" below. **The full suite passed on exactly that build: 88 of 88.** The live files were compared with it and are the same. Not tried on a real phone by me.
- **The first start's lines** (`gateLog`), live since `9e22626`. "Titles and tva access denied ... doesnt feel diagetic and a quick glimpse kf access denied is weird no?" Now it loads the datapad's own pages: Mission archive, World atlas, Comms channel, Agent file (New recruit); no title count, no progress, nothing denied or red. The everyday opening's words are untouched.
- **Before that, `69b2b23`** (28 December 2026; the owner: "Yes push it"): the old Paths page back, its names a step larger, and nothing else. Checked with the tests that cover it (smoke, feat, content, ct80 `variant`), not the full suite.
- **What `266f432` brought** (built 28 December 2026 from the owner's notes):
  - **Turning the phone** ("When i am in landscape and a pill pops up then I switch the veritcla the pill is bigger than my phone screen ... things dont adapt if theyre midway theiugh animation and the orientation is switched"). One block in `index.html`,
    "turning the phone while something is open or playing", does all of it. A pill up is refitted; the big quote line stands at 36% of whatever the height is; the Log's underline, Paths (same middle, and the fitted size if you hadn't zoomed) and an open
    Atlas place (still open, same part of the map) carry over; **every list stays on the row you were reading** (`turnAt`: marked 140 ms after a scroll, not for 900 ms after a turn, so turning back comes back to the same row); the Accords, the Level 7
    door and the end card lay themselves out again (`turnFit.set(element, fn)`: use it for anything new that sizes itself once).
    **Scenes:** every `fxRun` (so every `pageFx`) is in `fxLive`; one that keeps its own time joins with `fxTrack(T, stop)`. On a turn each is ended through its own clean-up, and one less than 70% through starts again 320 ms later for the new shape. What starts again is
    the list handed to `_again` at the end of the file: **add a new egg's start function there**, unless a finger holds or steers it (those just end: webAt, yondu, quantum past its middle, the Darkhold, Skrull, Mind Stone, Everybody's home). Its file isn't written until it has played (`fxTurning`).
  - **Avengers: Endgame, held, plays On your left again** ("Maybe its checl it off and it plays then after that its holding the title?"): `rowEgg`, in any box or timeline, once it's checked off anywhere or has played. **The "Play the recording" button in its case file is gone** (owner, 28 December 2026: "Cut the old button in agent file").
  - **The first start's emblem** ("The initial drawing of the shiled logo when the app is first booted up is bugged and skips and spazzes"). Three causes: all ten outlines were drawn against one shared length, so they were done in a third of the time and then stood still;
    the clock ran on real time, so whatever a busy phone couldn't draw was skipped (up to a second); and the glow was worked out again on every frame while the Network loaded on top. Now each outline has its own length and its own part of the time (`GATE_LN`), the clock moves
    only with frames that were drawn while the emblem is drawing on a first start (`gateClock`, at most 40 ms at a time; **every other launch, and everything after the tap, keeps real time**: held to drawn frames, the everyday opening took 7 seconds on a slow phone in place of 4.5, which the suite caught), the lit emblem is drawn once and stamped (`gateLit`, `bootEagle`), and on a first start the Network waits until the home page is in.
  - Test: ct86 (`pill line pages atlas scenes papers endgame gate`).
- **Before that, `28efff3`** (28 December 2026; the owner: "Yes run the full suite and push it all"): the sideways pass, the pill fix, the Network's rest at idle, the accuracy fixes, the redrawn emblems with their eggs (Thor's has the new hammer), the Story tops, Paths' names, the Agent File, the opening, the ungreyed Debrief, the Archives' egg cards without their chapter, and Logan's files.
  **The full suite passed on exactly that build: 85 of 85.** The live files were compared with the build and are the same.
- **Then `7979614`** (28 December 2026; the owner: "Push fields report on main ill test it there. It should open on brief not debrief"): **the field reports**, opening on the Briefing, and nothing else. The live files were compared with the build and are the same.
  The full suite ran on exactly that build: 82 of 85 ok. The three: ct54 and ct72 are the pill fault that was already live (its fix is waiting, below); ct83 `sling` drew its circle while the opening was still on screen (the live app failed it the same way): the test waits for the opening now, and passes every time.
- **Then, `45a18db`** (28 December 2026, the owner's "Push"): the pill fix below.
- **The one before it, `95a87dc`** (28 December 2026; the owner: "Yes take it off those 6 and push"): six eggs no longer wait for their film: Hail Hydra, the sling ring, I'm the Mandarin, the Expo model, the ceiling and Battleworld. Checked with the tests that cover those six (ct61, ct78, ct79 `hela`,
  ct81 `hydra`, and the new ct83, which plays each with its film unwatched), not the full suite. The full suite's last whole pass was on `b72c0d9` (75 runs, all ok).
- **New in `45a18db`: pills take a touch only where you can see them** (owner, 28 December 2026: "touches interact only with pills that are on screen"). Before, the touch area opened far faster than the pill did, so for about a
  third of a second it took touches up to 134 px from anything drawn; and a tap on the page was lost if the pill slid under the finger before it lifted. Now one element, `.hit`, moves and stretches with the pill's two
  corners. How it works is in the Reference under "Pills". Test: ct84 (real touches). ct40 and ct54 pass too; the pill looks the same. Not tried on a real phone by me.
- **The eggs are finished.** 73 since the field reports came in (the Midtown door to Damage Control was one). They were 74 eggs in six Agent File tiles: Archives 4, Story 41, Atlas 16, Character logs 4, Network & Comms 6, Elsewhere 3. The owner approved every one of them, new or old, on the review page
  or in the chat. The four index pages have one egg each, held from anywhere on the page: the Raft (Prisoner transfer), the Collection (Whatever I want), the Compound (Everybody's home), the field reports (Department of Damage Control; it was "You break it" until 29 December 2026).
- **From `b72c0d9`: Damage Control's egg, "You break it"** (renamed Department of Damage Control on 29 December 2026, and it no longer files a report on you: see the top part) (id `cleanup`; the owner: "It does need an egg though forgot about that age you did too when I asked", then "Good, push it"). Hold anywhere on the page: it
  cracks under the finger, everything on it comes loose and lands in a heap, the title's last letter hangs on and then drops. Three white Stark drones (Far From Home's, which Damage Control flies in Ms. Marvel) go
  over it with green lasers, put every piece back, weld the cracks, and file a report on you with the register's next case number. About 11 seconds. In `index.html`: `breakIt` (the scene), `rubble` (the falling
  bodies) and `DRONE_FRAG` (the drone), just above `const PLAY`. Test: ct80 part `damage`. Not tried on a real phone; the drones are its heaviest part and draw smaller by themselves if frames run slow.
- **The launch page is 3.63 MB.** `mainsplit.py` moves the big tables into `data.<hash>.js`; add another to its `MOVE` if the page passes 3.7.
- The only `MOCKUP` block left is `snapstones`, which hands the test build all six Infinity Stones; main never gets it.
  **A push takes only what the owner named.** To send some and not the rest: build from a copy of `index.html` with the others taken out, run the suite on that build, then put the branch's own back.

### What was next

**The owner's list of 28 December 2026.** Not all at once: the new idea first, the big ones overnight, each on their go.

- **A. The next big thing.** **New York was turned down** (28 December 2026: "I asked for like new features, new pages, interactivity within an app that's sort of diegetic, which is a data pad for a shield agent, but it's also like a watch list and it's useful, right? Like,
  network was a good update ... You gave me a swinging sim in a Inception sim ... it's Marvel, but it doesn't fit whatsoever"). Don't bring it back. **The rule for anything new: a S.H.I.E.L.D. agent's datapad would have it, and it helps you with the watch list.** The Network is the
  model: explicit, means something, grows only with what you've watched, spoiler-safe. The turned-down draft stays in `mockup-data/newyork/` until they say otherwise.
  - **Cases was turned down too** (28 December 2026: "No its useless. Mcu isn't a mystery show. It doesnt fit in a meta sense because this stuff has been out for a long time. And there arent enough to support it and most are done after 1 or 2 movies"). A page of the story's open questions. Off the test build; the code is in commit `b2a3d09`. Don't bring it back.
  - **What those two answers rule out:** anything built on finding out what happens (the owner, like most people using this, has seen it all: it has to work on a rewatch), and anything that only a few films can fill. **Check the owner's own parked ideas in this file before inventing one.**
  - **Field reports: the fourth index, on main since `7979614`; the owner is testing it there.** People, threats and objects have S.H.I.E.L.D. files; now titles do, one report for each. Everything below is from 28 December 2026.
    - *Where (owner: "It would have to be in agent file somewhere so that i can't click on future movies"; "isnt hiddwn in atlast it shows up in field agent after watching your first thing"):* Agent File › Archives › **Field reports**, from the first title checked off. **Nothing to find first: no door in the Atlas.** Only titles you've seen are in it.
    - *It is an index and looks like one* (of shelves of covers: "Absolutely despise the field report list. If it's gonna be an index let it be an index"): the Raft's tabs, search, Group by Chapter / Year / Involved, Sort, a card for each title with its hero's own mark (`msMark`).
    - *Damage Control is part of it now* ("I think 5 index too many combine file deport with damage control or cut or whatever its an acquisition merger"): four indexes, not five. Each of the 243 incidents stands on its own title's report (`dcT`, `DC_SEAS`), opens as its own record, and is found by the search. The page keeps Damage Control's green. Its Midtown door and that find (`damagecontrol`) are gone. Its egg, **"You break it", lives on the field reports** ("Its egg goes too eventhough I like it unless it has a better home").
    - *(The Briefing was cut on 2 January 2027; what follows about it is history.)* *A report is two windows, Briefing and Debrief* (`msSide`, `.ms-win`, `.ms-tabs`). Owner: "There needs to be a before and after it needs to be 2 different things ... but the brief debrief (whoch switched automatically ...) was just ugly and not a great SHIELD datapad design". Built from Fury's own screen in The Avengers: an angled tab standing on each window, the open one a solid plate, a cut corner. The Briefing (ice blue) is who and what was on file going in; the Debrief (green) is what became of them, with incidents, locations, items and headlines. **A report opens on the Briefing** ("It should open on brief not debrief"; `msSide` 0). **Only a tap changes it. Nothing switches by itself.**
    - *No holes* ("there's so much wasted space in that one video"): a status runs in ahead of its first names and the rest fill the lines under it.
    - *Names are always there; a tap goes to a file only once that index is unlocked* (owner: "the click ability of them taking you to their page in those indexes like the other way around in compound ir network i cant clikc and go to compound through a character until compound is unlocked"). Same for items (the Collection) and for the people on an incident. Test: ct85 `locked`.
    - *Turned down on the way, don't bring back:* a map, a page of text in the movie's own look, a big title with a slider, shelves of covers, a Briefing/Debrief switch that flips itself, one board with arrows ("Oh my god the arrows are awful. Terrible awful"). The way in from a title's name on the Timeline is gone too: a name only checks off. **A note on something they like means: keep all of it and change only what the note names. Show it beside the version they liked.**
    - *Nothing in it is written for it:* it's read from `ALLIES`, `THREATS`, `COLLX`, `DC`, `AT_CASE` and `NEWS`, and only from titles you've seen (`atlSeenStep` everywhere). Statuses are worked out in release order (`msPeople`): a scene from someone's past changes nothing for them; someone with a hero file and a threat file is one person, on the side the title leaves them (`MS_SIDE`); `MS_WAS` holds the few that release order gets wrong. People from another Earth carry its number when their name is shared.
    - *Tests:* ct85 (`open links locked boards sideways`), ct58 (every incident on exactly one report, search, case numbers, replays). Tools in `mockup-data/fieldreport/`: `index.js` (pictures), `clip.js` (the video), `all.js`, `links.js`. Not tried on a real phone.
    - **A look is shown as a video, not a picture, when it moves or opens** ("Wheres the rebuild video of the field report thing?"). **After this one, no more new things.**
    - **"we'll move on to" is a plan, not a go** ("never said to get started on overnight stuff but whatever"); the go for B, C and D came after it: "its bed time so keep going".
    - **Live fault, fixed in `078ef47`, live since `28efff3`:** since `45a18db` a pill that has gone keeps its touch area, so a strip above the dock swallows taps until the next pill. ct54 and ct72 now catch it.
  - **The emblems: first vote in, the redraws are up for a second one** (owner: "Some emblems need to be redesinged (and if a redesing is approved then all the downstream changes need to apply to to the indexes and eggs it shows up in) i want the same intercarice vote page we had with the eggs ... If i vote 1 to be changed then you need to mocom up 3 idea with references").
    *First vote* (https://claude.ai/artifact/3J8AAwYuqFUcnLtuHR9QBZ, slug `1296552f-efee-47db-ad86-feab7781bae0`, collection `marks`): 18 of 33 to change, 15 to keep, 8 of those with a question. Their words for each are in `mockup-data/emblems/ideas/said.json`.
    *Second vote:* https://claude.ai/artifact/GiQxvcavA4L4FFFqy9g2CK (slug `7f4157ca-fb5f-4b70-8826-a988b47abc4c`; `db_list`, collection `picks`: `v` is `1`, `2`, `3`, `0` for the one now, or `none`, with a `note`; `idea` says it in words). Three redraws for each of the 18, one truer version for 7 of the kept ones they asked about; the X-Men's is right as it is. Each shows what it was drawn from and how it looks in the app.
    *Drawn from the real thing*, not from memory: the marks and stills on marvelcinematicuniverse.fandom.com, marvel.fandom.com, spiderman-films.fandom.com and amazingspiderman.fandom.com, traced (`kit/trace.py`) or drawn over (`kit/ideas.py`) into the app's own 64x64 layers. **All of them, ready to paste into `EMBLEMS`: `kit/ideas1.json`** (`key: [{n, g, l, ref, why}]`, in the page's order). The reference pictures aren't kept in the repo; the page has them. The biggest (Wakanda's shield, Ant-thony, the wolf: 54 to 80 KB) want simplifying if picked.
    *Second vote in (28 December 2026: "Emblems voted on"; every pick and note is in `mockup-data/emblems/ideas/picks2.json`).* **In the app now, 16:** Ant-Man, Iron Man (the faceplate), Doctor Strange (the Sanctum window), the wolf, the Thunderbolts' asterisk, the panther mask, the 4, the fist, the hourglass, the Champions' C, the ten rings, the shield, the Stark spider, both film spiders, and two they weren't sure of: the Eternals ("reads robotic in a iron man way") and the Guardians' badge ("If their emblem change every movie idk which to pick").
      Put in with `python3 mockup-data/emblems/put.py ideas.json key=n ...`, which also writes the outlines short. **Strange's shield mandala is kept in `mockup-data/emblems/saved.json`** ("Save number 1 somewhere ... if i choose to add more emblems for groups or themes or parts of the mcu this would be mystic").
      *Eggs changed with them:* the wolf's egg brings out the Bloodstone (`BSTONE`, drawn as on screen) from where the wolf stands, does everything it did, and puts it back (they asked "How would the egg work if I pick the wolf one?"); Level 7 writes the new shapes (`L7STROKE`); the mix tape's dance moves the whole badge; two hints name what's drawn now.
      *Asked for again:* fix the Defenders, Captain Marvel, Hawkeye, Falcon & Winter Soldier and the Watcher; start over on Thor (a hammer, "some eggs rely on there being a hammer there and I dont like the 3d cg look"), Nick Fury ("the man throughout his journey"), Incursions (Doom, or God Emperor Doom) and Wanda & Vision ("this is supposed to represent them both").
      *Third vote:* https://claude.ai/artifact/DUyq1rbVrnu3zmjQCAAXAA (slug `6515c461-6048-4763-8ef6-6642e26fd1e3`, collection `picks`, same shape as the second). Drawings: `kit/round3.json` (`kit/ideas3.py`, `ideas3b.py`, `fury3.py`); page: `python3 build.py 3`.
      Nick Fury: "Absolutely not a realistic drawn face whatever. These are mesnt to be emblems". Incursions: "Same as nick fury note these are mesnt to be emblems. Signs."
      Thor: option 1, "but its not correct proportion, there is no texture on side, the hilt isnt long enough, the strap isnt done correctly". Hawkeye: "I prefer 2 but 1 is their actual emblem hmmm. Idk yet. Help". Wanda & Vision: "The original one but maybe make the gem a little bit smaller. And add a bit of texture ti the crown and gem just a bit". The Watcher: "Looks kike laser eyes nit a glimmer".
      *Fourth vote, the last six:* https://claude.ai/artifact/C77Ub1VDJdT6zKiCADUXmH (slug `59eefa87-46d6-436c-b5e2-324e74e38918`, collection `picks`). Drawings: `kit/signs.py` makes `kit/signs.json`; page: `python3 build.py 4`. Thor measured off the prop; Fury as the S.H.I.E.L.D. eagle wearing the patch, the patch with the eagle on it, or S.H.I.E.L.D. and S.A.B.E.R. split by the strap;
      the incursions as **the sign on Doom's own cloak clasp** (a post, side bars and a barred frame, straightened from the Doomsday promo pictures), the TVA's two-Earths warning with that sign where they cross, or God Emperor Doom's plate; Hawkeye's chevron with the gold h in it. Before that, `python3 put.py ideas/kit/signs.json key=n ...` puts a pick in.
      *All six answered, 28 December 2026 (`ideas/picks4.json`), and in the app:* Thor 1, the hammer ("Idk about thor the hammer or the emblem?": the hammer, since eggs need one and it carries the knot); Wanda & Vision 1; the Watcher 1; Hawkeye "No just the emblem": the plain chevron (`round3.json`, 1); Incursions: keep the one now, unchanged; Nick Fury: "Original one but spruce it up a bit with a bit more texture" (`signs.json`, fury 4: stitched leather, a woven strap, a brushed ring).
      *Eggs changed with the hammer:* "I'm still worthy" has its 3D hammer rebuilt to the emblem's measurements (`thorMesh`, `THORF`: slanted carved ends, the knot, a grip as long as the head is wide, the long strap); the ceiling mural draws the emblem in its own colours; Level 7 writes the new shape (`L7STROKE.mjolnir`); Assemble takes the emblem as it is. **The emblems are done: nothing is out for a vote.**
    **Once one is picked:** `EMBLEMS` in `index.html` changes it on its box, its files, the field reports and the Agent File's picture; **the eggs that draw one by hand need checking one by one:** Assemble (arc, shield, hammer, hourglass, arrow, gamma), Endgame, Everybody's home, Level 7 (eagle, A), Penny and dime (skull), The shield, the ceiling (hammer), the main titles comic, the opening gate (eagle), the FoX-Men's powers.
- **B. Landscape:** "fully functional and tweaked for optimized use (respaced headers, boxes, etc), content moved etc". See 1 below. **The owner said go, together with C, overnight 28 December 2026.**
- **C. A design pass over the whole app:** main pages, themes, assets, the opening animation, the code behind it; say what should improve and what should stay. Show pictures before changing anything. **Go given with B.**
  **A ground-up version 2.0 was turned down** (28 December 2026). They asked to see one ("Maybe it doesn't need it it looks good but just wanted to see if I wanted to do a full redesign what it might look like"; "organization of page, page content and layout"). It was built on the app's own data and shown as a page to tap through: steel black with slanted tabs, chapter plates edge to edge with the Log folded in,
  one page per title with Watched on it, a turning globe for the Atlas, the Network as coloured circles, one feed in Comms, four drawers for the Archives, an ID badge, one search. Their answer: **"Pretty terrible no thank you."** The app keeps its look and its organisation. Don't offer a redesign, or pieces of that one, again.
  **Six pictures sent and answered, 28 December 2026.** Their words, and what was built (live since `28efff3`):
  1 Timeline: "I like the removal of all the unnecessary information in the story oage as shown in sacred timeline but not the new timeline design. Although it should be close to consistem across all 3 story pages if top parts are removed from one". Built: the tops trimmed the same way on Chapters, Timeline and Characters; the Timeline itself as it was.
  2 The Collection: "Try it would for the which items? Just infinity stones? Only if drawm well". Nine objects were drawn, traced from film pictures, and shown: **"Hate the collection items looks uncanny in a bad way".** Not built in; the Collection keeps its line icons for now. The owner may want something of the kind done another way, so it is no rule. The drawings and their tools are in git at `53e76a8`, `mockup-data/collection/`.
  3 Insignia on closed character boxes: "No". 4 Paths: "Bigger names is good", built. **Then taken back** (28 December 2026, once it was live: "Don't like the new paths page because I can't see the paths that's line 30% of the screen is paths. Bring back the old one just up the for size a little bit"): the old page's code, line for line; only the names stop shrinking at 9.8 px on the glass (`MAP_NF`; they were 8 at the opening zoom, 6.5 at the widest; the turned-down ones were 13.5 on a panel). No panel behind the names, ever. 5 Agent File: "Yes I thought there were 4 counters?" Built with all four on one row (Artifacts shows once there is one). 6 The opening: "Yes", built.
- **Logan has three film files on purpose; keep all three** (owner, 28 December 2026: "Check logans page. Xmen timeline is wonky and maybe its there for a reason"; it was: their answers 30 B and 35 of 4 November, and "Keep Logan" of the 11th). `fox-wolverine` (Earth-41578): First Class to Days of Future Past. `fox-wolverine-trn` (Earth-10005): Apocalypse. `fox-logan-17315`: Logan and Deadpool & Wolverine.
  `wolverine` is the living one in Deadpool & Wolverine; the cartoon's is his own. **What was wrong:** `STEP_AUDIT` in `index.html`, made from an older list, put Apocalypse, Logan and Deadpool & Wolverine back on the first file each time the app opened, so he was on three field reports twice and Earth-41578's Logan read Deceased. Fixed there, and the same slip for Pietro's Raft file (Ralph Bohner's entry; answer 36). Those were the only two.
  Fixed with it: the three incidents of Logan's film name that film's Logan and Charles; the claws, the bullet, the limo and the serum link to the right Logan; an item whose name changes no longer prints its raw list under "Held" (live had that too); his last known location is the school.
  *Emblems on files:* the Logans wore Black Panther's (the heart-shaped herb on live); they wear the X-Men's now. Everyone in the Spider-Verse tab wore the Stark suit's spider; they wear the Sony Spider-Men's. Both in `answers_fix.json`, "emblems 28 Dec 2026". Live since `28efff3`. Tests: content, feat, ct58, ct63, ct72, ct85.
- **No chapter on the Archives' egg cards** (Agent File › Classified; owner, 28 December 2026: "Archive in agent file shouldnt have the chspter subtitle anymore"; it was theirs from 15 December, when those eggs waited on a chapter). Same four cards, same order (`EGG_ORD`). Live since `28efff3`. Tests: ct72, ct79, ct80.
- **Nobody is greyed in a Debrief** (owner: "In field report why are some greyd out in active in debrief"). The grey marked people the mission didn't change; it read as switched off. Anyone who changed keeps the coloured pill. Live since `28efff3`.
  Everything else looked at and best left alone, the four indexes' headings included (a tighter one won 18 pixels: not worth it). Tools: `mockup-data/design/` (`mock.js` draws each now and idea, `board.js spec.json OUTDIR` lays them out).
- **D. An audit of content accuracy: done 28 December 2026, live since `28efff3`.**
  First part: who is alive, dead or missing at the end of every title, checked against the Marvel wikis. Eleven files corrected (in `answers_fix.json`, `"q": "audit 28 Dec 2026"`): Mystique, Topaz, Surtur, Eli Morrow, General Hager, Doom's witches, Guang Bo, Fred Dukes, Mobius, Marlene Vistain, Victoria Horton; plus the Fall of Earth-10005's losses, and two log lines.
  Second part: every claim about the newest titles read against their published plots (Brand New Day, VisionQuest, X-Men '97 S2, Born Again S2, One Last Kill, Wonder Man, Spider-Noir, Your Friendly Neighborhood Spider-Man, First Steps, Thunderbolts*, Ironheart, Marvel Zombies, Eyes of Wakanda). Six corrections, in `index.html`:
  Marvel Zombies' Peter, Scott and Katy are **Missing**, not Deceased (`STEP_AUDIT2`, `CASE_AUDIT`): their ends are never shown. ComicBookMovie says so outright, The Direct, Laughing Place and the MCU wiki leave them open; only Wikipedia's summary says "killed", which is what an earlier pass had followed. Don't turn it back.
  Butane was hired by developers clearing room for a high-rise, not for an insurance scam. Peter gives Ned his name and their handshake comes back (Brand New Day's log). The Siege of Little Sicily is 3 January 2028, and One Last Kill's year on the Timeline follows it.
  Checked and right as it was: Archangel kills War, in Rio, on Cable's order. Not checkable, no published plot found: Eyes of Wakanda episode 2, and Spider-Noir's headline about Silvermane surviving an attempt on his life.

1. **Landscape, done, live since `28efff3`.** All 61 pages and dialogs looked at sideways at 832x384 (theirs), and the changed ones at 740x360 and 932x430. Changed: the opening, the path picker and Civil War (`078ef47`); the Log's chapters two to a row, the open one across both; the news two titles to a row; the Timeline's lanes narrower, so names get the room; the Atlas's Incursions wall clear of the zoom buttons.
   Approved before and left alone: the dock rail on the right, Story's side panel, the Atlas's map and list, an open box in one column, the Network's one bar. Tool: `mockup-data/tour/tour.js W H OUTDIR groups` and `sheet.py`.
2. **Only if the owner asks:** another pass on the Watcher's New realities pages ("Well improve them later. Good for now"), and the seven-chapter split of the Multiverse Saga (12 November 2026, undecided).
3. Then the app is done. The owner is tired and wants it finished and fun again: **don't propose new features, new eggs or new rounds of review** beyond the list above, which they asked for themselves.

## The egg rounds, 24 to 27 December 2026 (this was the top part until then, kept word for word)

Everything in it is on main or was turned down, whatever it says of waiting. Its rules are gathered, up to date, in the top part above.

### Starting a new chat

- The owner uploads this file. Work on the repo `rdebraine248-code/mcu-tracker`. Check out the working branch: it holds the source;
  main holds only the built app.
- There are four working branches, always kept identical: `claude/new-session-1xkzvz`, `ccr-5d4aa1b8-sj0vmn`, `ccr-537d906a-oxzbql`
  and `claude/gracious-cray-lhdt2k`. Work on the one your session is given and push all four.
- If the uploaded copy and the repo's copy differ, the repo's copy is newer.
- There is only this one handoff file. Don't make another.
- Read "The owner's rules" and "Designing an egg" below before changing anything. Before touching an area, read its notes in the Reference.

### Where things stand (27 December 2026)

- **main is at `138b7fc`** (27 December 2026, the owner's "Push", in answer to "do you want me to remove the old egg code, run the full test suite and, if everything
  passes, push it all to main?"). Full suite on the split build: 49 test scripts, 0 fails; also compared before and after the clean-up: 24 screens, upright and sideways, not a pixel different.
  Three tests were wrong, not the app, and were put right: ct79's waiting Watcher (he waits for a message that's up, and marking everything watched puts one up), ct79's villains (it stopped looking at the first speck
  of ink), ct81's `look` (it counted screens that are put away). Whistle, Civil War and Damage Control have no test of their own: they were played by hand.
- **`138b7fc`: every egg redone and approved.** All 110 recordings on the review page are marked good (the six egg reviews below). 73 eggs in six tiles (Archives 3, Story 41, Atlas 16,
  Character logs 4, Network & Comms 6, Elsewhere 3), one egg to an index page; the small landscape and "1 title" fixes. **Wherever a note below says of these eggs "not on main", "on the test build"
  or "waiting for push", it's older than this: all of it is on main.**
- **The old egg code is gone from `index.html`** (about 0.8 MB): the new eggs are ordinary functions where they stand, the versions they replaced are deleted with their CSS, and the approved blocks'
  MOCKUP markers are off (`redo-css`, `redo`, `movedeggs-css`, `movedeggs`, `listeggs-css`, `listeggs`; `cxback` and `neweggs` deleted). So nothing needs `KEEP=` any more, and there are no separate
  egg scripts to rebuild from (`raft.js`, `home.js` and the rest named below): edit `index.html` itself. `snapstones` (it hands the test build the six Stones; main never gets it) is the only block left.
- **The launch page is 3.59 MB** (it had grown to 4.48 with the eggs' drawings): `mainsplit.py` now also moves the character logs, the cases, the emblems, the episode tags, the file extras and
  the step audit (`DOSSIERS`, `AT_CASE`, `EMBLEMS`, `EPTAGS`, `FILEX`, `STEP_AUDIT`) into `data.<hash>.js`.
- **On trial, NOT on main: Damage Control's own egg, "You break it"** (owner, 27 December 2026, on finding the page had none: "It does need an egg though forgot about that age you did too when I asked").
  Hold anywhere on Damage Control's page: it cracks under the finger, everything on it comes loose and lands in a heap (real falling bodies, `rubble`), the last letter of the title hangs on and then drops. Three of
  the white Stark drones Damage Control flies in Ms. Marvel come in (drawn live, `DRONE_FRAG`, from Josh Nizzi's Far From Home designs), go over the wreck with their three green lasers, put every piece back in
  its place, weld the cracks shut, and file a report on you: "The Fall of This Page", the next number in the open tab's register, "Rogue agent". About 11 seconds. In `index.html` as three blocks:
  `cleanup-list`, `cleanup-order`, `cleanup` (`KEEP="cleanup cleanup-list cleanup-order"` puts it in a main build). It makes 74 eggs, Archives 4.
  *Checked:* 390x844, 360x740 and 844x390; scrolled down the list; another tab; going back while it plays; the page after it is the page before it; no more than 1.2% of the screen over the flashing limit;
  ct58, ct59, ct35, check.js. *When approved:* the counts in the tests, a ct81 part for it, the full suite, markers off, then main only on a new "push".
- **Next: landscape** (the owner: "landscape gets revisited once the eggs are done"). Known already: the "Generations" heading runs into Close at 360 px; Civil War's title sits over the fighters on small and
  sideways screens; then the indexes and their files, the dialogs, the pills and the eggs sideways. Another pass on the New realities pages only if the owner asks ("Well improve them later").
- **Main before that:** `531053e` (24 December 2026, the owner's "Whatever is fully approved, build and push"). Full suite: 48 checks, 0 fails
  (ct76 then also checked the Supreme Intelligence; ct72's Raft count was 6).
- **`531053e`:** Avengers: Doomsday everywhere it touches (box stories, chapter 11, files and statuses, the Network, the Collection, the
  Atlas, Comms, Damage Control, the Hawkeye, Hulk and Sony Spider-Men boxes); every timeline converges on Doomsday on the Sacred
  Timeline; Battleworld in the Incursion egg (drop a world on Earth-828); the Supreme Intelligence egg in the Raft (its file wears the
  hero you've watched most; hold the ID card, the face breaks into glass streaks; no watch gate), so the Raft has 6; VisionQuest
  episode 8 checked against its transcript; Cal's team in Manitowoc; Doomsday's Kate Bishop Atlas entry on the Manhattan spot.
- **Finishing the app (24 to 27 December 2026): on main since `138b7fc`.** It is the answer to the owner's
  "I want it to be completed" and "I'm not having fun anymore". The newest source is on `claude/relaxed-galileo-ka70k8` (that session
  could push only its own branch, so the four branches below are behind it).
  1. **One Archives tile.** The Compound, the Raft and the Collection share one tile and one pop-up in the Agent File, in story order,
     each card in its archive's colour and naming its place ("Hela's file, in the Raft"). Six tiles, no subtitles on any.
     `EGG_AT` still says compound, raft or collection; `afSecOf` folds them into `archives`.
     Don't offer subtitles again: the owner turned down Boxes, Logs, Heroes, Stories, Watch order, History, Legends, Dossiers, Case
     files, Debriefs and The record.
  2. **No per-chapter quota and no Multiverse requirement.** Both are dropped. The extra chapters have eggs elsewhere (Watcher, Hello,
     Peter., Glitch, Mutant powers, Alioth, Pruned, Glorious purpose, Miss Minutes, Incursion, Battleworld, Menace, Variant).
  3. **(Superseded by 7: the owner dropped all file eggs, so these four are cut.)** Four mocks kept, all in the `keepers` mockup block, no watch gates, each with its Agent File entry: Rabbit in a Snowstorm
     (`fisk`: leave Fisk's file alone and it snows white; a touch ends it), the Aether (`cx-aether`: drag it out of its mark through the
     file, let go and it leaves), the expansion (`ego`: hold Ego's name, his planet spreads through his own connections until Peter pushes
     it back), and Smile (`kilgrave`: hold his name, everyone in his connections comes and follows your finger; let go and they're free).
     The Agent File then has 79 eggs, 15 of them in the Archives.
  4. **Every other mock is a cut, in my verdict** (they fail "one gesture, short payoff, the app acts it out"). Watched: M.O.D.O.K., the
     Orb, the reset charges, Kamala's bangle, Dreykov, Cassandra Nova. Judged on their descriptions only: the rest of neweggs, cxback
     and snapstones. Their code is still in the source until the owner agrees; then delete those blocks.
     Rejected by the owner before this: the Time Heist GPS, Framework, Fury's toolbox, Ultron, the Falcon wings, the Black Panther suit.
     Record file eggs from a build with the Network in it (`out/cand` or the test build), never from a bare `dev.html`: without it a
     file has no connections and Ego, Kilgrave and Dreykov look broken.
  5. **Landscape:** every screen was looked at sideways (832x384). Two faults, both fixed: the four archive lists' filters filled the
     screen (now the search sits beside the universes when there's room, and the list starts on the first screen); and the connections
     drawing was capped by height, so its box was wider than the drawing and the eggs that measure it were off. On live main the dance
     and the reactor can't be triggered sideways at all. `.npweb` is now capped by width, and ct77 checks it on three screens.
  6. **A typo:** files seen in one show over several episodes said "1 titles" (99 Raft files); now "1 title".
  7. **Not answered by any of this: the owner's root issue.** "The raft has like 1,000 files, but only 3 of them have an egg. It's like
     impossible to find ... only having 2 feels empty, having none feels like that page isn't used." The single Archives tile doesn't fix it.
     **Rejected the same day:** a "Classified" row of sealed cards at the top of each archive, naming its egg files (4d36a2d, reverted). Owner:
     "The whole point if eggs is that they are severe [secret] and your just slapping them at the top?" Never list, label, mark or point to
     an egg on its page. **What the good eggs have in common:** the whole place is the way in ("Hold anywhere in the Captain America box"),
     so any file egg is one door in a thousand; the owner's 13 November rule was already "never put an egg inside one file". 
     **Decided the same evening, the rule: one egg for each index page, started from the whole page** ("1 per index page is the only thing
     that would work especially if they [are] started from the entire page or something like that like the character pages"; "I think we should
     stick to page wide eggs and not have any character specific ones because it wouldn't solve my issue of 6 in 1000"). File eggs are moved
     to a home outside the indexes, or cut. **The owner's picks, all built on the test build, waiting for a look and "push":**
     - *Collection's one:* Whatever I want (`knowhere`), the red illusion, third try (the second, torn patches with glowing edges over a heap of
       pieces: "Red illusion needs a lot of work"). Matched to the film's frames (the MCU wiki's `ThanosAppearsWithThe RealityStone.jpg` and
       `Star-Lord, Gamora & Thanos (Reality Stone Bubbles).png`): a flare under the finger, then a matte, smoky crimson that coats each thing before
       it goes, and the same page behind it burnt out, every case in its place with its glass smashed, amber smoke, small fires (bent beams were tried; owner: "take the beams out"). It's painted from whatever is
       on the screen when it's held: any scroll, tab, grouping or search. Then bubbles come up over all of it, packed close enough to hide every
       bit of fire, the real page in each, and pop ("The bubbles dont cover the whole screen as they should to remove the illusion"). Drawn with WebGL
       (`FRAG`, `ruin`, `paint` in the `listeggs` block): both pages are painted onto textures from the live page; no WebGL, or reduced motion, just
       records it. The GL canvas is kept off the page and drawn through the 2D one: on the page, half under the ticker, Chromium clipped it at the wrong end.
     - *Moved:* the dance (`lastdance`) and Is this your king? (`killmonger`) to the Network, from the two names on their pair card, like Civil War
       (`PAIRS`, `pairPlay` in the hub source and the built hub); I'm the Mandarin to Comms, a hold anywhere on the News page
       ("The trigger is too hidden"), with his whole real line, "You know who I am. You don't know where I am. And you'll never see me coming.";
       then the clapper, and Trevor with his hands up, "Don't hurt the face! I'm an actor!" (owner: "add his line as Trevor afterwards");
       the Expo model to the Atlas, Flushing Meadows in New York: Howard's ivory model comes up out of the map, is scanned into a hologram, its ground
       and trees flicked away, its walks stand up as the atom's rings and the Atlas's own pins fly in to ride them ("use the atlas pins"; "atom is
       good but I liked the map of the old one"); the film's order is model, hologram, atom; in the falls T'Challa now knocks Killmonger off the middle and every line turns to him ("tchalla seems to accept
       kilmonger"); the dance's two circles are 26 px (owner on both: "good"); 
       All in the `movedeggs` block; the Darkhold back on Multiverse of Madness's title.
     - *Raft's one:* Prisoner transfer (`breach`, `raftBreach` in `raft.js`). Hold anywhere on the Raft's page. **It's an intake, not a breakout** (owner, 27 December 2026: "It start on ocean, rises
       up (no water on the page) it's not a breakout just an intake. It rises, open, a helicopter lands in, it closes, sinks down"). See the third egg review. The breakout and Ross on hold are gone.
     - *Cut:* The one you admire (Supreme Intelligence), Extremis, The reactor, and the whips ("Cut whips or redesign"; they never earned their place in the Atlas).
     - **Was open** (the Compound has its egg now, Everybody's home, above): the Compound's one, pitched only: the portals (Endgame's battle was on the Compound's ruins); the Accords' home ("maybe
       compound maybe not"; on the Civil War title for now, where it started out); the ceiling's home (now built at Asgard in the Atlas, Claude's pick, waiting for a yes). On main it's
       still in Hela's Raft file: a push moves it.
     - Smile and Avengers… as page eggs were not approved and are gone.
     **"Another whack" (owner, 24 December 2026, "This a good designer"; blocks `redo-css` and `redo`, which override the old functions), on the test build:**
     - *Hela's ceiling* (`hela`, `helaCeiling`): hold Asgard in the Atlas's Cosmos, after Thor: Ragnarok. Gilding runs over the map until it's the painted ceiling
       (the film's city in its ring, the Bifrost, the owner's Odin between his sons); her blades hit it, it falls in plaster and the real ceiling is behind it, Hela
       at Odin's side with Mjolnir ("breaks away to reveal the real ceiling not just nothing"); then he paints it over. A spear is kept straight through the aging
       (`keep`, `FRESCO.kept`; "The spear is the jagged").
     - *The ten rings* (`tenRings`): same start, tap one of the ten along the top of Shang-Chi's box. Blue whip and coil, the circle turning gold, one blast, home.
       The page stays paper (`RINGDARK = false`): **"Rings is good"** (owner, 25 December 2026).
     - *Loki's tree* (`lokiGrab`): same start, hold and pull up to the title. The threads, then Yggdrasil out of them.
     - *The waiting Watcher* (`openCosmos`; not an Agent File): leave the app alone 90 to 120 seconds. Space behind the page, then What If...?'s silhouette of him
       (measured from a frame), **behind the page's text and cards, never drawn over it** ("need to be in the background not drawn over"), on every tab, the Network's
       page too; he moves a little if his eyes would land behind a card. The sky's drift settles and never starts over. The other Watcher egg (other realities) is as it was.
     - *Alioth* (`alioth`, from the show's frames): same start, hold anywhere in Pruned Characters or Pruned Timelines. Rebuilt on the owner's word ("smoke circling in
       doesn't make story sense... come towards the screen", "doesn't suck anyone in, it should kill them when he comes towards the screen", "a skip"): a storm far
       off in the haze rolls at the screen behind the titles, eyes and jaw come out of it, he charges through the page and every title he touches burns red and goes to
       ash. No cut: his throat fades to red lightning inside him, then the green enchantment, and he parts. A small copy of his smoke's depth, read back each frame,
       says which titles he has reached. 6.2 seconds. `AQ` lowers his detail by itself on a slow phone.
     - **The batch** ("Do a bunch at a time", 25 December 2026), each from the film's own frames, the page itself acting it out, same starts as before. Clips sent, not
       yet answered:
       - *Daredevil* (`radar`; tap a heartbeat on his name): the world on fire. Black; each beat rolls out from the name and what it touches burns and dies down;
         two beats, then his sight goes. 3.4 seconds. The whole page burning at the end is cut ("don't do the final full burning effect").
       - *Strange* (`strangeRunes`; double-tap the rings at the top right): Kamar-Taj's seal (two squares crossed, seven small seals, the star) opens over the page, and
         the page turns and folds in rings like the Mirror Dimension, then winds home. 4.7 seconds. The rings turn slowly on purpose: a full spin flickered over a
         third of the screen.
       - *The Quantum Realm* (`quantum`; spread two fingers, like zooming in): fourth version, on the owner's idea ("it zooms in and in and in... all the way down to
         atom... until it goes back"). The first three (a tour of microbes, dots into balls, the page shrinking) had no familiar things for scale. Now: the words grow into giant type,
         an ant walks in, paper fibres and ink, a water bear, finer fibres, molecules, one atom, the red-gold realm; on the way back the realm shrinks to a speck in the ink.
       - *The Sony Spider-Men's five* (`villainX`; hold anywhere, one a hold, unseen ones first): **"All the spidermen one are good"** (owner, 25 December 2026).
         *Doc Ock*: four real 3D arms over the edges; one takes a title, shakes it and throws it. 4 seconds.
         *Goblin*: the 2002 balcony. The bomb rolls in, its eight lights count, the blast turns the titles to bone outlines, then ash. 4.3 seconds.
         *The Lizard*: he's under the page. Four claws come up through the paper and tear down it, and he puts his eye to the hole, finds you, and goes. 4.3 seconds.
         Not scales growing over the page: that was the first try, "appearing like green magic doesn't make story sense". Nothing on the page may change by itself.
         *Sandman*: everything written is sand (64,000 grains, each a speck of a letter): it runs into a heap, the heap gets up as a twisting storm that fills the
         screen, and it settles back into the words. 4.8 seconds. No face: the first try was a giant sand face ("Sandman looks very bad").
         *Electro*: the titles' own light runs out along the lines until the page is black, and the lightning is all there is to see it by (what's near a bolt
         lights up); it lets go and they come back on. 4.1 seconds. No man in it: "don't want electro to be a body egg just his power".
         The lesson for the rest: no drawn people. What a character does to the page, not a figure of them.
       `pageSheet()` paints the open box onto a canvas (as printed, its lines alone, worn to bone, or only the words or only the paper's marks); `glEase()` draws coarser when a phone can't keep up. None seen on a real phone yet.
     - **The second batch** (25 December 2026), same boxes and gestures as before, all on `pageFx()` (paints the open box to a texture, runs one shader over it; a step returns a
       function to draw on top, `true` to stop unrecorded, `"end"` to finish; `step.post` draws your own shapes on the same GL canvas and `K.back()` hands it back).
       *Hawkeye* (Kate's arrow, the Pym arrow, the giant one slams down where you held) and *Captain Marvel* (her name flies up through the clouds to space and lands back): sent, the owner had
       nothing to say about them. Her flick asked for 64 pixels above a name that sits about 44 from the top, so on a phone with no notch it could not be started, on live main too: it now asks
       for what room there is. The other four came back with notes and were redone the same day (clips sent, not yet answered):
       *Cap's shield*: "why does the star pop in at the end and isn't present the entire time?" The spin was blurred until the star was a grey smear. It spins slower and the star is there throughout.
       *The Mind Stone*: "weak and idk why the whole screen cracks". Nothing on the page cracks now, only the stone, as in Infinity War. Two fingers pour red into it, it holds, then breaks: 46 pieces
       of amber glass (`mindGlass`, a crystal really cut into cells that fit together) thrown at you, the light takes the words off the page, and then what happens next in the film: the Time
       Stone's green bands, and all of it runs backwards until the stone is whole. Everything after the break is drawn from one clock, so backwards is just that clock running back. 7.1 seconds.
       Letting go before 3.5 seconds stops it, unrecorded.
       *The Uni-Mind*: "not as grandiose ... the original version was like the user was making the illusion as an Eternal". It's theirs again: gold lines run out of the finger into rings eight deep and
       past the edges of the screen, each title sends its threads to the hand, and it follows the finger for as long as it's held (28 seconds at most). Let go and it bursts out past you.
       *The web*: "it was originally you being Spider-Man thwipping whatever you wanted as quickly, and now it pulls the page as though it's made of jello". The page no longer moves. A double-tap
       starts it, then every tap is a web, one hand and then the other, no two alike; they stick to the page and dissolve 2.7 seconds after the last. Taps don't tick titles meanwhile; Close still closes.
       **The lesson:** if the old egg had the user doing the thing (making it, firing it), the redesign has to keep that. Better pictures that take it out of their hands are worse.
     - **The third round** (25 December 2026, not on main, waiting for the owner). *Cap's shield is fine* (their words): leave it.
       *The page behind shifted when an egg started* ("like another version of the page sits on top. It's noticeable in cap when the dots change"). True: the painted copy didn't match. Now
       `cssBg()` paints the box's real background and `pageSheet()` puts every word at its true spot (the hand-drawn `PAPER` patterns are gone, so is the Quantum Realm's own `dots`), and `pageFx()`
       only draws what differs from the real page. A shader says what's solid by raising the global `So`, or the page's words show faintly through it. New egg on `pageFx`: set `So` where something covers.
       *The Mind Stone* ("too quick with the end and disappearance. The emotions of the scene doesn't land"): same stone, new clock. After the break the glass hangs, then it's gone with every word on the
       page but the first name in the title, alone on an empty page for about two seconds; then a slow rewind and a slow way home. About 11.7 seconds with the hold (3.5 of it).
       *The Eternals* ("messy and not beautiful and geometric"; then, of a lace of equal circles, "looks nothing like eternals designs"). Now it's the app's own three original drawings (still in the live
       `eternals()`) made into one figure the size of the page: circles inside a circle resting on one point, a crown of seven, one line straight through, two great circles touching it, and orbits with
       smaller sets riding on them. What makes it theirs: few lines, very different sizes, lots of dark, everything that meets meets exactly. No repeating pattern. Waiting for the owner's word.
       *Spider-Man's webs*: every web is a double-tap on an empty spot, always; a single tap is the page's own even while webs are up ("Spiderman should always just be double taps because how else am I
       supposed to interact with the page").
       *Battleworld* ("needs fixing", they didn't say what). Found and fixed: words printed over the map's names, about two dead seconds after the blast, a flat planet, names coming back over it. Now the
       names step out while it plays (`.bwon`), the count runs down one by one, and the planet is round, lit and turning, a country for each broken world. Code: block `redo`, from `BW_BOOM`.
       Run ct79 on the BUILT app (`mockup-data/out/cand/index.html`), not the source: the source has no villain data, so the Raft part fails there.
     - **Looks approved by the owner, leave them alone** (25 December 2026, "11-17 good", from the numbered list): Alioth, Daredevil, Doctor Strange, the Quantum Realm, the Raft's breakout, Hawkeye,
       Captain Marvel. Approved before that: the red illusion, the dance, Is this your king, the Mandarin, the Expo, Hela's ceiling, ten rings, Loki's tree, the Spider-Man villains, Cap's shield, the
       waiting Watcher. Battleworld ("Battleworld good"); then "18-22 are fine I think", and "22 was a typo": the Mind Stone, the new Eternals and the webs by double-tap are fine, Bifrost is not. A look approved is not a push approved.
     - **The owner's next picks** (25 December 2026): Bloodstone, the X-Men's powers, Doom, Assemble, Heads-up (Iron Man), Fantastic (Fantastic Four), Goose, Miss Minutes. "Maybe all/most of the atlas
       ones too": Bifrost, Sokovia, Titan's moon, Tiamut, Dormammu, Witches' Road, the Duat's scales, Battle of New York, the jump point. The eight are redrawn (below), the Atlas ones are next.
       Their notes on the way: "You're not looking at reference content anymore?" and "Don't start half assing these anymore". So for every egg: look up how the light and the material behave
       (stills and the effects teams' interviews) *before* finishing it, look at it, fix it, look again. References are only for behaviour (what fire does, how a hologram glitches); every shape is the app's own.
     - **Latest round, 25 December 2026 (not on main): Endgame, the sling ring, Thor, Variant.** *What they said of it:* "The sling ring kind of bugs when it first appears. Will that be fixed on implementation? Other than that, and the rest are good." So **Endgame, Thor and Variant are approved: leave alone.** A look approved is not a push approved.
       The ring's bug is fixed (below) and waits for their look. *What they said of the round before:* "These are bad." Endgame: "A just pops in which is not great and distracting then the pan towards it at the end is too slow now."
       Sling ring: "I like that unlike the original one you actually see the landing screen but why is the portal ring wobbly and just fire with no sparkles? I prefer mine but when I use it it skips frames every time." The check-in: "I can't even tell what it's supposed to be without you telling me. It's just the names then it's the names as squares then they all disappear."
       "Try thor and maybe variant if you understand that variant is supposed to be branching timelines of the character into variant timelines." Moon Knight was not picked: leave it. **Where this paragraph and the older ones below disagree, this one is right.**
       *On your left* (endgame.js): **the A is not in the charge at all any more.** The field is only the people. As the last of them go by, the view lifts and the A comes down into it from above, and fills the screen; that's the dark. The lift is 2.3 seconds (`UP` `GO` + 850, `TOP` + 2450, `HIT` + 3150; `ONLEFT_MS` 10260): 1.4 was "too quick and harsh", 3.8 was "too slow".
       *The sling ring* (sling.js): **the owner's own ring is back**, clean, round and made of sparks, as in the films; the wavy fire was my choice and wrong. The real Atlas is still what's through it. *Why theirs skipped:* it blurred every line again on every frame, and the whole Atlas was built in one go just as the ring opened. Now the ring is one small shader (`SLV`, `SLF`), the Atlas is built a piece per frame while you draw
       (`slingAtlas`), and what can be made ready early is (`slingWarm`, called as the first circle closes). Don't put a canvas blur back in it.
       *The bug "when it first appears":* the opening ring's picture was painted on the same canvas as the circle you drew, so for a moment your circle blinked out and a stray ring sat in the top left corner; and the ring, its sparks and the map went by different clocks, so there were two rings or a black gap. Now what was on the canvas is put back in the same breath, and as soon as the Atlas is built (a tenth of a second or so) the ring is drawn
       on the same clock as the map inside it. **Building for real would not have fixed it: the test build runs the same code.** Look at new motion in real time too, every picture the browser really shows (`cast.js` in the session's scratch), not only on the made-up clock of the clips: a one-frame fault doesn't show on a contact sheet.
       *Worthy* (`worthy`, thor.js): same rule, same gesture, same lines. Worthy: the hammer printed on his page turns solid, strains, tears off into the storm, comes back spinning and stops dead in the middle of the screen; the rule he's known by lights up; a bolt hits the hammer and runs along every title in his box, lighting each one you watched to earn it; it flies home and is the print again; then the line. Not worthy: his name shakes as
       before and now the hammer strains with it and doesn't move. The hammer is the app's own emblem made solid (`thorMesh`), the lightning is drawn on the 2D canvas over it (`zap...`).
       *Variant* (`mapVariant`, variant.js; Log, Paths, hold a name): **it's that person's own timeline, and it branches into their variants' timelines.** Everyone else's lines go dark, theirs pulls straight across the screen and splits, up to six branches, each named with who they are over there, straight from their own files here ("An inventor in a world of 1602"). Then each branch is pruned from its tip, and the one line goes back where it was. (The old one
       crossed other people's lines and named nobody.) `variantsOf(name)` finds them: same name, another world, **only from titles you've watched**, so it can't give anything away; `VAR_MORE` adds the ones who go by another name (Sylvie, King Thor, Sinister Strange). A different handful each time if there are more than six. Werewolf by Night and The Watcher have no variants on file, and a `[ CLASSIFIED ]` name isn't known yet: they get branches with no words.
       *The Compound has its egg: **Everybody's home*** (26 December 2026; the owner on the two tries: "Photo bad home good"). The group photo and the check-in are **out of the app**, completely. Out before anything was built: the attack on the Compound ("a lot of major eggs for those two. No?"), the Void and Ultron ("Not the void. Maybe not a movie moment then but a compound moment"), and the jet heading out, which wasn't picked.
       **Rules out of it:** spread the big page eggs over the films, and count what a film already has before pitching. The Compound's egg is something the place itself does, as the Raft's is (a prison: they break out), not a scene from a film. Most of the page is people with no powers (Christine Everhart, Happy, senators), so an egg where each file shows what its hero can do doesn't work.
       *How it plays* (home.js in the `redo` block: `everybodyHome`, `HOME_FRAG`; started by `PLAY.cp` in `movedeggs`; id `home`). Hold anywhere on the page, half a second. The page goes dark but for the file under your finger, and that file's a lit window: its badge leaves the card and hangs in the window. The view pulls straight back, then up over the roof of the building across the road, and round; the windows beside yours carry the badges of the files beside yours in the list.
       By the end it's the whole Compound at night, one lit window for every file on the tab (counted: 714 lit on all five screen sizes, the rest of the windows are dark here and there), and the A's on the roof and the wall light last. It stays as long as you hold. Let go and they go to bed, farthest first, until yours is the only light left, with its glow on the grass; then you drop back in through it onto the page.
       *The place is laid out from the owner's own picture of it* ("Does it need editing to make it look like the building of the mcu"; yes, it did: it had been one long house and some plain boxes). **Measured, not eyeballed:** the picture's camera was worked out from the corners of the long building (looking down at 32 degrees, from the hangar's side), and everything else was read off through it, in units of one floor. The long white building is 46 by 11, 4.2 times as long as wide: the A near its open end,
       four short roof panels, four long ones, a small A on the wall, plain wall at both ends. The hangar's end is open and lit, two jets on the paving outside (our own shape, `jet`). Across a narrow road with a crossing and lamps: the angular building round its courtyard (`PG`, fourteen corners; two of its five roof planes lean), standing on pillars, with the ridged glass hall in its side. Behind: the low buildings round a yard past a field, the bend of the river, firs in rows, woods to the hills.
       Two things are different on purpose: the long building has four floors (the picture has about three), so there are enough windows for every file; and it's night, with the last of the evening behind the hills. The windows' on and off times are a small picture (`LT`), one dot a window.
       Looked at on 390x844, 360x640, 432x900, 844x390, 1280x800 and scrolled down the page. ct80 part `compound` runs it with a real finger: by status, by team with every group shut, a search that finds nobody, a hold of eight seconds, a tap still opens a file, a swipe still scrolls, the page the same after, and motion off. Flashing (limit 3): 1. Not tried on a real phone yet.
       Flashing, measured on the clips the strict way (limit 3): Endgame 2 (red 1), the sling ring 1 (red 1), Thor 1, Variant 0. Tests: ct80 has parts `worthy` and `variant` now.
     - **Level 7, the hangar, in one shot (26 and 27 December 2026; on the branch, NOT on main; waiting for the owner's look).** The rule, as the owner asked ("cut the file and still have security clearance approved or denied based of a level reached in app"): swipe the hazard stripes in the S.H.I.E.L.D. box, swipe the card, and the reader reads the level on it (`xpLevel(xpOf(A), A)`). **Level 7 (Top Secret) and up is let in; below it "Access denied, Level 7 and up only, You are Level N"**, whatever they've watched. The file is cut completely: nothing to read, nothing to close. The doors part, the scene plays, the doors shut on it and the page is exactly as it was; that files the egg. A tap leaves early and still counts. With motion off: one still picture, a tap closes it.
       *The owner's notes on the first hangar, and what each one changed:* they picked the hangar over the beach ("makes no sense to me"), so **the T.A.H.I.T.I. beach is cut, don't bring it back**. "do the roters spin?": they did, but as a soft blur seen edge-on; now there are seven blades with yellow tips in every fan and you look down into them from behind. "it should be a single cinematic scene because its a reward": no cut and no white-out, the view stays behind the ship from the hangar floor to the open sky. "The clouds are also messed up": redone from photographs taken out of airplanes, white where the sun gets them and blue where it doesn't, with the sea in the gaps. "No pay off?" and "why is it limiting off? For a mission.": it has one.
       *What happens (`l7Hangar`, 11.6 seconds, times in `E`):* the alarm turns red in the dark; the roof opens, the arms let go, the fans wind up; the ship lifts off and the view goes up with it, out through the roof and the clouds. Then somebody calls: a flare climbs out of the clouds a long way off and opens into a hero's own emblem, burning in the sky. The ship comes round to it, leaning into the turn, its engines light, and it goes, straight for whoever it is. Doors.
       *Who's calling* is a different one each time (`L7CALL`: the Fantastic Four, the Avengers, Thor, Iron Man, Spider-Man, Doctor Strange, Daredevil, Black Panther, Shang-Chi, Moon Knight), drawn from the app's own emblems (`l7Flare`). The flare that writes a sign in the sky is from the comics: it's how the Fantastic Four were called in their first issue. Cap's shield, Ms. Marvel and Ant-Man are left out because their emblems don't read as fire.
       **The Hydra attack is out ("The hydra attack looks bad"), and the jet with it. Don't bring them back.** The owner's words for what it does now: "Hanger flies up and then dramatically goes off to the mission or hero summons to its being sent to."
       *Rules it follows:* the ship is our own design; no people. **Lesson: the owner doesn't want written pitches or multiple choice ("Not gonna read. Reference look up a d draft and show always"). Look it up, draw it, show it.**
       *How:* sources `l7kit.js` (a small WebGL2 engine: solid shapes, shadows, a block of billows, smoke and flare cards, glow), `l7b.js` (the ship, the bay, the sky, the materials) and `l7b3.js` (clouds, fans, the paths and what happens when), in the redo block just before the door itself. The camera paths are `CAM` and `LOOK`, one pair for tall screens and one for wide. The clouds are worked out as a distance to their skin, in meters, so a ray can stride through clear air. A phone that can't keep up gets a softer picture rather than a slower one (`less`). No WebGL2: the doors open on the dark and shut; it still counts. When the real functions go in, delete with the old code: `KFILES`, `kOpen`, `kidx`, `kfile`, the `.kfile`/`.kx` css and the old `keycard`.
     - **The sixth egg review (27 December 2026, the newest; on main since `138b7fc`). All 110 eggs on the review page are marked good.** Everything from the fifth was good except New realities, and only that was changed. **Where this disagrees with any entry below, this is right.**
       *What they said:* "They cant be checked out of order. I mesnt more fun in the design of the page and background just a bit more to kajr them unoque to the character". So the list jokes were the wrong reading and are out: every list is clean, with empty boxes, and Close says Close (Kidpool's says NOPE, it's his page). **Never tick, strike or decorate a list on these pages.**
       *What's there now (`realmback.js`, new; `REALM_BACK`):* each of the thirty pages has **one background that fills the page and could only be that character's**, drawn faint in the page's own colors so the list still reads, the way the app's own pages do it (Spider-Man's web, Strange's rings, Moon Knight's bandages). Agatha: ribbons of purple magic. Captain Carter: the Union Jack. Hercules: a fluted marble column. Strange Supreme: dark crystal. Hydra: tentacles. Star-Lord T'Challa: a star chart with his route. Mighty Thor: the hammer's broken pieces and the light between them. Killmonger: his rows of scars. The Hydra Stomper: riveted plates. Howard: campaign rays. Infinity Ultron: a ring for each stone. Beta Ray Bill: a band of crackling energy. Queen of the Dead: ribs. The Hulk: a pulse that climbs down the page. Zombie Cap: a torn flag. Black Knight: chain mail. Spider-Man, Survivor: an old torn web. Squirrel Girl: acorns and leaves. Party Thor: disco lights. Nova: speed. Nebula: light through a blind. Ultron: rows of red eyes. Hela of the Ten Rings: dragon scales. Moon Girl: footprints. Kahhori: her spiral, across the page. Midnight Sons: a page burning at the edges. Storm: wind. House of M: iron filings round a magnet. Blade Knight: black wrappings. Kidpool: crayon doodles in the gaps.
       A new page needs its own, one idea and no more, and it can't be another page's in a new color. Still true: one mark, no bottom art, not busy.
       *Their last note on it:* "Well improve them later. Good for now. Hydra emblem a little embarrassing though so touch that up and its good". The old one's heads looked like ducks. My first redraw (five vipers) missed the point: the owner sent the real Hydra emblem (the skull and six tentacles in a ring) and said "Use this for the emblem instead", so that is what it is now, traced from their picture, in the page's own green. The tentacles stay below it on every size of screen. The thirty pages may get another pass later, when the owner asks.
       *Checked:* all thirty pages looked at at 390x844, 360x640 and sideways (844x390), no errors; the egg recorded from its real hold and watched; flashing 0 (limit 3). Both pages an egg needs are painted before the glass breaks, so a slow one can't make it stutter (the slowest, Midnight Sons and Kidpool, took about 0.14 s here). On the built app: ct82 (all six parts), ct79 raft and loki, ct81 shatter and tbolts, ct39, ct46, ct50, ct51, ct56, ct60, ct61, ct70, ct72, ct77 and `tests/check.js`, all passing. **Not run:** the full suite (it runs once, right before the push to main), and nothing has been tried on a real phone. **Not on main:** nothing goes there without the owner's explicit "push".
     - **The fifth egg review (27 December 2026; on main since `138b7fc`; good, except New realities, changed again in the sixth, above).** Eighteen marked: 15 good, 3 to fix (Ultron, the Tesseract, the thirty New realities pages), plus one condition on the Uni-Mind. Only those are changed. **Where this disagrees with any entry below, this is right.**
       *Ultron (`s_ultron.js`):* "Ultron too close. The xap doesnt feel any impact. Not a huge fan of the shape of blue and red together with the stone." J.A.R.V.I.S. now stands across a clear gap from the finger (below it, above it, or to the side when the screen is wide, wherever there's room). Five bolts (`HITS`, `POW`, `ANG`), each on one spot of him: he's knocked back on a spring, dented, loses pieces, light lands on the page round the hit, a moment's stop on the first and the last (`clock`), and the last one bursts him. The page itself never moves. Then what's left of both straightens into the Mind Stone's own cut, red along its edges and blue inside its faces: the edges and faces are read straight from `mindGlass` and turned the way the Stone is turned (`cut3`), so the lines and the glass fit. That's what the owner's first version did with the red. It fills with gold and goes into the finger. Hold about 3.6 s; let go sooner and Ultron wins; about 7.7 s in all.
       *The Tesseract (`s_tess.js`):* "The beam just dissappears instead of being fully sucked in": after the cube is gone the beam's own tail lifts off and runs up into the door (`Bt`), all of it in by `IN`, and only then the door shuts.
       *New realities (`realmfun.js`, `REALM_FUN`; **out since the sixth review**, it was the wrong reading):* "Its what I meant exactly but it could be just a LITTLE more fun since theyre not real ya know." The pages are the same. Each has **one small joke in its own list**, and its Close button is in their words (Hydra cuts off one Captain Hydra and gets two; Ultron has ticked his own list; Magneto's magnet has pulled the boxes off the rows; somebody's bitten the zombie page). A new page needs both, and no more than that: one joke, in the list, readable at a glance. `pre` changes the page before it's painted, `fun` draws on it after, `rows` changes the list.
       *Uni-Mind (`uni.js`):* "Good if the speed of the drawing of all three are like this": all three are drawn at the second one's speed (one `PACE`, 5.6 s).
       *Asked, and the answers:* the skip in Bringing them back was only in the videos. They'd been recorded in two halves, and the page jumps at the join; run live at real speed the page moves evenly and glides to a stop. **Record a scrolling egg in one piece.** Black Widow's timing is the same as before: `vormir` is the same code as on main, letter for letter.
       *Checked:* every changed egg recorded from its real gesture and watched, Bringing them back in one piece on the three pages that scroll; flashing 1 or less for all of them (limit 3). Ultron looked at at 390, 360 and sideways, held through and let go early; all thirty New realities pages at 390, 360x640 and sideways, no errors. On the built app: ct82 (all six parts), ct79 raft and loki, ct81 shatter and tbolts, ct39, ct46, ct50, ct51, ct56, ct60, ct61, ct70, ct72, ct77 and `tests/check.js`, all passing. **Not run:** the full suite (it runs once, right before the push to main), and nothing has been tried on a real phone. **Not on main:** nothing goes there without the owner's explicit "push".
     - **The fourth egg review (27 December 2026; on main since `138b7fc`; mostly good, the rest changed again in the fifth, above).** Fifteen marked: 4 good (Variant, Hydra, the first Uni-Mind drawing, the Snap, which had a "but"), 11 to fix. Only those are changed. **Where this disagrees with any entry below, this is right.**
       **The lesson, in their words:** "You completely changed the total intent of the egg instead if fixing the other one? The hell?" A note about one part of an egg changes that part. Start from their own version, keep its story, and fix what they said.
       *Ultron (`s_ultron.js`):* their own egg again, with J.A.R.V.I.S. in it ("Dont forget jarvis the blue one... Uktron hurts jarvis and the code that ultron, jarvis, (dtark and banner) plus mind stonr made vision"). J.A.R.V.I.S. comes up, a globe of blue rings; red Ultron wakes under the finger, strikes him and breaks him up; keep holding (3.2 s) and the Mind Stone lights in the middle, the blue comes back round it, Ultron's threads are laid out in seams, all of it turns gold, and that's Vision; it goes into the Stone and the Stone into your finger (6.75 s). Let go before that and Ultron wins. The owner calls J.A.R.V.I.S. the blue one; in the film it's the other way round, and the app follows the owner.
       *Black Widow:* their original (`vormir`), untouched; `s_soul.js` is out. *Black Panther (`s_power.js`):* their original (`chargeStart`, with its own small shake) plus the suit's weave in the light; no blows, no squares. **Keep both originals when the old code is cleaned out.**
       *The Snap and its undoing (`s_snap.js`):* one ash for both, and one is the exact reverse of the other: they go to fine ash and smoke from one side, and smoke gathers back into them. No hard pieces. The last stretch glides (what a whole-pixel scroll leaves over is made up with a transform), so it doesn't skip as it stops. The hole somebody leaves is filled only as far as the gap to the next row. **The Network has the same ash now:** its `dzPaint` hands the app each person and how long they've been gone, and the app draws them over the floor (`snapAsh(frame)`), 2.95 s each way; nobody is drawn over the header. Without WebGL they fade.
       *New realities (`realms.js`):* all thirty pages are the app's own page now ("they dint look like how they would look if they were actual real ones. Mine never ir rarely have bottom art or busy busy pages"): flat paper and a thin edge, one 8 px strip on top, one faint mark top right, the title in its own type, Character log, a short quote, the bar, the rows. **No bottom art, no texture you'd notice, one mark.** The table is `REALM_PAGE`. The quotes are ours, not from any film or comic. Kidpool is the same layout in crayon. A new page has to look like it could be approved as a real one.
       *Small ones:* the Raft's foam is one steady sheet round the walls (`raft.js`); Redacted's files drop into the folder from the top (`s_tb2.js`); nothing is left over after the Tesseract goes (`s_tess.js`); Loki's tree glows steadily and the light spills off the leaves and branches (`loki.js`); the second Uni-Mind drawing takes 5.6 s and every line eases in and out (`uni.js`).
       *Checked:* every changed egg recorded from its real gesture and watched; the Snap and its undoing on all four screens; flashing 1.5 or less for all of them (limit 3); the end of the undoing measured frame by frame (it slows evenly to a stop, no jump back). Looked at on 360 px and sideways: Ultron, and the 30 pages of New realities (390, 432, 360 px and sideways). Passing: ct82, ct79 (raft, loki), ct81 (shatter, tbolts), ct39, ct46, ct50, ct51, ct56, ct60, ct61, ct70, ct72, ct77 and check.js. Not run: the full suite (once per push), and not on a real phone.
     - **The third egg review (27 December 2026; on main since `138b7fc`; mostly good, the rest changed again in the fourth, above).** They marked 25 of the changed eggs: 14 good (one with an addition), 11 to fix. Those are changed; nothing else is. New realities, its thirty pages and the first Uni-Mind drawing were left unmarked. **Where this disagrees with any entry below, this is right.** Everything was looked up again before it was drawn.
       *The Raft (`raft.js`, now "Prisoner transfer"):* open sea at dusk and nothing on it; the prison comes up slowly with the water running off it, the roof slides open, the helicopter comes in low, circles once and goes straight down inside, the roof shuts, it sinks. One shot, about fourteen seconds, all by itself after the hold; none of it is on the page. It counts when the helicopter is down.
       *Uni-Mind, second drawing (`uni.js`):* the ring flower was "too much like a mandala and not like eternals"; it's the armor's own lines now, big sweeping arcs with small rings strung on them, uneven on purpose. *Variant (`LIVES` in `variant.js`):* every branch is titled by who that life is (Superior Iron Man, Stark of Sakaar), never by an event; the line under it says what happened. A name that's too long shrinks a little, then takes two lines.
       *Redacted (`s_tb2.js`):* every photo is the same plain head and shoulders, no faces. Sentry has his emblem. *Hail Hydra (`s_hydra2.js`):* the scan stays on the bar code and the agent number never changes; "Access granted" and then "Compromised" stand on their own line above it. Damage Control's index is taken over too once it's listed. *The tree (`loki.js`):* a small World Heart, gold, beating in the middle of the trunk where he sits. *The Tesseract (`s_tess.js`):* the door stays open until the last of the cube is through.
       *Ultron (`s_ultron.js`):* one story instead of three. Hold his title and the blue gem comes up under your finger; it cracks three times from your finger's side with gold getting out, the shell breaks and the gold stone was inside all along. Let go before it breaks and he wins (`ultronWins`). The blue branches and the turn into Vision are gone. *Black Panther (`s_power.js`):* the suit takes the hits: blows land around the page, the panels light where they hit and the light runs to your finger; let go and it all goes back out at once, bending the page. No shake. *Black Widow (`s_soul.js`):* the glow after the fall is Vormir's evening now: the eclipsed sun, red cloud, still water; the orange fills it and closes to the stone.
       *The Snap and its undoing (`s_snap.js`):* the page never jumps. White covers the change of page, it's still for two seconds, then the view drifts slowly down the page and each of the lost goes as it reaches them: ragged flakes from one side, curling to ash and carried off. Undoing it drifts back up and the pieces come home. The dot that says there's something new goes and comes back with its card. Same on Characters, the Compound and the Raft; the Network keeps its own dust (only the white is new). No WebGL: the old dust. Motion off: it just happens.
       *Checked:* every changed egg recorded from its real gesture and watched; flashing 1 or less for all twelve (limit 3). Looked at on 360 px and sideways: the Raft, Uni-Mind, Ultron, Black Panther, the Snap; Black Widow sideways; Hydra and Variant on 360. New test: `ct82.js` (Ultron both ways, Black Panther, Black Widow, the Snap and its undoing on four pages, motion off). It found that with a mouse the Power Stone let go by itself as soon as the light covered the page; only lifting the finger or the button counts now. ct79 `raft` is rewritten for the intake. Passing: ct82, ct79 (raft, loki), ct80 (variant, line), ct81 (hydra, tbolts), ct39, ct46, ct50, ct51, ct56, ct60, ct61, ct70, ct72, ct77, check.js. Not run: the full suite (once per push), and not on a real phone.
     - **The second egg review, and the Infinity Stones (27 December 2026, second-last; on main since `138b7fc`; waiting for the owner's look).** They marked the 39 changed eggs: 21 good, 17 to fix, and sent five more notes while it was being done. All of it is changed; nothing else is. **Where this disagrees with any entry below, this is right.** Their loudest point: "You reference for every egg. I dont know why you sometimes don't its really annoying". Look first, every egg, every redraw.
       *New York (`ny2.js` the city and tower, `h_ny.js` the scene):* the tower is the film's own shape now (ribbed on one side, cut away in one long curve that opens out to hold up the round landing deck, a glass front leaning on it, the blade up to the top). *Bifrost (`o_bif.js`):* made of colour side by side, only a thin thread of white. *The Raft (`raft.js`):* the prison itself, out at sea in a storm; it surfaces, the lid blows, they get out as streaks of what they are, and Ross waits on the line. *Level 7 (`l7/l7b3.js`):* one scan, no second light, for yes and no both; the flare climbs, bursts into the emblem, burns and drifts off as smoke.
       *The Uni-Mind (`uni.js`):* three drawings, one of them at random (`uniBag`: every one gets its turn before any comes round again). It stays a moment, then goes to gold dust from the middle out; it never undraws. *Loki's tree (`loki.js`):* **nothing is a tree until the finger lifts.** While you hold, the timelines come to your hand; let go and they wind into one, and Yggdrasil grows out of it like the show's (thick twisted trunk with the light inside, wide roots, a full crown). *Awesome Mix (`s_groot.js`):* it sways, no hit on the beat. *Hail Hydra (`s_hydra2.js`):* every word on the page changes sides, the six buttons at the bottom included.
       *Bringing a timeline back (`s_prune.js`):* joins, shines once, done; the line is straight the moment it's back. *The Mind Stone (`mind.js`, Wanda & Vision):* the break plays backwards, piece by piece, crack by crack. *Doctor Strange (`runes.js`):* no extra layer, no stop, and every line of the second circles spins in. *Redacted (`s_tb2.js`):* letter paper in a manila folder; the folder closes, takes the stamp and goes. *The ten rings (`rings.js`):* five against five at the gate, loose fire between them, the blue ones change sides one by one. *Cerebro (`mind2.js`):* the last dot is there from the start, so you can find it. *Doc Ock (`ock.js`):* the top pair tears one title between them; the bottom two work alone, each grabs one and throws it.
       *New realities (`realms.js`, built from `rl/*.js`):* thirty pages, and none is a recolor. The fifteen What If ones have their own marks, borders and artwork now (owner: "boring in design and just alt color changes... They should be basically as well designed as the actual ones"), and fourteen are pages a character would have had with Iron Man's treatment (Agatha, Hydra, Ultron, Hercules, Squirrel Girl, Beta Ray Bill...), with titles from real comics and ticks in order; Kidpool stayed. Out: the toy-brick Avengers and the wild art styles. **To add one, give it its own mark, border and art, and check every title against a published source.**
       *Variant (`variant.js`):* `LIVES` holds 203 lives they could have had, for all 33 names, each one written for that character; it no longer reads the files (that gave Fury doing Fury's job). A life can carry a third entry, the title it waits for. On a narrow screen it shows fewer branches instead of letting words touch.
       *The stones:* they were left out of the first review because it was built from the Agent File's list of eggs, and the stones aren't in it. **A review of the eggs is `EGGS` plus the five stone eggs, the Snap and its undoing.** The Tesseract (`s_tess.js`, over `cxTess`) and Ultron (`s_ultron.js`, over `mindStone`) are redrawn from the films: the cube is real glass you carry out of its case, it fires, the door to space opens over the page, and the stone inside it is what's left; Ultron is a mind of light that wakes blue under your finger and turns red, and if you keep holding, gold rings close it into the stone. Let go early and he still gets into the page (`ultronWins`, the owner's own; its shake is gone and the titles hold their width). Black Widow, Westview and Black Panther are as they were.
       *Glitches found while watching the recordings, and gone:* in New York half the city went dark in one frame as the first leviathan came through (a tail that isn't out yet has no width, and `shd` in h_ny.js drew that as a shadow over everything); the Tesseract's page stepped darker the moment you let go (`Dk` in s_tess.js eases now); in New realities a falling piece blinked as it turned, because the light hit all of it at once (`Sw` in `GLASSF`, small.js: the light crosses a piece as a streak, for this egg only).
       *Not done, on purpose:* nothing is copied from a film's shot; where the app's own drawing was kept instead of the film's, the owner has been told.
       *Checked:* every changed egg from its real gesture at 390x844, 360x640 and 844x390; each recording watched; flashing 1 or less for all of them (limit 3); the page behind holds still; ct79, ct80 and ct81's changed eggs, ct39, ct46, ct50, ct51, ct56, ct60, ct61, ct70 and check.js, all passing. ct61 used to wait 5.6 seconds for Doctor Strange's spell, which now takes 6.5; it waits for the spell itself. ct80 `variant` checks the hand-written lives (four or more each, none twice, the title each one waits for exists). Not run: the full suite (once per push), and not on a real phone.
     - **The final egg review (27 December 2026; on main since `138b7fc`; waiting for the owner's look at the changed ones).** The owner watched all 94 recordings on a private page ("Final egg review") and marked every one: 57 good, 37 to fix. Everything they flagged is changed; everything they didn't is untouched. **Where this disagrees with any entry below, this is right.** The page keeps the marks in its own database (collection `marks`), so they can be read back.
       *Glitches, all found and gone:* Puny god's end, Jean's and Killmonger's start (the recorder's, not the app's), Sokovia's forming, Nightcrawler's skips (he was drawing a picture of the page mid-egg), the Compound's reward showing before the egg was over.
       *Small, exact:* Assemble has no A and no portal. The Bifrost is one line out of the sky, no portal. Sue takes the emblem with her (it's blue there now: the white 4 was invisible on a pale page). Hail Hydra's scan reads top to bottom and back to the top, all of it. The dance fades everything else to grey. Pizza dog's paws are the same brown both ways. The Mind Stone's pieces fall out of sight till the spell turns time back. Daredevil: three pairs. Redacted: quicker. The Uni-Mind undraws itself. Cerebro: no room. The comic opens on pages already flipping.
       *Shown from references:* the Accords' stamp lands bottom right, clear of the edge, when you sign (refuse and the book just closes, no stamp); Vision's signature is our own design (nothing shows how he really signs). Hawkeye's arrow comes in at an angle and throws up real ground. Cap's shield banks off the box's two sides, rings his own emblem and comes home. Hela's swords go into the marble and break its edge. Bringing a timeline back is Pruned run backwards, slower. Doctor Strange: fold, draw on that, fold again, then back one and back one.
       *New York:* the leviathans are holograms like the rest of the map, the heroes go right round the tower (behind it, and back in front), and the tower stands on the stone slab of the old Pan Am building with the curved glass above. *Emergence:* he turns to marble and goes back down. *Titan:* no purple whips; the moon just comes when he closes his hand.
       *Level 7:* the ship rises out of a field beside the Compound, by day, one unbroken shot; the call's already in the sky as the doors part. No hangar in the clouds. The call is one of nine emblems (`L7CALL`); Black Panther's heart-shaped herb was taken out because from that far it's just a pink heart. *The Raft:* it stays on the page the whole way: the file's own bars, count and names. **No prison drawn (a tall round shaft with names floating up was turned down).**
       *Loki's tree (`LOKI_FRAG`, `LOKI_FV`, `lokiTree` in loki.js):* 420 timelines are the page's own ruled lines. You take hold, you pull, and how far you've pulled is how far they've grown into the tree; let go early and they spring back. Roots, trunk and branches are the same strands from first to last, so nothing's swapped for a picture. The title isn't redrawn at the end.
       *Awesome Mix (`s_groot.js`):* a blue and silver pocket player with foam headphones, our own drawing with no brand on it, and the page hits a pose on every beat (480 ms). Not wavy. *The ten rings:* all ten stay in sight the whole time: one circle, blue turning to gold one by one, close up into a barrel, fire, home, over misty mountains. *Worthy:* the rule on the hammer lights up and stays lit (that's the question), every title in his box answers it one after another while the hammer strains harder, the last one frees it, the storm goes into it, "I'm still worthy!" is big with the titles dark, and it goes home.
       *Doc Ock:* two arms to a title, one at each end; tug, tug, and it tears. All four leave the way they came. *Storm (`XSTORM`):* she brings the whole sky down: a twister comes out of the clouds, takes every title off the page and round with it, then one strike and it's over and they drop back into place. Weather only, she isn't drawn. *The Lizard:* no claws, he pushes and the paper splits down one seam; his pupil is a slit standing upright, as it is in the film's close-up of his eye.
       **Claws belong to Wolverine, and to Bloodstone because it's a werewolf** (owner: "3 eggs do the same thing... This one is highest on the list of who should keep it").
       *New realities (`realms.js`):* nine more universes, each made another way instead of recolored: Spider-Man Noir (a 1933 front page), Kidpool (crayon on school paper), Spider-Punk (a cut-up zine), Ghost-Spider (wet paint), the Avengers in toy bricks, Alligator Loki (8-bit), Spider-Man 2099 (neon), Throg (embroidery), Spider-Ham (the Sunday funnies). They're in `REALMS`, each with its own `paint(g, W, H, r)`, and they take turns with the fifteen What If ones. Words and things only, nobody is drawn. To add one: a title, rows and a `paint`.
       *Teleporting shared by three* (the sling ring, Moon Knight, Nightcrawler): the owner likes all three and said it "we'll have to think about"; nothing changed.
       *Found while re-recording:* the Mind Stone's page kept shaking by a couple of pixels from the moment time ran back until the end (the break's shake came back with it and never died: `Sh` in mind.js). It only shakes at the break now. *And Loki's:* the app let go of the gesture once the pull reached the name, but now you hold on while the tree grows, so a finger that isn't quite still scrolled the box about 60 px under it. It's locked till the finger lifts, even if that's after the tree has gone (`EV` and `end` in `lokiGrab`, not passive). ct79 `loki` checks it with a real finger on a full box at 390x600 (the box has to be long enough to scroll or the check proves nothing) and fails without the fix.
       *Checked:* every changed egg from its real gesture at 390x844 and again at 360x640 and 844x390; flashing 2 or less for everything but the main title comic (light 2, red 3: at the limit of 3, not over); page shake; the changed eggs' tests in ct79, ct80 and ct81, ct56 and check.js, all passing. Not run: the full suite (once per push), and not on a real phone.
     - **The next notes, and what each one changed (27 December 2026, later; on main since `138b7fc`; waiting for the owner's look).** *Their words:* "Level 7 clouds aren't great / Nyc the perspective breaks and the worm end up infront of the Empire state / Dormants face is wobbly which isn't right based on the reference / Comic book is still too slow and doesn't fill like a flip from the opening of movies / Don't like the falling of the screen in asset. / Darkhold and cards good". Where this disagrees with the entries below, this is right.
       *The main title comic:* measured off the film opening they linked: every page drops from the top edge, hinged there, smeared by its own speed, lands in about a tenth of a second, and there are six or so a second, right up close, one to three panels each. Then the pages keep flipping inside the letters of the app's own title while the red comes up round them, and the letters go white. That's what `studioIntro` does now (`cmcShow` has the times), drawn by the graphics chip (`CMC_FRAG`) instead of moving page elements, so it can be this fast; the pages are drawn a panel at a time while the finger's still down (`B.work`). Only the technique is borrowed: the art is the app's emblems and places, the title is the app's own.
       *Flashing in the comic:* a run this fast can only pass if every page is about as bright as the next, so the shader evens the print (`LV`, `KP`, `KS`, `HI` in `CMC_FRAG`) and the pages differ in colour instead. Read spot by spot, the way the web rule is written, 7% of the screen flashes more than three times in its worst second; the limit is a quarter, and the film opening itself is at 59%. The stricter count that adds up every light and dark, movement included, still says 6 here (the film opening: 8; the comic before this: 4.5; our limit is 3). **So it passes the written rule and not the strictest one, because it's as fast as the owner asked. They've been told.** If a phone can't keep up, the picture gets softer, not slower.
       *Hail Hydra:* nothing falls. The scanner's light reads down the file from the barcode and back up, and wherever it passes, the Hydra page shows under the S.H.I.E.L.D. one; when the light goes out the front thins away and it was Hydra all along. Cap's shield puts it right, as before. **The falling front is out, don't bring it back.**
       *Battle of New York:* the leviathans were drawn on top of the city, so they could never go behind anything. They're real bodies in the same scene as the buildings now (`lvMesh`, `HLVV`/`HLVF` in h_ny.js), so the tower and the blocks hide them and their size stays right. One falls behind the tower, one on the streets in front of it, clear of the title.
       *Dormammu:* the version they had, with the side to side wiggle taken out: his face holds still, and only the light in the folds, the fire and the eyes move. **A solid carved head was tried and turned down in the strongest words ("absolutely TERRIBLE!! the one you jad before was fine but the wiggles went left to roght"). Don't try it again. Lesson: when the note is about one thing, change that one thing.**
       *Level 7's clouds:* redone from photographs taken above real ones: a field of heaped cloud with a flat, hazy far edge, lit from the sun's side and blue in the shade, worked out once into a block (`l7Weather`: `L7CB` the shapes, `L7CL` the light through them) and then only looked up, so it costs less than the old ones. *"why do the clouds dissapear?":* the ship used to clear a lane right through them as it left (`Wk`), and the lane widened until the bottom of the picture was bare sea. Now it only parts their tops: there's cloud under it all the way out.
       *Good, leave alone:* the Darkhold, Cap's cards. Still no word on Pizza dog, Awesome Mix or bringing a timeline back.
       *Checked:* 390x844, 360x640 and 844x390; ct80's `dormammu newyork`, ct81's `studio comiclock hydra level7 locked`, ct56, check.js; flashing 2 or less for everything but the comic (above); the test build. Not run: the full suite (once per push). Not on a real phone. *For whoever records clips:* the recorder skips drawing between frames, and that also skipped making the clouds, so they were missing from the clip but not from the app; anything a scene draws once at the start has to be let through.
    - **The owner's notes on the clips of 26 December, and what each one changed (27 December 2026; on main since `138b7fc`; waiting for the owner's look).**
       *Battle of New York:* the two leviathans floated off sideways as they died. They go limp and fall straight down behind the buildings now.
       *Every other Atlas egg* moves in some on its own place while it plays and back out after (`atlNear` in o_kit.js; New York is already on its own close map). That's all the zoom there is: the complete zoom in and out is still turned down, and everything's still at the size of the place it happens in.
       *Tiamut:* a wrist and a forearm between the hand and the sea, in every pose. *Dormammu:* his eyes were tilted the wrong way, which read as upside down; he's glaring now.
       *The Witches' Road ("it doesn't read super well"):* it was a ring of blue leaves. Now it's a road: the ground gives way turn by turn and a leaf-strewn path winds down it through a wood at night, crooked trees round the rim and the moon behind them, a lamp going ahead. At the bottom the blue light runs back up it and the ground closes. From stills of the show (`ref/atl4`).
       *The main title comic:* **it got darker because I was dimming it, for flashing. Out.** It's as bright on the last page as on the first. The flips quicken a little with every page and stop at just under three a second. *Flashing:* no moment changes more than 23% of the screen at once and no more than 21% of it goes light and dark more than three times in a second (the limit is a quarter). A checker that adds up any light and dark, moving pictures included, still counts 4.5; the old original counted 2 there because its pages were dark and plain. If the owner wants it faster, that's the thing to watch.
       *Hail Hydra:* no magic. The front of the file slips, hangs by a corner and drops off, and the same file is underneath in Hydra's red: it was Hydra all along. Cap's shield puts it right.
       *Thunderbolts:* one steady pace from the first file to the last, and nothing goes over the photograph. *Cap's cards:* the last one falls like the rest; it only takes its time in the middle of the screen, never stopping.
       *The Darkhold:* every letter changes its own shape into its rune (`runeOf`: the same letter is always the same rune, so the titles can still be read in it), instead of runes laid over the letters.
       *H.E.R.B.I.E.:* "good". Still no word from the owner on Pizza dog, Awesome Mix or bringing a timeline back.
       *Checked:* 390x844, 360x640 and 844x390; ct80's Atlas parts (`road duat tiamut bifrost dormammu titan newyork jump`), ct81's `studio comiclock hydra tbolts fury darkhold level7 locked`, ct56, check.js; flashing 1.5 or less for everything but the comic (above); the test build (73 eggs, no errors). Not run: the full suite (once per push). Not on a real phone.
       *Tests:* ct56 and ct81 (`level7`, `locked`) pass on the built app. *Checked:* the whole thing from a real swipe at 390x844, the scene alone at 360x640 and 844x390; flashing 1.5 at most (limit 3); check.js; the test build (73 eggs, no errors). Not run: the full suite (once per push), and it has not been on a real phone, so how smoothly it runs there is not known.
     - **The third round of notes on "all the rest" (26 December 2026, evening; built, on the branch, NOT on main; waiting for the owner's look).** Where this disagrees with the three entries below, this is right.
       *Good, leave alone:* Secret Invasion, Moon Knight, End credits, Civil War, the Spider-Verse glitch, the shield hits in Hydra.
       *The Atlas, what went wrong:* the second round's versions were called TRASH (all but New York and the Duat), and the owner was right. They were new inventions that ignored the owner's originals, filled the whole map ("why does the Bifrost that happens in newmexico play on the entire world?"), and were drawn without looking anything up. In their words the
       Eternals original "was fun, proportional, played as a hologram in app". **The rule: open the owner's original first (main's build), keep its size, its place, its joke, its story and its timing, keep the map live under it, look at stills of the real moment, and only then make it better.** "Better" means light, shape, weight and texture, never a bigger area.
       Six were made again that way, each in its own file, `o_*.js` with `o_kit.js`: `o_tia` the hand rises out of the ocean by its own island; `o_bif` the beam lands on New Mexico only and leaves its mark there; `o_moon` the moon is pulled down on Titan; `o_dorm` the realm with the eyes, and the bargain that loops three times with its counter; `o_road` the spiral road grows from its own pin; `o_jump` hexagons open in empty space and a small ship (our own design) goes through.
       `o_duat` keeps the scales, the feather and the heart, now solid gold: the pins and their names lean as the scales tip, and the sun goes down over the reeds along the bottom. `h_ny`: the warhead has no name; the two leviathans go dark, go limp and fall across Manhattan's own blocks with dust (a chain of 31 links with real weight, `limp`), instead of sliding off. `atlHolo` is only used by New York now, and `h_tia`, `h_moon`, `h_bif`, `h_dorm`, `h_road`, `h_duat`, `h_jump` are out of the build.
       *The comic (`studio`):* it blinked because drawing the pages held the screen up and the dimming then jumped back: they're drawn while the lights go down now, and the dimming only ever goes one way. The app under it can't be scrolled. There's no last page: they keep turning while the red comes up through them and the title comes out of it.
       *Hydra:* no rectangles. Red spreads out of the scan in arms, the light goes red, and each letter turns to theirs as it's reached; the shield's hits push it back in circles. *Redacted:* the photo and its clip sit on the top edge of the page; each file stays up long enough to read; Bob's blackout is slower.
       *The jacket cards:* the last card had its real back all along, but a fade still waiting on it flattened the 3D, so you saw the front through it. *Pizza dog:* the paws walk backwards, toes to the slice. *H.E.R.B.I.E.:* the dark is 2.3 seconds (it was 1.2) and he looks round in it; the grain round his head was the drawing missing his edge by a hair (steps too coarse), plus a noise I'd added; both gone.
       *Awesome Mix:* everything moves: Close, the tick boxes, the ruled lines (like ropes), the colour stripe, the tape, the page's edge, Complete. *The Darkhold:* no rows. It soaks outwards from every letter and every box's edge until there's no page left, a short beat, then the seal. It takes a hold of about four seconds. *Found in its clip, not in the stills:* the runes used to be typed into the page and photographed, and being wider than letters they wrapped a long title onto a second line and pushed everything under it down, so the rot read the wrong place (a hard box round the word on the Complete button). Each rune is now drawn in its own letter's exact spot: never re-lay the page to get a picture of it.
       *Bringing a timeline back:* made again, calmly, in the page and **under** the dock (it drew over it). The rows open while the place you're looking at stays put, the line grows both ways from the cut, its circles open and its names come out. Pruning is under the dock too.
       *Checked:* 390x844, 360x640 and 844x390 for all of them; flashing 2.5 or less (limit 3); ct80's Atlas parts, ct81's `studio hydra tbolts fury prune mend groot lucky herbie darkhold` and two new parts, `comiclock` (no scrolling under the comic, and it scrolls again after) and `menddock` (nothing over the dock, the page moves 2 px at most), ct61, ct64, ct65, ct70, check.js. Not on a real phone. `__moon` and `__tia` are still only for stills.
       *Level 7:* both are built now; see the entry above.
     - **The second round of notes on "all the rest" (26 December 2026, later the same day; built, on the branch, NOT on main; waiting for the owner's look).** Where this disagrees with the two entries below, this is right.
       *Good, leave alone:* Decrypted ("Kree message"), Ready to comply, the Defenders (all three the owner's originals).
       *The Atlas, their correction, and it's a rule now:* "Atlas eggs should be moments that are diagetic, happening in the atlas as though this holographic map was real". No shared move for all of them (map leans back, lies flat, big scene, page comes back): "cool but not for all of them". And one size: "Having sokovia be big and then NYC and another be tiny will not feel cohesive".
       (Rejected since, all but New York and the Duat: see the entry above.) So all eight were made again as light the map itself throws up: `holo.js` (`atlHolo`, the eye stays straight above, points on the map never move) with one file each: `h_ny`, `h_tia`, `h_moon`, `h_bif`, `h_dorm`, `h_road`, `h_duat`, `h_jump`. Each happens its own way. Sokovia stays as it was.
       *The owner's story kept, made better* ("I like the story they tell but they could be improved"): `hydra` (your ID turns first and it spreads box by box, their own words and reds, then Cap's shield comes off the edges and knocks each one back to S.H.I.E.L.D.); `skrull` (a green wave goes down the list, every title melts into another and back, one doesn't; it slips now and then; catch it and every name flinches);
       `tbolts` (real typed files with a photo clipped on, a real marker, "BOB" the only word left, the stamp); `fury` (small and quiet again, falling the way they did, now printed cards with light and shadow on them; the last comes down on its own and lies there); `lucky` (no dog drawn: a slice lands, paw prints come in, a bite, a tug, it's dragged off with the cheese still stuck);
       `glitch` (their layout, colours and length; a slice is now this page as another universe prints it: old comic ink, newsprint dots, noir, chalk on blue, blocks of a game).
       *Fixed:* `studio` the new drawn pages, turned with the owner's own flip and pace, nothing twice on a page, red only on the last two; the light goes down as it speeds up and the quick pages are on older paper, which is what keeps it under the flashing limit (2.5 or less over eight shuffles; it was 4). `postcredits` two lines of one width. `groot` every title dances. `moon` a random place every time (Story, File, Comms,
       a map in the Atlas, another box) with the other versions of him. `civilwar` no crack. `darkhold` no cloud: the page itself burns, row by row, into runes, then its letters lift off into the seal; whichever page it's held on. `herbie` painted metal, not plaster (it was held back last round and only one line said so: say it plainly next time).
       *"Does bringing timelines back look the same as pruning?"* It did. Now it grows: threads in the line's own colour wind together, up and down from where it was cut, and each title opens as the ends pass (`MEND_FRAG`). Two faults found on the way: it started after a fixed half second while the page was still travelling there (over a second), and letting go of the key counted as a tap on whatever line had scrolled under the finger.
       *Found by the test:* Titan filed itself under a name that isn't an egg (`moonfall`), so it would never have shown in the Agent File. The first field of `atlHolo` must be the egg's own id.
       *Checked:* ct80's Atlas parts, ct81 whole with a new part `mend`, ct61, ct64, ct65, ct70, check.js; 390x844, 360x640, 432x900 and 844x390; flashing 2.5 or less for every one. Not on a real phone. `__moon` and `__tia` in the blocks are only for taking stills; take them out when the real functions go in.
       *Level 7, not built, a pitch first:* the owner cuts the file ("still boring") and wants the card approved or denied by a level reached in the app, with a moment behind the door. The Agent ID already has levels, and Level 7 there is "Top Secret". Pitched: swipe the card as now, approved at Level 7 or higher, denied below it. Behind the door, (A, my pick) Project T.A.H.I.T.I.: a sunny beach, the tide comes in over the page, the picture drops out for a blink to an empty lab, the beach comes back, the doors shut; or (B) a hangar where a carrier of our own design lifts off through the clouds. No people in either. Nothing is built until they pick.
     - **The owner's notes on "all the rest", and what was done (26 December 2026, not on main).** Where this disagrees with the entry below, this is right.
       *Liked, leave alone:* Puny god, Penny and dime, On your left (the runner), the Champions' doodles, Menace, New realities (the Watcher), the Sokovia Accords. H.E.R.B.I.E. is "fine but his texture feels kind of off": not touched yet.
       *Back to the owner's own originals* ("i prefer my original one"; the redraws are out of the build): Redacted (Thunderbolts), Hail Hydra, Secret Invasion, Ready to comply, the Defenders, They were in his jacket, the main title comic, Decrypted, Pizza dog. **Don't redraw these again without being asked.** They were never deleted: the redraws only
       sat on top. Two small faults in the originals fixed on the way: Decrypted showed the words "redacted text" for a blink before it scrambled, and the comic turned nine pages a second at its fastest, which went over the flashing limit (3.5, limit 3): now five a second at most and 14 pages instead of 18, so it lasts the same and its colours and moves are the owner's.
       *Fixed:* `moon` no breaking glass at the end, his eyes just open on his own page; `groot` the ruled lines stay still, each title hops whole between them; `page` and `prune` nothing is left behind (thin edges of the real page showed through where the drawn copy was a hair off: once something's gone, cover it fully, `So` 2, and a little past its edges);
       `level7` the file has its full size from the start and the words come out onto it, new look (`kf2`); `darkhold` no border at all: the words turn, then the same script fills every empty place until there's no page left; `postcredits` a title card: black, silence, the line, dead still, black again. No spotlight, shake, dust or drift;
       `civilwar` the way in takes its time (the room melts in, then people walk, then the floor, the crack, the names, one after another), the crowd walks round the middle instead of through it (`cwRound`) and is quieter than the fighters (`cwQuiet`). The owner's own moves in the fight are untouched. *Their question, "can I still move around before the fight starts":* yes, pan and pinch as long as you like; a tap starts it. Tried with real fingers; if you've moved away, the tap brings the view back to the middle first (`CW.home`), because the fight used to start off the screen.
       *Checked:* ct81 whole on the built app; the changed ones at 390x844, 360x640, 432x900 and 844x390; flashing 2 or less for all of them, the comic 2 (red 3, at the limit). Not on a real phone. *Seen, for the landscape round:* on a small or sideways screen Civil War's "TEAM CAP" sits over the fighters nearest the top.
       *Glitch:* "ok but maybe I prefer my original, I forget": both sent side by side, their pick. The new one is in until then.
       *Their bigger worry:* "if I redo one, I feel like I have to redo all of them. Sokovia and the Atlas was redone, but now New York and Tiamat and the other Atlas ones don't hold up anymore". "Or cut back on the major dramatics, but those are kind of fun." **The advice given:** don't redo them all. Two sizes on purpose: a few big ones, one to a place, and small ones that are allowed to be quick.
       What failed this round was drawn props laid over the page (a wall of plates, a paw, a stone frame, cards on your face); what worked was the page itself doing something. All eight Atlas eggs already have new versions (sent 26 December, sent again together); ask which ones they mean before touching any.
     - **"All the rest" (26 December 2026; clips sent, waiting for the owner's look, not on main).** *Their words:* "Great. Try all the rest.", and when it was read as the Atlas only: "Nope all the rest is all the rest. Some are small yes but maybe could still be better?" So every egg that hadn't been redone is, small ones included, with the
       same gestures, the same Agent File entries and the same meanings (the meanings are written out further down: say what an egg means first, then how it looks). **Whistle is the only one left as it was**: the owner named it one of the good ones. `collector`, `compound`, `raft` and `damagecontrol` only open pages.
       *The Atlas, eight:* Bifrost, Dormammu, the Battle of New York, Titan's moon, the jump point, the Witches' Road, the Duat's scales, Tiamut. All on one shared stage: the map opens over the screen, leans back like the table it is, the thing stands up on its own pin in proportion to the map, and it lies flat again exactly where you had it.
       *The small ones, twenty-six* (scratch files `s_*.js`, all in the `redo` block, each overriding the old function by assignment): `puny` the page is picked up and slammed; `penny` the words stencilled a tap at a time, the paint runs; `wsoldier` metal plates close over the page, one trigger word on each; `onyourleft` morning light and somebody passes on the left each lap;
       `fury` the stained cards land on the page; `page` the pager comes up, sends, and answers; `moon` blackouts, and you wake on other pages; `groot` the tape player, and the rows move to the song; `hydra` the Agent File is taken over until the shield breaks it; `defenders` four colours of city light become one; `studio` the lights go down and pages of the app's own emblems flip to the title;
       `skrull` one title isn't what it says; `tbolts` the whole page gets redacted and shredded, with who they are under it (**the six paper files are gone**, the page itself does it now); `prune` a branch burns away; `glitch` the page breaks into pieces from elsewhere; `shatter` glass, and another reality's page behind it; `doodles` your line, and drawings pop up round it;
       `level7` a steel wall, a card reader, your own ID; `postcredits` the lights go down and the last line is thrown on the screen, then takes its place on the page; `darkhold` the words turn to runes the longer you hold; `accords` the book opens, sign or refuse; `jameson` the studio, the words slammed in, and the camera gets webbed; `decrypt` the black bar cracks with light;
       `lucky` a paw and a tail; `herbie` leans in and runs the lights; `civilwar` **the owner's own moves are untouched**, only light and impact were added (Network hub source), and it's filed when it ends, not when it starts.
       *Real faults that only showed when they were started by real touches:* the main title's comic played underneath the dark, so nothing but black was seen; the page's end line still played its old version, because its watcher was set up before the new one replaced it; holding the Daily Bugle's name also started the Mandarin (his hold now leaves `b.bugle` alone);
       with motion off, Lucky and H.E.R.B.I.E. recorded nothing (the log finds the egg by its function's *name*: a wrapper has none, so an override must keep it). **Start every egg from its real gesture before saying it works.**
       *Checked:* 390x844, 360x640, 844x390, 1280x800. Flashing, the strict way (limit 3): the main title 3.0 (at the limit: don't add light or speed up its pages), They were in his jacket 2.5, Redacted 2, Menace's red 2.5, all others 1.5 or less. Script work per frame with the processor slowed four times: middle under 9 ms for every one that draws on the graphics chip (the cards, the Accords and Level 7 are plain page elements and weren't timed). **Not tried on a real phone.**
       *Tests:* new **ct81** (run on the BUILT app, in parts, four at a time at most): each small egg from a real finger in real time, files itself and no other egg, leaves nothing behind, gives the page back as it was, and with motion off only records. News needs its stories marked as shown first. ct80 has parts for the Atlas eight.
       *Seen, not an egg, not fixed:* the "Generations" chapter's heading pushes the Close button off the edge on a 360 pixel wide screen and right up to it at 390 (the owner's phone is 432: fine there). Do it with landscape.
     - **Three more, 25 December 2026 (waiting for the owner's look, not on main).** *What they said of the fourth version below:* "Jean is kind of not great. I dont want phoenix stuff. Everything else is good." So Wolverine, Colossus,
       Nightcrawler, Assemble and Cyclops are **approved: leave alone**. "Atlas so they need to be bigger? Try 1. They're supposed to be part of the atlas you know so theyre proportional." And "Redo the endgame one because assemble is so much better than the original now endgame feels lacking".
       *Then, of these three:* "Jean yes but add the lines and emblem as part of the moving things", "Sokovia I like it but not the complete zoom in and out", "Endgame i dont like that they wobble off screen and A turn yellow. They need to charge and A is like a theme in the
       background or above or represents the army". *Then:* "Sokovia good. Pause the rest of the atlas for now until we finish the ones we have still in edit." "Jean dont shake at the beginning." And of Endgame: nobody used the ways through at the top, "Have the correct
       emblems come from the correct portals like the correct pairings and then other extras so every portal is used"; "Dont like how the A appears as lines"; "Dont like how it ends half way through the forward assault. It should end with an emblem like the A coming towards the camera so its an easier cut
       to black"; the opening smoke "a little too abrupt and you see caps shield at the beginning when the smoke comes in". **Sokovia is approved: leave alone.**
       *Then, 25 December 2026:* **"Jean good": approved, leave alone.** "Endgame don't like the A emblem clipping through the floor. Is it part of the crowd? (Then why is it going through the ground?) Or is it not diegetic and there as a theme? (then why is it charging?)" "Sling ring design egg needs redesign to match these
       new portals what else needs a pass?" "No to vision that does not represent the entire thing like raft and collection and is too specific to 1 character for an egg that is supposed to represent the index of good guys and allies". **Endgame's A and the sling ring are done below, waiting for their look.**
       *Then, of the A in the sky, the drawn places and my list of eggs, 25 December 2026:* "Pan up towards A is too quick and harsh and abrupt not cinematic." "Sling ring hate the long overdrawn pause in the drawn area why did we add that? It's not done super well it sling rings to that and then zooms out to its spot?"
       "The description of the 8 eggs don't give any of them justice." "Why are there some that you haven't played? Did I ask you to not play some?" "Yeah, try that compound egg." **All of it is done below and waits for their look.** Nobody had asked for the drawn places or the stop: say so if it comes up again.
       *Jean* (`jean`, jean.js): **no fire, no bird, no Phoenix, ever again.** Telekinesis only, and it's in your hand: the page lights and lies **dead still** (it used to shake first: gone), then every word, tick box, bar and button comes off it as a solid piece with a thin pink light round it, and hangs in the air
       over the empty page; the ruled lines come off too, as thin rods, and the emblem printed in the corner as one big solid piece, whole (`P[n].ln`, `MK`). Move the finger and the whole lot goes with it, on springs; let go and each flies home in turn. It ends by itself in time (`T` 7300, inside the 7.6 second wait for the find).
       *Sokovia* (`atlSokovia`, sokovia.js; hold its pin on Earth): the one Atlas try. **No dive.** The Atlas opens over the screen, comes in only as far as Europe and leans back like the table it is, with its coasts, squares and lights still on it the whole time (`sheet()` paints the map twice, close and far, and it lies down as the ground).
       Novi Grad stands up off its pin, a ring of light tears round it, it goes up with the rock under it and leaves the hole, Ultron's drones come in, it hangs over Europe, its light dies and it starts to come down; lightning from above and a beam from below meet in it (that's how the film has it), it splits along its faults,
       what falls leaves a lake drawn like the map's own seas, and the map lies flat where you had it. The city is the same size on the screen however close you were (`UD`). `skCity()` makes it once: one drawing (`map`) serves the ground and the top of the rock, red for lines, green for the hole, blue for water.
       **They like it.** The other eight Atlas eggs are done the same way now (26 December 2026, "All the rest", at the top of this list).
       *On your left* (`endgameCharge`, endgame.js; checking off Avengers: Endgame, then holding the title (the "Footage" button in its case file is gone, 28 December 2026); `ONLEFT_MS` 11800): dust comes up off the page, thickens, and has **all** of it before anything behind it is drawn (`COVER`), then thins on a battlefield: Captain America's disc
       standing, Thor's and Iron Man's lying in the dirt. A ring opens on the left and you can see the place on the other side. **Everyone comes out of the place they came from in the film** (checked on the Marvel Cinematic Universe wiki): *Wakanda*: Black Panther first, two of the Dora Milaje, Falcon and the
       Winter Soldier's disc over their heads, Groot, Wanda, the guard. *Titan*: Doctor Strange, Star-Lord, Drax, Mantis, Spider-Man. *New Asgard*: Valkyrie, Korg, the warriors. *Kamar-Taj*: Wong and the sorcerers. *San Francisco*: the Wasp. *Contraxia*: the Ravagers. *Up out of the ruins*: Ant-Man, growing,
       with the Hulk, War Machine, Rocket and Hawkeye. *From above the clouds*, last: Captain Marvel. Every way through has its place drawn in it (`land()` in `EGPF`: `Kn` 0 Wakanda, 1 Titan, 2 New Asgard, 3 Kamar-Taj, 4 Contraxia, 5 San Francisco) and every one is used: fours of small discs fly out of the ones at the top (`WING`),
       and the army drops out of the ones lower down (`ARMY`). `WHO` is the list: mark, size, where they stand, where from, when, how they move. The app has no emblem for eleven of them, so they have small marks of our own, drawn in `EGMARK` (spears, a twig, knives, a mantis, a mandala, a winged sword, a rock, a flame, a wasp, a paw, a red arc).
       **The A is the army:** one solid piece, never strips, never gold. It's a dark shape in the storm over them, and turns to steel as they arrive (`Ap`). One breath, then they all charge **straight at you** and past you, right through to the last of them. **The A is a theme, not one of the crowd: it hangs in the sky from start to finish, never charges, and never touches the ground.** Once the last of them has gone by (`UP`) the ways through shut
       one after another and the *view* climbs off the field up into the storm and into the A, until it fills the screen; that's the dark (`HIT`, `GO` + 4700), and your page comes up out of it (`BACK`). **The climb is one slow move, eased at both ends** (`UP` `GO` + 900, `TOP` `GO` + 3500, `SM`): it starts while the last of them are still going by, and it fades to black while the A still reads as an A. Looked at on 390x844, 360x640, 844x390 and 1280x800: it clears the ground on all of them. Black Widow and S.H.I.E.L.D. are left out on purpose: neither was at that battle. Pepper Potts was, but nothing found says how she got there, so she isn't shown.
       **A real fault found on the way:** the app only counted Endgame's checks at its first save, so if checking it off was the first thing saved after opening, the egg never played, ever. It counts them as it opens now (`endgameHas`).
       **The Compound had the check-in here; it's gone** (Everybody's home, above). Moving Endgame here was the owner's thought: it stays on its own tick. Vision sent down through the building was a no: "too specific to 1 character".
       *The sling ring* (sling.js in the `redo` block: `slingTrace`, `slingPortal`, `slingAtlas`; `.fx-slinglit`, `.fx-slingback`). Same gesture, three circles in one stroke anywhere. **It's Endgame's own fire** (`EGRIM`, the one rim for both), following the shape you drew, turning the way you drew it, hotter each time round, and the page is lit by it. On the third it opens, and **what's through it is the real Atlas,
       already at your spot**: the ring opens wide, you're through, and you're standing at the pin. About two seconds, no stop and no zoom out (`OPEN` 400, `PAST` 1700, `SET`). **The drawn places are gone** (31 of them, my idea, not the owner's: they made you stop somewhere that wasn't where you were going). From the Atlas itself a still of where you were stays behind the ring. Run from
       every page to every kind of map (`slsweep.js` in the session's scratch): right pin, nothing left over, Back leads out properly. Looked at on three screen sizes and on a white page.
       **The eggs that hadn't had a pass, played again from the real gesture, all 17 of them** (the first list skipped nine without being asked to, and described the other eight by what was on the screen instead of what it means; the owner was right on both). **Say what an egg means first, then how it looks.** (Written before "all the rest": every one of them has been redrawn since, except Whistle.)
       *Worthy* (Thor): the hammer only answers the worthy, and you're worthy once his whole box is watched. Until then his name shakes and won't lift: "Not worthy… yet." Then lightning, and what he says when Mjolnir comes back to him in Endgame. *Puny god* (Hulk): anger that builds. Four pokes, each hits harder, on the fifth he smashes the page. *Ready to comply* (Bucky): the ten words that take him away from himself, one
       at a time, with the screen going Soviet red, started from the star on his arm. *Fractured* (Moon Knight): he blacks out and wakes up a different person in a different place, and has no idea what happened in between. *On your left* (Sam): the morning he and Steve met. Each tap on the left edge is a lap, faster each time, and the page gets out of breath. *Awesome Mix* (Peter): his mother's tape, one of its twelve real
       songs each time, and the page moves to it. *Redacted* (the Thunderbolts): you're Valentina with the marker, hiding everyone she used. *They were in his jacket* (Fury): Fury's lie. Clean cards before The Avengers; Coulson's blood on them after. *Civil War*: the friendship between Steve and Tony breaks and everyone you've met has to pick a side. *Level 7*: you're the agent, your own ID is the key. *Hail Hydra*: The Winter Soldier's
       twist happens to you: the datapad was Hydra's all along, until Cap's shield comes through it. *Decrypted*: the lie Carol lived, blacked out. *Pruned*: you do the TVA's job, and a whole branch burns with everything on it; Loki S2 can bring it back. *Variant*: everyone has other lives; hold a name and they branch off and cross other people's. *Post-credits*: you stayed to the end, like in the cinema. *The Darkhold*: the longer you hold
       it the more it takes. *The Accords*: you sign or you refuse, and it stays on your file.
       *My pick, if any:* 1 Moon Knight (it's the same page when he wakes; he should wake somewhere else, with time missing), 2 Thor (the rule is great, the lightning is small and over in a second for a whole box watched), 3 Variant (the other lives are thin, faint lines, and the find comes 14 seconds in). Leave the other fourteen. **A small fault:** the "Agent File updated" note lands on top of Post-credits' one line just as it appears. Not fixed: not asked.
       *Good as they are:* Penny and dime, Four colors, Whistle, Doodles, New realities, Glitch, the Bugle, H.E.R.B.I.E., the main title, One last page, Secret Invasion. *Small on purpose:* Pizza dog and the rest.
       Flashing, measured on the clips the strict way (limit 3): On your left 1 (red 1), the sling ring 2 (red 1), the check-in 0, Jean 1, Sokovia 1. **Fixed on the way:** on a phone that can't keep up, the Collection's red illusion dropped its sharpness *after* drawing, which wiped it, so the plain page showed for one frame. A canvas's size is only ever changed before the frame is drawn.
       Tests: ct80 has parts `left`, `sokovia` and `compound`. A test that fills films in at run time must start with `onLeftSeen: 1` (or set `endgameN = 99`), or On your left plays over it. ct79 is too long for one go: run it in parts, three at a time; it hides the pop-ups, which land under the finger.
     - **The eight, fourth version (25 December 2026; five redone again and Wolverine new, approved but for Jean, not on main).** *What they said of the third:* good, leave alone: Miss Minutes, Pyro, Johnny, Ben, Goose, Bloodstone (Iceman not mentioned, left as is).
       Colossus "so so so bad": he took Logan's title, didn't really hold it, and it turned into Wolverine's claws. Cyclops: "his head tilt doesnt match the beam", keep it still. Nightcrawler "so so so so bad", "eyes with weird smoke and goo". Jean "fine but
       its too much fire, bring back through telekinesis instead". Assemble: "they shouldn't fall from the portal, they should come from stage left and right (maybe in character accurate movements)". The five are below, as they are now.
       **Out of that:** one hero per egg, never two mixed; if something's held, it's seen to be held (it creases in the grip) and seen to be thrown; no eyes or goo in smoke; if a head moves, the beam moves with it, or it keeps still.
       *What they said of the second:* good, leave alone: Heads-up, Sue, Cerebro, Doom, claws, Storm, Jubilee, the stretch. Assemble good, but the
       emblems just vanished at the end. Goose a "freaky cat". Miss Minutes "quick and spazzy", "the arm moves like a noodle". Bloodstone's light was stopped by the Complete button. Johnny's 4 was open at the top. Ben "boring".
       Cyclops "doesn't read like Cyclops". Colossus "just bars". Pyro's lid opened wrong, and the fire should burst at the end. Nightcrawler "quick and spazzy", "why is Apocalypse the one". Iceman's crack came from nowhere and he
       shone like metal. Jean: "is it phoenix, is it telekinesis, is it Magneto?" Then, of a still of Miss Minutes: "Her arms don't look good. Use reference content. Why do you stop using reference content?"
       **The rules out of it.** (1) Pull up real stills of the thing before drawing it, *every* egg, and measure them; reading about it isn't looking at it. (2) One look must say whose it is: a visor, a banded steel arm, a man gone
       to threads, a firebird. A plain effect never does. (3) One action at a time, with a rest between. (4) If one title gets picked on, it has a reason, or they all take turns. (5) Play the original first, keep what it was about,
       draw that far better. (6) Every clip carries its egg's name.
       All on `pageFx()`, block `redo`, same gestures as before:
       *Assemble* (`avengersRing`, hold the name): the page tips over and becomes the street, and the six come in from the left and the right by turns, discs with the app's own emblems (`embPic`), each the way that one moves (`COME`): Hawkeye straight as an arrow, and he quivers when he
       sticks; Black Widow in handsprings; Captain America flat and spinning, off the edge of the glass with sparks, and back; Thor twirling, down with a bolt; the Hulk one huge leap, which cracks the street and bounces the others; Iron Man last, on his
       jets, a hover, a drop. They turn back to back, the view goes round them, low, till the A stands lit, and then the ring breaks one by one, each turns to face you and charges past as the view lifts back to the page.
       *Heads-up* (`ironHud`, pull the name down): unchanged. Rings come up round you, it picks out up to five titles, then takes them one at a time.
       *Bloodstone* (`wolfEgg`, hold the name): unchanged but for the button, which is now lit like the page and stops no light.
       *Fantastic Four* (four taps, a different one each time): the stretch and Sue unchanged; Johnny writes his 4 in one stroke, closed at the top (`ffTorch`); **Ben** (`thing.js`) knocks twice from behind the page, then his fist comes through it at you,
       and the slabs fly past; it goes back, the hole mends itself, and one last thump seats it (`fistPic`: a front-on fist, ray marched once, then a picture).
       *Goose* (`sideGoose`, tap her card in Captain Marvel's log): **no cat.** One tentacle feels its way over the bottom edge and pats a name; the rest come up and drag the whole log down off the bottom, all but her own card; a burp, the names come
       back, and one tentacle hangs up the last of them by hand.
       *Miss Minutes* (`sideMinutes`, tap her card in Loki's log): redrawn from measured stills (`mmDraw`, takes a pose; hands are `MMH`). Her arms are a fixed length with one elbow. Hop up, wave, her line, a finger winds the log back, a shrug at the
       empty page, a snap, it all returns, a wink.
       *Mutant powers* (`xPower`, hold the FoX-Men's name, ten in turn; the find waits 7.6 seconds after the last, longer than the longest): Storm, Jubilee and Cerebro unchanged. **Wolverine** (`claws`, logan.js;
       the owner asked for it: "metal claws tear through the page as he rips it. The tips face the screen, he rips from behind instead of in front"): three dents, then his claws come through from behind, points at you; they stop, the light runs down them, they drag
       down and tear three cuts, and go back in; the cuts hang open, then heal from both ends, with a scar that fades. The page is really cut (four strips whose edges bend up, `LGPV`) and the claws are solid (`LGBV`: blunt back, ground edge, needle point), so
       each hides what's behind it. The eye (`Ey`) follows the claws, which is why they come at you all the way down. **Cyclops:** a wraparound visor over a dark page, dead straight and still; the beam leaves
       the slit as wide as the slit, goes straight down the list and sweeps it off by force, then he looks up at you, once. **Colossus** (alone): a banded steel arm comes up, takes the whole page in its fist (it creases into the grip), holds it up, winds
       back and throws it, tumbling, till it's a wink of light; a beat, and it comes back and slams home in dust. The arm (`armPic`) is stored as shape, not as a picture, so the light on the steel moves as he does.
       **Jean (turned down, replaced above):** the page burned to ash from your finger, a quiet moment, the Phoenix gets up out of it (`phoenix()` draws bones, then feathers), beats her wings once and is gone, and the light with her. Then no more fire: the ash comes up off the page
       in pieces, by itself, and hangs there turning; the page's colours come back into them, they all turn to face you, and they go home at once.
       **Nightcrawler:** you go with him. The page pulls apart into some three thousand threads (`XTHV`), the threads are drawn down into nothing at five points, and with his dark smoke still in the air you're in another log; again; then home.
       It goes by X2's own three steps (the picture itself streams off as smoke, is pulled in to several points, and a puff is left hanging). He goes to logs that share a film with this one, that you've opened and watched something in, dark ones only, so
       it isn't a flash (`otherLog` lays a log out unseen and copies it). **Iceman:** the ice cracks from your finger, stops, runs on, and falls along those same cracks; no
       sweep of shine. **Pyro:** the lid hinges up and to the left, the stream goes round the page, winds into a ball and bursts over everything, and the lid claps shut.
       *Doom* (`doom`) is the first version, unchanged: Kirby's dots.
       **Turned down, so nobody makes it again:** six page pieces round a braid; a slatted visor and all titles shot at once; twelve arms and a door for a mouth; a cat's face; a hologram clock; a steel plate that waved, and flat steel bars; two fists squeezing the
       page; one flat sheet of red down the page; words lifting into a globe; a title flickering about in smoke; the emblems vanishing at the end of Assemble, or falling out of the portal; Colossus throwing Wolverine; eyes and a tail in a cloud;
       a visor that swings about; the page reborn out of fire; Jean as the Phoenix in any form.
       **Everything drawn new is our own**: own shapes, no logos, no copies of a film's props or shots. The moment comes from what happens to the page.
       New shared pieces: `airTank` (fluid.js: a real fluid simulation on the graphics chip, for fire and smoke; `GLFIRE` paints it), `cutouts` (pieces of the page's lettering thrown about in the round), `embPic` (an emblem as a picture).
       `So=2.` in an egg's shader means the page mustn't show through at all; with 1, ghost edges of the real letters stay where the page should be blank.
       A pointing glove drawn with its one finger in the middle reads as a rude gesture: the finger goes next to the thumb.
       Flashing, measured on the clips the strict way (limit 3): Ben, Cyclops and Nightcrawler 2.5; Colossus, Jean, Pyro and Bloodstone 2; Assemble 1.5;
       Johnny and Iceman 0.5; Wolverine, Goose and Miss Minutes 0. Ben, Cyclops and Nightcrawler have no room for more light. Jean's burn went to 3 when it was made quicker: the wide glow round the flame line did it, so keep that line thin.
       Iceman's falling pieces carry a picture of the ice itself, taken as it breaks; the ice stays up until that picture is taken, or a phone that stutters right then gets blank blue pieces. (The clip recorder skips drawing when it
       jumps ahead, so never start a recorded stretch just after an egg takes a picture of its own canvas.)
       `pageFx` takes `gl: { antialias: true }` for an egg with solid shapes in it. New tools: `pageSheet()` copies any page (set `sheetOf`, or pass `host` to `pageFx`), `bareSheet` and `bareLog` (the page without its words), `markSheet` (its watermark alone, whole if asked), `glowOf` (soft light round a
       picture), `buzz` (a list of haptics by time), `pageFxG()` (the flat canvas on top). Set `So` wherever the page is meant to be covered, or scraps of the real words show through. Tests: ct80, on the BUILT app.
       Two traps this batch fell into. The logs start their eggs from a table (`SIDE`) that holds the functions themselves, so replacing `sideGoose` or `sideMinutes` later did nothing for a real tap until the table was
       changed too (end of the block): test every egg from its real gesture, a clip that calls the function proves nothing. And size things off the screen's shape (`min(R.x, R.y * .46)`), not its width, or they swallow the page sideways.
     - **The Atlas nine, watched on a phone (25 December 2026):** they're all drawn about 100 pixels wide at the pin, on a map that is only a strip on Earth, so most can hardly be seen; nothing happens to the map itself.
       *Redo:* Sokovia (it rises off the top of the strip, so the best part is out of sight: a real fault), Titan's moon, Battle of New York (a few faint streaks), Bifrost, Dormammu, Witches' Road (and drop the song's words),
       the Duat's scales (clear, but a drawing laid over the map). *Leave:* the jump point, and Tiamut's joke, but bigger. The way to do it: the map acts, over the whole screen, as Hela's ceiling and Battleworld do. Sokovia was the try; all of them are redrawn now ("All the rest", above).
     - **The owner decides what gets fixed next, and in which order** ("Give me the full list of eggs and we'll decide"). They have the numbered list of all 72. Don't start the queue below without their pick.
     - **The whole list, so nobody has to audit it again.** *Redesigned, 21:* Battleworld, the red illusion, the dance, Is this your king, I'm the Mandarin, the Expo, Hela's ceiling, ten rings, Loki's
       tree, Alioth, Daredevil, Strange, the Spider-Man villains, the Quantum Realm, the Raft's breakout and the six above; then the eight (above). **(Out of date from here: none are left to do, see "All the rest" above.)** *Was still to do, 10, in the order given to
       the owner:* Bifrost, Sokovia, Titan's moon, Tiamut, Dormammu; then Bloodstone, Witches' Road, the Duat's scales, Awesome Mix, the X-Men's powers (ten of them). *Maybe, only if asked, 4:* Assemble,
       Doom, Battle of New York, the jump point. The Compound's one egg is Everybody's home. *Leave alone:* Hulk, the
       Punisher, Defenders, Fury's cards, Iron Man, Worthy, Moon Knight, Winter Soldier, Fantastic Four, Thunderbolts, New realities, Whistle, Civil War, and the 24 that are small on purpose or open a page.
     Flashing: the safety rule for people with photosensitive epilepsy (WCAG 2.3.1): at most three flashes in any second over a quarter of the screen. A flash is a quarter of
     the screen going lighter and darker again together. Measured on the clips, counting strictly (up and down changes weighed equally, "together" tried as 3, 5 and 7 frames, the
     worst kept): the ten rings, the Mind Stone and the Uni-Mind 3 (right at the limit: don't add any light to them; the Uni-Mind's is lines sweeping by as the finger moves, its total light stays the same), Quantum Realm and Loki 2, the rest 1.5 or less. The Quantum Realm was at 6 before its letters were streaked outward (`rush()`) and its molecules lit from the
     middle only. The older percentages in this file's history counted any one spot changing, so letters rushing past read as flashing; don't compare the two.
     Rendering clips: a stepped clock has to step CSS and Web Animations too, or they run on the real one and skip where parts join (that was the "skips and spazes").
     Start a clip on the untouched page and show the finger, so it's clear how the egg starts.
     **Battleworld replaced the plain incursion** ("so it should start no matter what"): any world dropped on any other in the Atlas's Multiverse plays it,
     one Agent File entry (`battleworld`; `incursion` is gone). Also fixed there: a drop counts for the nearest world, a mouse's first drag is not dropped at
     once, and with reduced motion a dropped world goes back to its place. Live main still has the old behaviour.
  All of it is on main and the old code is out (see the top of "Where things stand"). The app is finished but for landscape: new eggs only one at a time, when a great idea comes up.
- **Main's push before this:** `80e1c25` (18 December 2026, "Go on step 1"): Stane, Vanko and Killmonger in the Raft; the Darkhold and
  the Accords in their own Collection files; rule names on tiles, chapter labels on archive cards, Drax's egg cut, the dance in
  Peggy's file, the FoX-Men box with Apocalypse and Dark Phoenix.
- **Main's pushes before that, all 28 November 2026:**
  - `07e1cf2`: the Mandarin's head, cap, topknot and beard 40% larger than the body's scale, the chin resting on the collar (owner:
    make the head and its features bigger so the body reads smaller; then lower it, it looked disconnected).
  - `df3ad75`: the Mandarin's figure and throne redrawn to the owner's reference (see the rule below).
  - `555032d`: I'm the Mandarin has the Mandarin on his throne again: robe with gold trim, hands on the arms, face, topknot, long beard
    (owner, with a video of the earlier version: "missing this figure on the chair. Add it and push").
  - `3afe4cc`: Hela's ceiling. After Thor: Ragnarok, pull her Raft file down from its very top to uncover Odin's ceiling; hold
    the full pull and it breaks to the mural. Also: no text can be selected anywhere in the app, and the Expo model plays through once
    a hold starts it.
  - `647071b`: three file eggs. *The dance:* in Steve's connections hold Peggy, or Steve in hers. *The Expo model:* hold Howard's
    connections. *I'm the Mandarin:* in Killian's Raft file hold his alias (the throne was empty here; the figure is back since `555032d`).
- **Two sessions worked in parallel on 28 November.** Their branches were merged, so all four branches carry both. Before pushing,
  fetch the branches and main, and merge anything new.
- **Test build:** https://claude.ai/artifact/LJbjs1D5nCM5BCKhqKdv4s. After any rebuild, republish `mockup-data/out/datapad-test.html`
  to it.
- **Egg Plan:** https://claude.ai/artifact/MBUUmqKYw5ZLeSrAsqhNHj (its picks are in the page's `picks` collection). It doesn't yet
  carry the new triggers or this round's verdicts.

### The owner's rules (always)

1. **Never push main without the owner's explicit "push", every time.** A yes for one push doesn't carry over to the next.
2. **Never describe a design in text: build it and show it** as a video (MP4) or a mockup. Text is only for decisions.
3. **Accuracy above all.** Verify facts against sources yourself, and follow a fix through to every place it applies.
4. **Think about usability.** What you only read scrolls; what you use stays put.
5. **When the owner asks what you think, say what you think.** Give a clear pick with reasons; offer options only for the owner's own
   calls.
6. **Don't change how something works unless asked.**
7. **Don't pull the Network's crews apart.** The loners stand by the crews they're tied to.
8. **Spoiler-free:** a file's details (items, incidents, locations, aliases, the Accords, the Blip) appear only once their title is
   watched.
9. **The universes' order, everywhere it applies:** Sacred Timeline, Beyond, Spider-Verse, FoX-Men, Pruned, Incursions. The Atlas tab
   for Beyond is called "Dimensions".
10. **Testing:** one full suite run per push, not after every egg or change.
11. **Commits end with** `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and
    `Claude-Session: https://claude.ai/code/session_01AurYACoMfLQPryHrWzYCaz`. Never put model names in commits or files.

The full list, with the reasons behind each rule, is in the Reference under "Standing rules from the owner", "What the owner cares
about" and "Mistakes not to repeat".

### Designing an egg (the owner's rules)

1. **Mock it before building it.** "Keep" in the Egg Plan means mock first; nothing goes into the app until the owner approves the
   mockup.
2. **Show it, never describe it.** Record it in the real app (the test build) at phone size, with a fingertip showing the gesture.
3. **Don't half-do it.** A weak mockup pushes an egg toward a cut.
4. **Fix exactly what the note says.** "No shake on break", "start the burn in the center" or "remove the lines" means that change
   only; keep the rest as approved.
5. **Spread eggs evenly** across pages and across sagas, films and shows. New eggs go to the least-represented places. Moving an egg
   needs a real new home and a plan, not just "move it to their file".
6. **Spread the triggers over the whole file,** not just names and connection webs: the ID card's rows, chips, the file number, items
   on file, scrolling past the top or bottom, two-finger gestures, leaving the file untouched.
7. **Tell the real moment, accurately.** Look the scene up and get its point right.
   - Hela's ceiling: Odin hid that the two of them conquered together.
   - Red Skull: his title card is taken up the blue pillar.
   - The Ten Rings sign: the two sabers in the middle.
8. **A full scene with many moving parts that tells a story** (the Champions, the Hex, Black Widow), never a picture popping in and
   out.
9. **Build real assets for it.** Don't lean only on the app's existing pieces (network nodes, file boxes, bouncing elements).
10. **No default style.** Each egg gets the look that fits its own moment, even one no egg has used before. Earlier eggs show that
    eggs vary; they aren't a menu to copy.
11. **A hold is not a tap.** Letting go after a hold never opens or triggers what's underneath.
12. **Every egg gets its Agent File entry:** its sector and place, "[ Classified ]" while locked, a hint after 10 taps and the exact
    steps after 20.

Not the owner's rule; a limit on my side: don't draw Marvel's own character designs (Loki's horned helmet, Hela's antler crown, the
film's Mandarin). Norse-myth figures and details (Odin's eye and spear, Thor's hammer, winged helmets) and original figures are fine.
The owner's own calls override it where made: Hela's ceiling is the owner's design (Loki's horned helmet, Hela's crown of blades), and
the Mandarin's figure on the throne went back in at the owner's request (`555032d`).

**Open question, not a rule:** many eggs wait until their title is watched (the Hydra barcode, Goose, Extremis, Drax, the Atlas
dimensions, the sling ring, and the four pushed on 28 November). The owner never asked for that; earlier sessions did it. The owner was asked
whether eggs should work from the start. Don't add a new "after the title" wait until that's answered.

**Superseded:** the 13 November note "never put an egg inside one file or one connection". The owner later moved eggs into files and
approved file eggs (Drax, Extremis, the three from `647071b` and Hela's ceiling).

### Egg status (28 November 2026)

**Superseded by the 24 December 2026 entry at the top** (no more filling places, no backlog of picks); kept for the record.

- **Pushed:** the dance, the Expo model (Howard), I'm the Mandarin (Killian), Hela's ceiling.
- **Mocked, waiting on the owner:** Ned (the Death Star, no shake), Red Skull (his title card up the blue pillar; Vormir left out), Namor (Talokan,
  Namor swimming past), Groot (the potted dancer), Rocket (the grabber takes Bucky's arm), the High Evolutionary (specimen tags),
  Gorr (ink), Ronan (the dance floor), Pierce (the Insight targeting display), Kaecilius (the Mirror Dimension fold), Agatha (purple
  ink, Agnes to Agatha).
- **Parked:** Selvig. The owner said it "needs more work"; ask what looks bad.
- **Still to mock:**
  - Villains: Stane, Vanko, Cross, Ego, Killmonger, the Supreme Intelligence, Dreykov, Fisk, Kilgrave, Cassandra Nova.
  - Objects: Mjolnir, Stormbreaker, the Orb, Iron Man's armor, Spider-Man's suits, the Nano Gauntlet, Kamala's bangle, the Aether,
    Daredevil's billy clubs, the Widow's Bite, Terrigen, the reset charges, Gambit's cards, the arc reactor, the Silver Surfer's
    board.
- **Triggers chosen for the villains still to mock:**
  - Stane: hold "Sonic paralysis device". Cross: hold "Armored M.O.D.O.K. body". Kilgrave: hold "Mind control by voice".
  - Killmonger: hold "Wakanda" under Factions. Dreykov: taps slide away until you find Natasha.
  - Ego: hold "Ego's planet" under Last known location. Vanko: swipe across the file.
  - Cassandra Nova: hold two fingers on her file. The Supreme Intelligence and Fisk: just opening the file, or leaving it still.
- **Also waiting:** 92 Egg Plan picks; 11 eggs moving to new homes still need mockups (the jacket to Coulson's file, among others).
- **The mockup code** lives only in the session scratchpad (`eggs/`: `rec.js` records an MP4; `e_<egg>.js` holds each egg's effect
  and its recorded gesture). It's gone when the session ends. The pushed eggs are in `index.html` ("three more eggs in the files" and Hela's
  ceiling). Ask the owner before committing the rest to the working branch.

### Build, test, push

- **Build:** `bash mockup-data/tools/rebuild.sh`. It builds main, the Network, the test build and the split `out/mainroot`, and it
  stops on any "no step", "no file" or "dup" line.
- **Test:** `cd mockup-data && bash tools/suite.sh <log>` (47 checks, about 12 minutes, log in `/tmp/<log>.log`). Run one test the
  way the suite does: `ROOT=$PWD/out/mainroot node tests/ctNN.js $PWD/out/mainroot/index.html`. Run the content check with
  `ROOT=<root> node tests/content.js <out.json> --full`.
- **Push main** (only on "push"):
  1. Make a worktree from `origin/main`.
  2. `git rm data.*.js` in it.
  3. Copy `mockup-data/out/mainroot/{index.html,network.html,data.*.js}` into it.
  4. Commit, then `git push origin HEAD:main`.
  5. Check that each file matches the build (`cmp`).
  6. Update "Where things stand" above and "Main's pushes" in the Reference.
  7. On the working branch: `git merge -s ours origin/main`, then push all four branches.
- **When eggs change,** update ct72's sector counts (the Raft has 6 since `531053e`).

### Open items

- The question above: should eggs wait for their titles?
- The record slips left for the owner (in the Reference under "Record slips left for the owner").
- Cut (owner, 24 December 2026: "Cut time machine and play page"): the Time Machine and the Play page, mockups removed from the source.
- Landscape stays; the owner revisits it after the eggs. Doomsday is on main (`531053e`); the eggs are the only thing left.


A Marvel watch tracker, built as a single-file PWA (a "S.H.I.E.L.D. datapad"). This page is everything a new chat needs to pick up the
work. **Read all of it before changing anything, above all "Standing rules from the owner" and "Mistakes not to repeat".**

## Starting a new chat

The owner uploads this file (`HANDOFF.md`) to the new chat; nothing needs pasting. **To the new chat:** this one file is the whole
handoff. Work on the GitHub repo `rdebraine248-code/mcu-tracker`, branch `ccr-5d4aa1b8-sj0vmn` (check it out; it is the source, main
is the built app). Read it in full before changing anything, above all "Standing rules from the owner" and "Mistakes not to repeat".
Ask the owner with options when something is theirs to decide or you're unsure. **Never push to main without the owner's explicit
"push".** If the uploaded copy and the repo's differ, the repo's copy on the working branch is newer.
There is only this one handoff file (owner, 5 November 2026, option 1: the second copy, `MCU_Tracker_Handoff.md`, duplicated it and
had to be edited twice; it's gone, and its checklist is below). Don't make another copy.

## Where things stand (28 November 2026)

- **main is at `3afe4cc`** (28 November 2026, the owner's "Push all three") and matches the source's build exactly. **Nothing is waiting on "push".** Full suite: 47 of 47 (ct74 and ct75 added; ct72 counts the Raft's two eggs).
- Before it, main was at `647071b` (another chat, the same night: the dance, the Expo model, I'm the Mandarin).
- **Hela's ceiling (28 November 2026, another chat; the owner's "Build and push to main"):** built on top of `647071b`'s source, on
  `ccr-0929741e-1c21qt`, then (owner: "Do whatever it needs to happen") fast-forwarded onto the working branch `ccr-5d4aa1b8-sj0vmn` and its
  mirrors, so all of them are the same. On main since `3afe4cc` (merged on top of `647071b`'s source). The working branch is the source again.
  (`mockup-data/tools/suite.sh <logname>`, logs to `$LOGDIR` or /tmp; it runs check, smoke, feat, ct32, ct36, ct37b, ct38 to ct66,
  ct35, content and swtest; ct67 and ct68 added 13 November 2026).
- **Build everything:** `bash mockup-data/tools/rebuild.sh "note for the test build"` (main build with the Network and Earth map put in,
  the Network rebuild in `network/src/prof`, the test build, the split `out/mainroot`). Then the suite, then (only on the owner's
  "push") the main push in "Build and push" below. `mockup-data/tools/lastgroup.js` dumps every file's runtime groups and steps (used to
  compare a file's last group with the Network's).
- **The test build:** https://claude.ai/artifact/LJbjs1D5nCM5BCKhqKdv4s (v191; republish `out/datapad-test.html` after any rebuild).
  It is main plus the parked mockups (the Time Machine, landscape stage 1) and the six Stones handed out (`MOCKUP BEGIN snapstones`).
- **The working branch** is `ccr-5d4aa1b8-sj0vmn` (source); mirrors `ccr-537d906a-oxzbql` and `claude/gracious-cray-lhdt2k`, pushed
  with it. After a main push: `git merge -s ours origin/main`, push all three.
- **What the last chats did (9 to 12 November 2026), all on main:**
  - The left-out characters in every universe (Sacred Timeline 514 files, the other universes 338, the film people under credited
    names 49), each drafted from transcripts and wiki pages and fact-checked by a second pass, then the owner's one-episode cut (131
    out). Briefs, scripts and every batch's checked file are in `mockup-data/unfiled/` (merge.py, validate.py, DRAFT/CHECK briefs,
    chk*.json, cut.json, filmnames/, oneepisode/, oneepisode_other/). merge.py rebuilds the q "unfiled" adds from the chk files.
  - VisionQuest in full through episode 8 (files, logs, Atlas, Network): `mockup-data/unfiled/visionquest/`.
  - Group fixes: dying at the turn keeps the group (`TURN_KEEP`), a past scene in a later title doesn't move anyone (`PAST_VISIT` in
    index.html, `split.json` "past" for the Network; ct66).
- **Found 12 November 2026 (new chat), on main `3cb8065` (13 November 2026, the owner's "Push"):** main `7e792af` lost VisionQuest's finale
  for three new files. Virgil Horton reads "The Client", Independent, with his episode 7 steps. Jocasta and Paladin also stop at
  episode 7, and Paladin's kind line is the old one. Cause: `7e792af`'s commit reran `unfiled/merge.py`, which re-appends its "unfiled" adds
  at the end of `answers_fix.json`, so VisionQuest's `q "vq"` edits to those files came before the files existed and the build
  skipped them (the 7 "answers: no file" lines no one read), and it rewrote their `ep_tags.json` entries back to the episode-7 ones.
  Fixed: devbuild applies `answers_fix` adds before edits; merge.py leaves the tags of a file a later op rewrites alone; the three
  tags are back as `af463e9` had them; Roxy Glass's Deke Squad stage is fixed in `chk08.json` too (it was only in answers_fix, so a
  rerun reverted it); `tools/rebuild.sh` now stops on any "no step", "no file" or "dup" line. Checked: the seven VisionQuest-touched
  new files equal `45d7459`'s exactly; nothing else in the files changed; in the Network only Virgil Horton, Jocasta and Paladin
  changed (plus the room's layout, as S.W.O.R.D. gains a member); merge.py now reruns with no change to anything. Full suite 38
  of 38 on the fixed build (12.5 minutes); test build v192.
- **Open with the owner (don't act without a yes):**
  - **The Civil War, a Network egg (test build v221; hub-src's `civilWar`, the owner's idea, 14 November 2026).** Hold the names on Tony
    and Steve's card (How they're connected): the card goes, and everyone you've met in the Sacred Timeline crosses the floor; Steve and
    Tony face off in front, the Leipzig airport teams line up behind them (Cap: Bucky, Sam, Wanda, Clint, Scott, Sharon; Iron Man:
    Natasha, Rhodey, T'Challa, Vision, Peter, Thaddeus and Everett Ross), Zemo alone behind the gap, everyone else on a side at random
    in the two crowds; blue and red, "Team Cap · Civil War · Team Iron Man" across the top; no group bubbles or names while it plays
    (`CW`). Then (owner: "the supporting ... as a semi circle half back around the main person ... Zemo is too close and looks like a
    referee ... Have this page be stagnant ... so I can scroll and see whos on what team ... then touching ... activates the 2nd half of
    the egg with a big finish"): each team in a half circle behind its leader; Zemo far back in a dark pool, dimmed; the stand-off holds
    while you pan and pinch; a tap plays the finish (`cwFight`): Steve and Tony clash, Scott grows into Giant-Man, Wanda's red throws three
    of the other side back, Vision cuts his line, Peter webs Steve's shield, then both crowds charge and fight all over the room, and
    everyone goes home. That finish was rejected ("the supporting character fight looks awful. the ensemble fight is a mess and is not
    an even spaced out well staged single red v blue sea ... it blinks into their original color"); now (test build v214): the airport
    duels as the people themselves, each pair circling with small sparks where blows land (`CW_DUEL`: Steve and Tony, Bucky and T'Challa,
    Sam and Rhodey, Clint and Natasha, Wanda and Vision with red and gold glows, Scott growing into Giant-Man via `CW.size` until Peter
    brings him down); then one even sea (`cwSea`): everyone in blue-and-red pairs on a honeycomb, each pair trading blows; then home
    (`cwEnd`): each walks back from where they stood, colour easing to their group's (`cwHome`), zoom held unfolded so no one jumps into
    a bubble, and the floor's names and Earths fade back in once all are home (`cwFade`).
    Then (owner: "SC, ER, and TR aren't doing anything ... support fight starts then ensemble fight starts. They should be evenly spaced
    out ... like a staged choreographed play ... a harmonic sea of blue v red. the transition back to normal looks great"; test build
    v215): Sharon duels Everett Ross; Thaddeus Ross leads Team Iron Man's crowd (he isn't at the airport); the duels never stop, the
    crowds pour in round them; the sea is an even stage (rows 96 by 74 apart, every other row offset, the middle left to the duels),
    every pair moving in time with a ripple running outward from the middle. Then (owner: "too much like dancing than fighting ... they
    turn like ballroom dancers. their 1v1 movements need a little bit eraticness"; test build v216): no circling; each pair faces off on
    its own axis and fights on its own uneven beat (`cwJab`: every 260 to 900 ms one lunges, the other is knocked back or slips aside,
    small shifts between), the fighters stepping sharper than the room (`kFight`), a spark at each contact, none over the header.
    Then (owner, 14 November 2026; test build v217): the duels and the crowds' fight start together; Zemo steps out of the shadows to an
    empty spot just behind the duels when it starts (the sea used to close over him); the title reads "Team Cap vs Team Iron Man", as
    the film's own campaign put it (owner: "should be X vs Y").
    Then (owner: "the transition from normal network into egg is jarring ... the bubbles move into position too quickly, they should
    MOVE there not ZIIIIP there"; test build v218): the card slides away, the camera drifts slowly (`glide.ms` 1600, eased), people ease
    out of their group bubbles (`CW.unf` over 900 ms) while the floor's names and the Earths fade out, and everyone walks to their spot
    on an eased path that takes longer for a longer way (`cwMove`, 900 to 2600 ms), their colour turning from their group's to their
    side's as they go (`cwGo`); the duellists and the sea's pairs walk to their spots the same way and start fighting on arrival.
    Then (owner: "the launch ... still jumps into the animation and looks a bit off with how the card and lines disappear, when the fight
    begins they go back to their original color then back again"; test build v219): the room as it stood, card lines and all, is
    snapshotted and fades away over the live one (`#cwShot`, just over the room, under the header) while the card slides off; everyone
    holds where they stood until their walk begins; only that first walk turns their colour (`cwMove`'s `turn`), so the walks into the
    duels and the sea keep their side's colour.
    Then (owner: "the start of the egg still jumps the bubbles down relative to where they were when the popup was open"; test build
    v220): the stage is set where the camera already looks (`cx = cam.x, cy = cam.y - 40`), so the camera never moves at the start (it
    used to glide down from the card's lifted view to the two's midpoint); the pull back to see both sides starts 1.5 s in, while
    they walk; a glide given a future start no longer runs backwards (k clamped at 0). Measured: every bubble still for 700 ms.
    Then (owner: "What happens when some supporting characters havent been found yet or if there are an uneven number"; v221): it
    never starts before Civil War is watched (Steve and Tony are connected from The Avengers, so it could have spoiled it); anyone not
    met is left out and their half circle spreads evenly; a duel missing one side is dropped and the other fights in the crowd; the sea
    takes full pairs only, and anyone left over joins a pair on their own side as a third, two on one, at their teammate's shoulder.
    Checked with T'Challa and Natasha unmet: five duels, no empty cell, no one idle.
    How it starts: in the Network, Steve's card, tap Tony in his connections (How they're connected), hold the two names for a second. Built in hub-src without a mockup switch (network.html on main would carry it): a
    main push needs the owner's yes and its Agent File entry. **The egg plan:** an egg in every main file (owner: "EVERY (or most) main
    characters/bad guys/items get an index egg (even if its moving the character box ones over) then a few other supporting/minor ones
    too to make it truly secret"); tier counts by titles a file is in: 5+ titles 107 (Compound 54, Raft 10, Collection 43), 3+ 302.
    The Agent File already tracks every egg with locked rows and hints; at this size it needs a section per index.
    **The egg plan page:** https://claude.ai/artifact/MBUUmqKYw5ZLeSrAsqhNHj (picks in its `picks` collection, read with ArtifactData):
    107 ideas, tier 1 (Compound 52, Raft 5, Collection 35; 18 moved from boxes; the Tesseract stays; specimens left out) and 15 secret
    ones in minor files. Each fact-checked against the titles before listing; each kept one is mocked up before it's built.
  - **The Play page (test build, `MOCKUP BEGIN play`; owner, 13 November 2026: "a page to play as though this datapad is in universe
    ... fully interactive play place"; asked which room: "Mock them all up so I can decide what to keep/cut/improve").** A Play
    button on the test build's dock opens four rooms as tabs, each open once its title is watched: the Workshop (the Collection's
    armor you've seen, as a turning hologram: suit up, diagnostics, repulsors, flight), the Compound (incidents you've watched as
    alerts; send up to four heroes you've met; the debrief marks who really answered, from Damage Control's `who`, and shows the real
    outcome), the Bridge (four rotors, lift off once all spin, cloak, a threat scan), the TVA (the Sacred Timeline branching; prune
    with the TemPad's three charges before it breaks). Flagged to the owner: dispatch sits near the cut War Room and the banned lineup
    builder. The icons-in-the-title-row dock was tried and dropped (owner: "Do the dock as before").
  - **The 16 new eggs, a pool offered (13 November 2026), waiting on the owner's picks:** Network: Forget me (No Way Home), The
    Council (Kang's variants); Comms: Commercial break (WandaVision's ads), Trish Talk (Jessica Jones); Compound: Sweet Christmas (Luke
    Cage), The switchboard (Agent Carter), Ironheart's suit; Collection: Cerebro (X-Men), The Iron Fist, Captain Carter's shield (What
    If); Damage Control: Task force (Born Again), Maximum effort (Deadpool & Wolverine), Midland Circle (The Defenders); Raft: Plastic
    prison (X2), Smile (Kilgrave); Paths: The dance (Endgame). First four proposed: Assemble and Hello, Peter. moved, Commercial break,
    Plastic prison. Each mocked up with an MP4, every line and scene checked against its title first.
  - **Eggs: an even spread (owner, 13 November 2026).** Story holds 39 of the 64 eggs (Atlas 14, Logs 4, anywhere 3, Comms 2, Agent
    File 1, Paths 1; Network, Compound, Raft, Collection and Damage Control none); by source Infinity Saga 32, Multiverse Saga 22,
    Marvel TV 4, the Extras 4, whole MCU 2; films 46, shows 16. The goal: an even spread over pages and over sagas, films and shows.
    Rules from the owner: never put an egg inside one file or one connection ("Having like 3 eggs in an index of 600 would be
    impossible to find"); a move needs a real new home and a plan, not "move it to their file"; new eggs go to the least-represented
    pages and must be full scenes with many moving parts that tell a story (the Champions, the Hex, Black Widow), never a picture
    popping in and out. Moves decided: **Assemble to the Network** (the Avengers' group in the room) and **Hello, Peter. to the Raft**
    (its Spider-Verse tab). Stay where they are (owner): the Uni-Mind ("not a fan"), One last page ("a big fury moment"), Redacted
    ("thunderbolts through and through"), Glorious purpose ("paths aren't timelines", and the Sacred Timeline page is already
    "Loki galore"). 16 new eggs (to 80, a fifth Agent File page) "could work", in the lesser pages, high quality. The audit page
    (https://claude.ai/artifact/C3UE6Zb2qccNeG5DxF2jAX, "move into files") is superseded: don't use it.
  - **The Mind Stone egg, redesigned, on main (`6f8eba9`, 13 November 2026).** The original web kept and taken further: Ultron's red
    web spreads from the finger over the whole screen with depth (near and far points drifting with parallax, two fibres braided round
    each thread, a fainter web behind); let go too soon and Ultron wins (red, as before); held, it turns gold and every thread
    straightens into the Mind Stone's cut as a wireframe, glows, then shrinks into the finger and the Stone wakes there. Tried and cut
    on the way: a re-enactment of the lab (J.A.R.V.I.S.'s gold sphere, Ultron's blue cloud: "looks bad"), and the threads burrowing
    into the titles and the dock ("I hate the lines that quickly run through the titles").
  - **A new chapter organization for the Multiverse Saga.** The owner asked for one from scratch; the proposal (12 November 2026) is
    seven chapters: Aftermath (WandaVision, The Falcon and the Winter Soldier, Black Widow, Hawkeye); Fractures (Loki S1, No Way
    Home, Multiverse of Madness, Quantumania, Loki S2); Gods Among Us (Shang-Chi, Eternals, Moon Knight, Werewolf by Night, Love and
    Thunder, the Holiday Special, Vol. 3); New Blood (Ms. Marvel, Wakanda Forever, Eyes of Wakanda, Ironheart, Agatha All Along, The
    Marvels); The Kingpin's City (She-Hulk, Echo, Born Again S1, S2, One Last Kill, S3); Shadow Government (Secret Invasion, Brave New
    World, Thunderbolts*, Wonder Man, VisionQuest); Last Stand of the Multiverse (Deadpool & Wolverine, First Steps, Brand New Day,
    Doomsday, Secret Wars). The owner hasn't decided; the next step offered was a two-chapter sample (opening and closing text) first.
  - VisionQuest stays Chapter 9's last title for now (owner). If a later title confirms on screen that the Ten Rings' adamantium came
    from the Celestial, VisionQuest moves to Chapter 10 after Born Again S2 (agreed reasoning, 11 November 2026).
  - VisionQuest episode 8 had no transcript: its steps, ties and log lines rest on Wikipedia and recaps. When a transcript appears,
    check them against it.
  - Offered, not taken: files for What If's Bruce Banner (#3) and Bucky Barnes (#19) versions (their ties were left out).
  - Seen, not changed: the Your Friendly Neighborhood Spider-Man Otto file dates Ross's arrest of Octavius #9; the transcript has #8.
  - The Snap and its report: the owner said they'd test on the phone; feedback may come (animations, the report's words, the memorial,
    Last seen).
  - Parked (don't raise): the Time Machine. Landscape stage 2 left: the indexes and their files, dialogs, pills, eggs.
- **History:**
  - Main's pushes, newest first: `94a8715` (29 December 2026, "Once that is done, push": the dock on the side where the bottom of the phone is, Venom's bubble; 33 of 33 covering tests); `bc57820` (28 December 2026, "Push the index fix ... Can we oush those fixes too?": titles in records open field reports, the bug sweep; 88 of 89, the last one a test corrected); `69b2b23` (28 December 2026, "Yes push it": the old Paths page back, its names a step larger); `28efff3` (28 December 2026, "Yes run the full suite and push it all": the sideways pass, new emblems, Thor's hammer egg, Story tops, Paths' names, Logan's files; 85 of 85); `7979614` (28 December 2026, "Push fields report on main": the field reports); `45a18db` (28 December 2026, "Push": pills take a touch only where they're drawn); `95a87dc` (28 December 2026, "take it off those 6 and push": six eggs no longer wait for their film); `b72c0d9` (28 December 2026, "Good, push it": Damage Control's egg); `138b7fc` (27 December 2026, the owner's "Push": every egg redone, the Archives tile, the old egg code out); `531053e` (24 December 2026, the owner's "Whatever is fully approved, build and push": Avengers: Doomsday, the converging timeline, Battleworld, the Supreme Intelligence egg, VisionQuest 8 and Manitowoc fixes; 48 of 48), `80e1c25` (18 December 2026, "Go on step 1"), `3afe4cc` (28 November 2026, the owner's "Push all three": Hela's ceiling (ct74); no text selectable anywhere in the app; the Expo model plays through once a hold starts it (ct75); 47 of 47), `647071b` (28 November 2026, the owner's "Push all 3": three new file eggs, the dance (Steve and Peggy, after Endgame), the Expo model (Howard, after Iron Man 2) and I'm the Mandarin (Killian, after Iron Man 3; the broadcast shows the throne empty, no drawn Mandarin); 67 eggs, a fifth Agent File page; 45 of 45), `ed3447b` (16 November 2026, the owner's "Push": universes in order in the Network and the Atlas's Multiverse list, the Atlas's Dimensions tab, the Network's loners by their crews; 45 of 45), `34a95c1` (16 November 2026, the owner's "Push": Vision's and Tommy's VisionQuest records back from under STEP_AUDIT, the record slips fixed, two dead fixes removed; 45 of 45, content check 0 failures), `5d71bf4` (16 November 2026, the owner's "Push": the indexes and the Network's tabs faster, the Network preview whatever the tab, VisionQuest's names 5 to 8; 45 of 45), `11a8aba` (16 November 2026, the owner's "Push": the Classified pop-up's cards keep the dots' order, and two-line places fit; 44 of 44), `df57380` (16 November 2026, the owner's "Push": the Agent File's Classified by sector, a full-size pop-up per sector; 44 of 44), `f9ab374` (16 November 2026, the owner's "Push": a faction tapped in a file reached from another index opens that index's own list, not the list under it in the other index (Wanda, the Darkhold, Aida, Independent); `collShow`'s `g` only for a list of the same index; ct71; 43 of 43), `d75435a` (15 November 2026, the owner's "When it's done push": the S.H.I.E.L.D. files, one layout for the three indexes; researched fields for 470 main files in every universe, spoiler-free by title; 36 record slips fixed; 42 of 42), `8e07d89` (14 November 2026, the owner's "Push the Watcher fix too": the Watcher's egg keeps its backdrop as it breaks; 41 of 41), `210e046` (14 November 2026, the owner's "push the 3 things": Drax's and Pepper's eggs, the Watcher's egg fixed; 41 of 41), `c0e0886` (14 November 2026, the owner's "push. Now the eggs": the Civil War egg in the Network, recorded in the Agent File as egg 65 when its finish plays; the Agent File's pages grow with the eggs, sixteen or fewer a page, so 5 pages of 13; 40 of 40), `0d8ae71` (14 November 2026, the owner's "Push.": a character log covers the dock however it was
  - **Egg mockups (November 2026):** the recorder and every mockup are in the session scratchpad `eggs/` (rec.js, e_<egg>.js); approved and pushed: the dance, the Expo model, I'm the Mandarin. Owner's rules from this round: build real assets for each egg, not only the network and the file's boxes; no single default style (not the network, not bouncing elements, not drawn polygons), each egg its own look; spread triggers over the whole file (ID card rows, chips, sections, scroll past the ends, two-finger gestures), not just names and webs. Don't draw Marvel's own character designs (Loki's horns, Hela's antlers, the MCU Mandarin); Norse-myth figures and details (Odin's eye and spear, Thor's hammer, winged helms) are fine. Waiting on the owner: Ned, Hela, Red Skull (his title card up the blue pillar), Namor, Groot, Rocket, the High Evolutionary, Gorr, Ronan, Pierce, Kaecilius, Agatha; Selvig parked; still to mock: 10 villains and 15 objects.
  opened, from the Network, a file or Paths; ct68; full suite 40 of 40). Before it `cba03a9` (13 November 2026, the owner's "push landscape": landscape stage 1 and stage 2 so far,
  promoted from the test build (the dock as a rail on the right, Story's side panel, open boxes in one column with a compact head, the
  Network's one-row bar and its card as a side panel, every title at one height), and the Network's card scrolling as one piece
  upright; full suite 39 of 39). Before it `6f8eba9` (13 November 2026, the owner's "Sure push": the Mind Stone egg redesigned; full suite 39 of
  39). Before it `4621b25` (13 November 2026, the owner's "Push.": the Network's Jack fix, network.html only;
  full suite 39 of 39 with ct67). Before it `3cb8065` (13 November 2026, the owner's "Push": VisionQuest's finale back for Virgil Horton,
  Jocasta and Paladin; full suite 38 of 38). Before it `7e792af` (pushed 12 November 2026, the owner's "fix it that way and push": a past scene in a later title no
  longer decides anyone's group, Sitwell, Pierce, Rollins, Rumlow, Yondu, Foggy, Janet and others; full suite 38 of 38 with ct66).
  Before it `45d7459` (pushed 11 November 2026, the owner's "push when ready": VisionQuest in full, files, logs, Atlas and
  Network through the finale; full suite 37 of 37). Before it `d5c26f9` (11 November 2026, the owner's "Push": dying at the turn keeps the group, Darren Cross in
  Kang's Empire and eleven others; full suite 37 of 37). Before it `99945b6` (pushed 10 November 2026, the owner's "Ok same treatment then push": the left-out characters in every
  universe, the film people under credited names, the one-episode cut (131 out); 2,257 people in the Network; full suite 37 of 37).
  Before it `3e49355` (8 November 2026, the owner's "Push westview and 6degrees": Westview's six residents and Six Degrees, on for
  everyone). Before that `25102ef` (pushed 7 November 2026, the owner's "Push it when ready": the Snap's dust both ways, shared names, no page
  twice running, never on Paths; full suite 37 of 37). Before it: `85527b0` the Snap report and its fixes; `54e3e93` the Snap across the app; `0c7fb46` the Network's Groups line, no hidden universe code, the 1988 Peter Quill with the
  Pyms, Dazzler and Carnage staged; `823d296` Extras character boxes name their universe tab; `6598b5f` new Earths fade in; `ec353bb`
  new groups pop in, the link card's height; `171f2bf` New Asgard from Endgame on, circles from their own titles; `290c01f` Alioth in
  The Void; `3cd6996` the split launch page; `3e844a5` audit parts 6 to 9, the Watcher; `48f2c51` the "No signal" fix; `b5e096e`
  mutual connections; `6f22626` How they're connected slides up.

- **On main (`25102ef`, 7 November 2026; after `85527b0`; owner: Paths "6 times in a row"; "during the bring back Paths sometimes
  dust 1 or 2 away"; "consistent dust away on away and dust back on bring back"):** the page is never the same twice running
  (`state.snapPg`); a shared box or line that keeps some of its people loses only the lost part of its name, by dust, and gets it back by
  dust (`snapNameParts` and `snapNarrow` on the Characters page, `snapSvgParts`, `snapSvgSlide` on Paths); nothing dusts away while coming
  back (the detector now also logs any dust-out during the undo); a shortened name keeps the whole name's colours (`snapNameHtml`).
  Then (owner: "network bring back has no dust"): coming back, the ash gathers in on every page (flakes start where they would have
  drifted and fly in, `inb`; the Network's dust-in runs 1.8 s). The detector keys names by their box or line, not their text.
  Then (owner: "cut the paths as a page where the snap animation takes place ... it doesn't fit"): Paths is out of the page cycle; it
  still changes with every Snap (lines and names go with their people), quietly. The animation picks from the Network, Characters, the
  Compound and the Raft. `SNAP_PAGE = "paths"` still plays it there, for the tests.

- **On main (`3e49355`, 8 November 2026): Westview** (owner: "Do the Westview residents ... have files or network bubbles?"; "Yes do
  both"). Six new Compound files (`answers_fix.json` A, q "westview"): John Collins (Herb), Sarah Proctor (Dottie Jones), Harold Proctor
  (Phil Jones), Isabel Matsueda (Beverly), Abilash Tandon (Norm), Arthur Hart (Vision's boss; his real name, Todd Davis, is only
  mentioned in Agatha All Along, so the file keeps Mr. Hart's), each with its episodes (`ep_tags.json` st) and its sitcom name as an
  alias, like Sharon Davis's. In the Network they stand in a new "Westview" group (`rel/out1.json` places, with Ralph), and 20 ties
  (`rel/westview_out.json`, read by relbake's keep list; `rel/ep_tags.json`): Ralph Bohner's six (Wanda, Billy, Tommy, Vision,
  Agatha, Monica; he had none), the residents' with Wanda, Vision, Agatha, each other, and Mr. Hart with Sharon Davis. Sources: the
  episodes' Wikipedia plots and the MCU wiki's pages (its API, user agent mcu-tracker-research/1.0; WebFetch is refused). Left out:
  Dennis the mailman (no real name). The Network was rebuilt in full; only the six people and three WandaVision episode titles changed.
- **Adding the left-out characters (owner, 8 November 2026: "Just do it I guess", leaning to main, recurring and named film parts;
  then: "they won't have had the writing and quality passes ... Just do it").** The owner's rule for who counts: a name, lines, a part
  in the plot, judged on screen and never on billing (the first list's "main / recurring / top-billed" tiers came from the wikis' credit
  lists and were wrong: Elias Spector "main" for one flashback, Tullk and Eir "top-billed"). Sacred Timeline first. Selection: every
  candidate's MCU wiki biography (scratchpad `wv/bios.json`), 410 single short scenes left out unjudged, 1,664 judged one by one
  (`sel/BRIEF.md`, outputs `sel/o*.json`: 689 in), then an independent second check from the full pages (`sel/VERIFY.md`, `sel/w*.json`),
  which also drops anyone a group file already covers (The Warriors Three, The Castle family). Then two sample files through every
  pass (sourced draft, independent fact-check, writing pass, Network ties, build and suite) shown to the owner before the rest
  (the "small sample first" rule). Agents that judged by script or wrote one reason for everyone were sent back: check `why` lines
  for repeats before trusting a batch. The full list of who is missing, all universes: https://claude.ai/artifact/YUF7vMo4qR9v7wJ53hSvj3.
  Second check done (857 checked from full pages, 184 flipped): 626 Sacred Timeline people in (`sel/final_in.json`). Each file still
  has to pass the name rule when drafted: a name only counts if the screen says or shows it (credits don't count), so Cameron Klein
  (never named on screen) is out, and a name first shown later is staged (Evanora is "Agatha's mother" until Agatha All Along #6).
  **The sample (test build v183, working-branch `332a7ec`):** Nic West (Compound, Doctor Strange and Multiverse of Madness, ties to
  Strange and Christine) and Evanora Harkness (Raft, WandaVision #8 and Agatha All Along #5, ties to Agatha and Alice), new ties in
  `network/rel/unfiled_out.json` (in relbake's keep list), new adds in `answers_fix.json` with q "unfiled". Waiting on the owner's
  look before the rest.
  **The owner's answers (8 November 2026):** (1) crew members inside a group file (The Hood's Crew, Sarge's Crew, The Warriors Three,
  the Howling Commandos, The Wrecking Crew, The Monster Hunters) get their own files too, and the group file stays, as S.H.I.E.L.D.
  does; (2) Evanora's coven is The Salemites from WandaVision on (the on-screen name, no spoiler); (3) the hospital: rename only if
  no title says "Metro-General" on screen. Daredevil does (Claire's hospital), so it stays Metro-General Hospital.
  **Owner, 8 November 2026: "Dennis group should not be presto wth because thats what it says on his shirt? His group is obviously
  westview residents."** A logo on clothes is not a group; go by how the story groups people. Dennis stands with the Westview
  residents (Network place in the Westview circle, file `tm` Independent like theirs). Both briefs (`mockup-data/unfiled/DRAFT.md`,
  `CHECK.md`) carry the rule.
- **The left-out characters, built (10 November 2026; test build v185, full suite 37 of 37, waiting on "push").** 514 new Sacred
  Timeline files (299 Compound, 215 Raft; 15 of them from the owner's re-check of the 391 film and Disney+ people the weak first pass
  had judged out: Costel, Zrinka, Gef, Greller, Yakan, Ponytail Express and others). First 499 plus the two samples, 1,382 new Network ties (all by id, in `network/rel/uni/newfiles/extra_unfiled.json`; the
  samples' by name in `rel/unfiled_out.json`), the Network now 1,987 people. Everything for it is in `mockup-data/unfiled/`: the
  briefs (`DRAFT.md`, `CHECK.md`), `validate.py`, `merge.py` (rerunnable: rebuilds the adds from all `chk*.json`), the 40 checked
  batches and `dropped.json` (135 people the checks dropped, each with why: no name said or shown on screen, no lines, already in
  the app, or drafted twice). How it ran: 40 batches by title, each drafted from the wiki and episode transcripts
  (springfieldspringfield.co.uk), then an independent fact-check of every claim, every drop re-tested, then the format check. People
  only in Agents of S.H.I.E.L.D. seasons 6 and 7 got `by-st-` ids (they stay in Beyond). Owner rules applied: a name the story says
  or shows (credits don't count, staged until said); a logo on clothes is not a group; crew members get their own files and the
  group file stays (Hogun, Fandral, Volstagg in The Warriors Three; the Hood's Crew); footage-only appearances (archive footage, a
  play) are not steps. Shared names: hub2's `APART` keeps five villains apart from same-name heroes (O'Connor, Grace, Tomas, John,
  Diego), its `NOTV` keeps 21 same-name people in one universe from being linked as other versions, relbake's `BY_ID_ONLY` takes
  the shared-name new people by id only. Notable drops: Tullk and Eir (never named on screen), Gabe Jones, Falsworth and Dernier
  (named only in the credits; the Howling Commandos group file covers them), Cameron Klein (credits only). VisionQuest covered to
  episode 7 (episode 8 had no source yet).
  **Next (owner: "do the same for the other universes"; "What If episodes are basically mini movies"):** 1,111 candidates in the
  Spider-Verse, FoX-Men, Pruned and Beyond (scratchpad `sel2/`, one careful pass, `VERIFY.md`): each What If episode judged as its own
  short film; a version of someone the app names elsewhere goes by that name (no name test), judged on lines and story part. The
  wikis started answering 429 under 20 parallel readers: unread people are marked "pending" and checked again later.
  **Owner, 10 November 2026: the name-on-screen rule is too strict for films** ("Their names needed to be said on screen is a
  bad rule i think. May times maybe characters won't have their names mentioned"; picked "Films only"). In films, someone cut only
  because the screen never says their name gets a file under their credited name when they have lines and a real part on screen
  (Doris Toomes, Erik's mother, Nixon, Eir, Tullk, Madame B., Morita ...). Shows keep the name rule.
  Done: 221 film people cut for the name re-judged (scratchpad `sel3/`, JUDGE.md; copies in `mockup-data/unfiled/filmnames/`),
  56 passed, drafted and fact-checked as batches 91 to 97 (FILMNAME.md over DRAFT2/CHECK2): 49 files merged under credited names.
  A credit that is only a description ("Jack's Father", "Kraven's Mother", "Shaman") is not a name: out unless another film's
  credits name them (Sope and Zawavari are named in Wakanda Forever's). Still out on lines or part: Doris Toomes, Eir, Troy,
  Anna Kravinoff, Thaddeus Paine, Retch, Jimmy O'Hoolihan, Abraham Cornelius; Toxin is covered by Patrick Mulligan's file.
  **Owner, 10 November 2026: the show counts are "Way too lopsided"** (Agents of S.H.I.E.L.D. near 200, Daredevil 100, the other
  Netflix shows around 50, films around 30); picked "Cut one-episode guests": a new show person whose whole presence is ONE
  episode is dropped unless that episode's plot turns on them (the episode's villain, the case or victim it is about), or
  ("Unless the connection is important like family, spouse, boss etc") they are family, a spouse or partner, or the boss of
  someone the app has a file for. People in more than one episode, or also in another title, stay.
  Done: 383 possible one-episode guests checked (scratchpad `sel4/`, CUT.md; verdicts in `mockup-data/unfiled/oneepisode/`), 97 cut
  (`unfiled/cut.json`, read by merge.py, which drops them and their ties). Calls on top of the checkers: a corpse is not an
  appearance (Seth Honicky out); a family or boss tie counts only to someone who stays on their own merits, not to another
  one-episode guest (Carlo Eastman, Dwayne Blaskowski, Ana and Manuel Silva out). Sacred Timeline after the cut: 1,135 people
  (Agents of S.H.I.E.L.D. 148, Daredevil 84, Jessica Jones 72, Luke Cage 70, Born Again 52, The Punisher 50).
  Owner ("Ok same treatment then push"): the same one-episode check on the other universes' shows (What If...? left out, its
  episodes are films), scratchpad `sel5/`, 185 candidates, 34 cut (verdicts in `unfiled/oneepisode_other/`; all 131 cuts in
  `unfiled/cut.json`). On main `99945b6`.
  **Under way (10 November 2026):** 360 selected, drafted in batches 51 to 79 (scratchpad `build/`, DRAFT2.md, CHECK2.md, copies in
  `mockup-data/unfiled/`), each fact-checked and merged as it lands (not on main). Calls made on the way, for the owner to see:
  - Silent appearances, one rule as the app's own files do it (Psylocke and Warren "among the mutants on Genosha"): a step when
    the person is part of what happens on screen (Tusk flocking to Genosha, Araki in the throne room as it vanishes, Caliban
    enslaved on the dam), none for a bare glimpse (Leech and Sunder "glimpsed among the Morlocks") or recap and photo spots.
  - merge.py settles shared names: the owner's retarget answers (Logan in Logan is the film's own Logan), each What If episode by
    its episode number (Ross, Natasha, Bucky), a title's lead over its variants (1994 Peter over the Spider Wars Spider-Men, Miles
    over Earth-42's Prowler), and leaves out a What If tie whose other side is a version the app has no file for (Bruce Banner in
    #3, Bucky Barnes in #19: both could get files under the versions rule).
  - Shows with no transcripts (1967 Spider-Man, most of the 1994 show, Spider-Man Unlimited): a name counts only when an episode
    plot summary uses it, not a cast list; unsupported statuses go to At large.
  - Ties between new people from different batches of one show: 240 candidate pairs (same episode, no tie yet, scratchpad
    `build/xpairs.py`), drafted (XTIES.md) and fact-checked (XCHECK.md) as chk81 to chk86: 106 ties, the rest skipped as shared
    crowds. All 338 new files are merged (sv 136, fox 135, pr 44, by 23); two have no tie (Governor Barkley, Master Mold 2055).
  - Seen on the way, not changed: the app's Otto file (Your Friendly Neighborhood Spider-Man) dates Ross's arrest of Octavius #9,
    the transcript has #8.
- **Supporting characters with no presence (owner, 8 November 2026: "How many other supporting characters not have presence in this
  app?").** A scripted sweep (the scratchpad's `wv/sweep.py`, cached; the MCU wiki's Cast and Credits lists through its API, matched by
  name, name parts and aliases against every file and Network name): of 127 title groups, 80 were found on the wiki (it has no Sony, Fox,
  Falcon and the Winter Soldier or Werewolf by Night pages under those names); 3,757 credited characters, about 1,900 with no file or
  bubble, 68 of them in two or more titles (Hogun and Volstagg, Maria Castle, Wanda's parents, Evanora Harkness, Anton Vanko, Falsworth,
  Cameron Klein ...). Approximate: some matches are false (a lone "Dennis" matched Dennis Dunphy), most of the rest are one-scene roles
  and real newsreaders. Agents of S.H.I.E.L.D. alone has 347. Waiting on the owner to say where to draw the line.
- **Six Degrees: zoomed out, only the groups holding someone lit stay bright** (owner: "all the groups are lit up").

## This chat's checklist (5 to 7 November 2026; all on main)

**The Network**
- [x] How they're connected slides up and scrolls like a person's card; its small height matches a person's card; no card opens slid up on its own.
- [x] Mutual connections under How they're connected.
- [x] New groups pop in, groups you knew glow; new Earths fade in while their groups pop (owner's pick of three).
- [x] Alioth stands in The Void.
- [x] The Crews line lost its hidden universe code ("Starforceby"); one "Groups" line on every card (teams, then the group they stand in); "Independent" instead of "No crew".
- [x] Circles: Sacred Timeline (184) checked, seven staged to their titles (Jane, Clint, Billy, Klaue, Jack Duquesne, Goose, the Collector); the other universes (126 people in 81 circles) checked: the 1988 Peter Quill with the Pyms, the zombie Vision Independent, Dazzler and Carnage staged.
- [x] Extras character boxes name their universe tab (the Watcher opens Beyond, and so on).
**Groups and data**
- [x] New Asgard from Endgame on (Thor, Valkyrie, Korg, Miek; Axl, Sif); Jane's New Asgard from Love and Thunder; Clint S.H.I.E.L.D. from Thor.
- [x] Audit parts 6 to 9: random 600 and the full content check; answers 60 to 63 applied (the Watcher's name and insignia, the slim launch page, Mordo's line kept, part 1 recount).
- [x] The coverage list (its own section): everything the app shows and what checks it; three gaps named.
**The app**
- [x] The "No signal" fix (sw.js buffers whole pages, 5 s fallback); the launch page split (2.97 MB plus `data.<hash>.js`).
- [x] The Snap across the app: a random half of everyone you've met, every universe, dead or alive (Thanos included: owner); lost from the Network, the Compound, the Raft, their boxes and Paths; played on one page you've found, at random; "Whatever it takes" brings them back.
- [x] The Snap's animations: the Characters boxes' own dust, light ash, random spots and moments, nothing over the header; lists close up and open round what stays in view; Paths morphs (lines matched title by title, no freeze); the Network draws the dust itself; a pop detector clean on every page both ways.
- [x] The Snap report: a priority message in Comms signed by the first survivor; the ticker's headlines (no totals); the counts without "of X"; the lost are only names, survivors open their file; a row on the Agent ID; the Vanished memorial as a full page (San Francisco's door, "+N more"), shared names with their Earth; Last seen in the Atlas (the Lost switch); "All accounted for" when undone.
**Parked (don't raise):** the Time Machine, Six Degrees, landscape stage 2.
**Offered, not taken:** reading every Network card on screen in every universe (the coverage gap the "by" got through).

## Notes on the November 2026 work (how each piece works and why; read before touching it)

- **On the back burner (owner, 5 November 2026: "I'll get back to these later"):** the Time Machine and Six Degrees, both mockups in
  the test build (see "Drafts: the Time Machine and Six Degrees" under Open items), and their open questions. Don't raise them; the
  owner will come back to them. They stay in the test build; mainprep cuts them from main, so a main push doesn't need them settled.
- **On main (`0c7fb46`) (6 November 2026): the card's Crews line off the Sacred Timeline** (owner: "Why do the crews end in by?"). A crew's
  key carries its universe after an invisible separator (`UK`, \u2063, and \u2064 for a circle named like a crew); `moreHTML` printed the
  raw key, so Beyond read "Starforceby", FoX-Men "...fox", and an off-timeline Independent wasn't filtered out. Now it prints the name
  only. Checked over all 1,480 people: no hidden marker and no "Independent" in any Crews line. Network only (network.html).
- **On main (`54e3e93`, 7 November 2026, owner's "Push"): the Snap across the whole app** (was the v164 mockup; folded in: the hooks lost their `MOCK` guards, the old box-only `snap`/`unsnap` and `dustSweep` went, a save from before keeps its lost boxes until undone (`snapLook`); only the free six Stones stay test-build only, `MOCKUP BEGIN snapstones`) (owner: "if Pepper Potts gets snapped, then her
  Compound file also goes ... his path goes, his character box goes"; answers: every universe; a team box only when every core member
  goes; a shared box drops the lost name on the box and its Paths line; the animation on one of the five pages you've found, at random).
  The Gauntlet's Snap takes a random half of everyone you've met (the Network's people, by file id, dead or alive; `netPool`), kept in
  `state.snapP`; `state.dusted` is now worked out from it (the boxes with nobody left, `SNAP_BOX`: each box's people, part by part).
  Hooks in main code, all behind `MOCK`: `boxName`/`boxNameHtml` (`snapName`), `mapHide`, `cpSteps`/`rfSteps` (`snapGone`), the
  Gauntlet's "Whatever it takes" check. The block is `/* MOCKUP BEGIN snap */` at the end of the script; its data is `var` and its
  helpers declared functions, because the app names boxes and checks files while it loads (a `const` there broke the load).
  The Network (hub-src, inert on main): `SNAPS` keeps the lost off the floor; `netSnapPlay` picks a tab it touches and a busy group,
  and the app draws the ash over the floor (`dzPaint` hands each one to the app's `snapAsh`; see the fourth egg review; their name only
  where the floor writes it, so nothing blinks or jumps), at random over 5 s; the room closes up on the
  Characters list's curve (`roomMove`) with the view on the group that kept the most people; undone, the room opens with their places
  empty and they gather back. The Characters page, Paths and the Compound and Raft use `snapBox` at random moments, with ash scaled to
  each thing's size (`snapAsh`; none off a Paths line), the lists closing up (`snapFlip`). Owner's dust rules from the videos: no
  screen-wide sweep, light ash only, random spots and moments, no zoom out when it's done. Test: `SNAP_PAGE` forces a page.
  - Owner, 7 November 2026: the Characters list closing up lost your place: it now closes up round a box in view that stays
    (`snapKeepTile`). Paths "looked funky": it was refitted, and sliding its lines didn't work (a line's stops and titles change
    with the lines around it); now the view keeps its zoom and place and the new map fades in under the old (`snapMapRedraw`).
  - Confirmed for the owner with Bucky alone: his Network bubble, Compound file and Raft file (`winter-soldier`, merged into him)
    go; "Falcon & Winter Soldier" reads "Falcon" on the box and its Paths line; the Thunderbolts box stays; his other-universe
    versions (`by-bucky-1991`, `by-zombie-bucky`) are separate people and stay (they can be lost on their own, by chance).
  - Owner, 7 November 2026: "Paths pop in before animating back in. Check each animation." Found by a pop detector (the scratchpad's
    `snapvid/app.js`: every tile, name, heading, row, group, Paths line, name, title and stop, before and after each commit; anything
    that appears or goes on screen without dust or a fade is a pop), run on each page both ways, several times each (each run is
    random). Fixed: Paths' titles and stops that only lost lines pass through now dust with them and back (`snapMapCols`); a
    Characters section heading or index group heading that empties goes with its last box or row, and comes back with them; a
    shared box's short name dusts out before its whole name dusts in; anything returning off screen is just there, and anything
    scrolled into view still hidden dusts in (`snapRest`); the lists come back redrawn in one step under the flash (they used to
    slide, which misjudged what was on screen). The dust there is now `snapFilt` (the boxes' own filter numbers) without
    `snapBox`'s full-screen canvas per item, which stalled the page for seconds with dozens of rows (rows then showed undusted).
    The Network: a group's name and an Earth's circle go with the last of their people and wait for them coming back (`dzFade`,
    `dzBack`, `landAt`). Last runs: no pops on Characters, Paths, the Compound or the Raft, both ways.
- **On main (`0c7fb46`) (7 November 2026): the other universes' circles checked** (owner: "Just do other circles and coverage list").
  All 126 people in 81 circles read against their titles; six doubtful ones checked against sources. Two showed early, now staged in
  `CIRC_FROM` (which now also takes other-universe people, keeping their baked circle key): Dazzler on Genosha only from X-Men '97 #5
  (she's Mojo's staff in the 1992 show), Carnage at St. Estes only from Let There Be Carnage (Venom's end-credits scene is a prison).
  Confirmed as they are: Leech at Worthington Labs, the Brood at Weapon X (X-Men '97 S2E5), Finesse with Daredevil (Your Friendly
  Neighborhood Spider-Man), Bruce Banner with the Apex. Kept, wording only: "The Essex Corporation" (the film's Essex House).
  The coverage list is its own section ("Coverage: everything the app shows").
- **On main (`0c7fb46`) (6 November 2026): one word, Groups** (owner: "I don't really understand the difference between circle and group
  ... As an end user the rule of crew seems arbitrary"). The reader never sees "crew" or "circle": the card's line is "Groups", the teams
  they've been in (as far as you've watched) and then the group they stand in now, so a family or a place is named like a team (Peter
  Quill: The Ravagers > Guardians of the Galaxy > The Quill family; Lila Barton: The Barton family). Before, 210 people standing in a
  circle had no line at all. The card's top line reads "Independent" (was "No crew"), like the crowd's name on the floor. Inside, crews
  and circles stay as they were. Rule: don't put "crew" or "circle" in front of the owner or on screen; say "group".
  - Beyond's circles (`rel/uni/by/circles.json`): the 1988 Peter Quill was in a one-off "The Avengers" circle with the zombie world's
    Vision (two worlds in one patch, apart from Wendy's Avengers). Recaps of What If...? S2E2 put him in the Pym household with Hope and
    Goose, so he's in "The Pym family" with Hope; Vision (hiding at Camp Lehigh, no team) is Independent. Beyond has one Avengers now.
- **On main (`823d296`, 6 November 2026): an Extras character box opened names its universe** (owner: "I went into characters and
  finished the watcher, went into networks and its just the sacred timeline stuff? Where's the beyond people and uatu and the what if
  people"). The Beyond tab only counted the Beyond the MCU chapter box or every title in it watched; the Watcher's box doesn't hold AoS
  S6, AoS S7 or Team Thor, so a Characters-path user never got it. `slNamed` now also counts the chapter's Extras box being opened
  (`MV_CHAPTER`). Applies to all four: the Watcher (Beyond), Sony's Spider-Men (Spider-Verse), FoX-Men, Pruned.
- **Since the last main push (5 November 2026):**
  - **How they're connected slides up like a person's card** (owner, 5 November 2026: "should also be scrollable and tapable starting
    at the top etc just like an individuals pop up"). On main (`6f22626`). The grip shows on it, it
    follows your finger and settles small or full, pulled down far it closes; small, it shows the first of it fading out (`#lBody`,
    24vh); full, the whole thing scrolls, always from its top; pulling down from the top of the list drags the card down.
  - **Mutual connections (owner, 5 November 2026: "when two people are selected in network, their mutual connections are shown";
    then "push mutual": no longer a mockup, on for everyone, on main `b5e096e`)**: under How they're connected, "Mutual connections · N": everyone connected to both, each with what they are to each of
    the two and that card line ("Friend · Steve ...", "Ally · Sam ..."), as far as you've watched; "None as far as you've watched."
    when there are none. In the room they stay lit, with a thread to each of the two. Tapping one shows how they and the one you're
    locked on are connected. `MUT` and `mutFill` in hub-src; no gate (`netMockOn()` now only shows Six Degrees' button). Steve and Sam: 22 mutual connections.
- **On main (`48f2c51`, the owner's "push"): the "No signal" fix in `sw.js`** (owner, 5 November 2026: "sometimes now the no network thing pops
  up again for often"). The Android app shows its offline page whenever the page itself fails to load. The old offline copy handed the
  page over as it streamed in and waited on the internet with no limit, so a 4.3 MB page cut off partway or stalled on a weak signal
  reached the app as an error although a good saved copy was there. Now a page (the app, or the Network in its frame) is handed over
  only once all of it has arrived; cut off, the saved copy answers; still downloading after 5 seconds, the saved copy answers and the
  new one finishes in the background for the next open. Found on the way: when network.html failed, the old copy put the whole app in
  the Network's frame (a second copy that could save over the first); each page now falls back to its own saved copy. Checked with a
  server that cuts, stalls and drops the page (`mockup-data/tests/swtest.js`: `node tests/swtest.js out/root ../sw.js`): old: cut and stall never load, the frame got the app; new:
  cut 0.6 s, stall 5.5 s, dropped 0.4 s, all the app, the frame the saved Network. Needs only sw.js on main; the phone picks it up on
  the next open online, and it reloads once as the new offline copy takes over.
- **The launch page is 4.34 MB** (main, 5 November 2026; 3.79 MB on 1 November, the content rounds since): over the "about 3.6 MB"
  this file asks for. The sw.js fix covers the error it caused; moving the 1.7 MB of filled-in data (files, episodes, news, messages) into
  its own file loaded after launch, like the Network, would bring it under 3 MB. Offered to the owner, not started.
- **The audit, parts 1 to 9, is done and on main** (since `0695617`, 4 November 2026; records `mockup-data/audit2/`, `STATE.md` ends
  "AUDIT DONE"). The checklist below had gone stale and still listed parts 4 to 9 as open; a chat on 5 November repeated that to
  the owner, and found the truth in git before running anything. Part 4 the Atlas (300 places, 164 of 187 leads closed, 3 left in
  `atlas/leads_left.json`; fresh 600 at 0%), part 5 the logs (fresh 600 at 1.3%), parts 6 to 9 (Damage Control and Comms 32 fixes,
  titles and insignia, the Multiverse and Incursions 26 fixes) checked and second-checked, but **parts 6 to 9 have no random 600 on
  record**, and the last full content check is from 3 November (`content_full.json`). Those two are what's left of the plan.
- **Part 1's sample recounted under the wrong-only rule (owner's answer 63, 5 November 2026):** of its 12 confirmed non-employer
  errors, 7 are wrong statements (Dottie's whole-show key, Ward's HYDRA a season late, zombie Zemo's and Joy's departures that never
  happen, Deathlok's order, zombie Ikaris in the Survivors, Comanche's ending) and 5 are missing (Matt's Landman and Zack, Fennhoff's
  Soviet army, the Doctor in Izel's crew, B'Kai undercover, Sam's Air Force): 7 of 612, 1.1%, inside the bar. Part 1 is locked.
- **Done 5 November 2026 (owner: options 1 and 2, "use a work flow"): parts 6 to 9's random 600 and the full content check.** Records
  in `mockup-data/audit2/s1105/` (`plan.json` seed 1105, `SAMPLE.md`, `LEADS.md`, `results.json`, `accepted.json`, `apply.py`).
  - Full content check (`content_full_1105.json`): no failures in 1,356 states and 15,896 texts; leads: 46 places, 38 alive-again.
  - The random 600, in proportion to each part (Damage Control and Comms 275 of 504, story lists and quotes 165 of 301, the Agent
    File 96 of 175, the Multiverse, Incursions and Watcher 64 of 117), each finding second-checked by an independent agent: wrong
    statements 1 (0.4%), 1 (0.6%), 0 and 0, all inside the bar: Eddy Costa's fallout line had no title (now Jessica Jones S2), the
    Doctor Strange & Wong box quotes Mordo ("Forget everything you think you know"): the owner keeps it (question 62, option C:
    "Put Mordo's line back"), so it is not an error to fix again. Also
    fixed, completeness: John King's loss line had no title (Ironheart), Hope van Dyne added to the zombie outbreak's losses.
  - The leads: 8 new Atlas entries (Dottie at the Griffith Hotel and the bank, Kasius and Sinara at the Lighthouse in 2091, Ward's
    men at Birch, Monica at Westview, Proteus home to Muir Island, Vision in Edinburgh), 16 At lines moved to the right place
    (One Last Kill is Queens' Little Sicily; Agent Carter S2's scenes are Los Angeles, not Hollywood; Sousa's 1955 rescue on
    Earth-19859's Los Angeles) or taken off, Agatha's ghost step Deceased (the owner's earlier call, never applied), X-Force's party
    step names Peter too. Left: 20 place leads and 37 alive-again leads, each checked and right as they are.
  - **The Watcher, settled (owner, 5 November 2026: "the name to be revealed after loki s1 when the multiverse opens ... the insignia
    and just the insignia unlock after what if (any check in what if even a single episode counts)").** His box is named after Loki S1
    or any What If...? episode (`charNamedNow`); his insignia, its watermark on the box and its badge wait for What If...? itself, any
    one episode in any list (`whatIfAny`, `embWon`, `wmHTML`); hint "Unlocks after any episode of What If...?".
  - On main (`3e844a5`, the owner's answer 60).
- **Michelle Jones's names stay as they are** (owner, 6 November 2026: "Forget michelle Jones it was my mistake"): "Michelle" for
  Homecoming, "MJ" from Far From Home, "Michelle Jones" from No Way Home, alias MJ. Don't reopen.
- **A new Earth arrives too; three ways to try** (owner, 6 November 2026: only for new Earths; "try three different versions").
  `EARTH_ANIM` in hub-src: 'pop' (the circle pops in just before its groups), 'fade' (it fades in while they pop), 'after' (it pops in
  once they've landed); in all three the Earth's name fades in last. A new Earth (all its people new) gets its arrival window when the
  reveal starts (`EPOP`, set in `reveal()`: a lone member's pop would otherwise end it early). An Earth you knew stays drawn. Recorded
  for the owner with Beyond the MCU from 0 to 100% and the Beyond tab opened (27 Earths, all new). Owner: "Definitely not after"; torn between pop and
  fade; Claude recommended fade; the owner chose pop ("Go pop and push"), then
  fade ("Actually go back and push fade instead"), so `EARTH_ANIM` is 'fade'. On main (`ec353bb`) with the group pop-in and the link-card fixes.
- **How they're connected, small, is a person's card's height; no card opens slid up on its own** (owner, 6 November 2026: "too
  tall on collapsed view it should be the same size a single persons pop up" and "it sometimes pops up fully open"). Small, the link
  card takes the height of the person's small card it came from (`--lbh`, `card._h1`; it was 369 px against 256). The "fully open"
  cause, found by driving every way in: a card closed while slid up (a tap on the floor) stayed slid up for the next one; `home()` now
  puts it back small (`self.cardReady` guards the start-up call). Back from a link card returns the person's card as you left it, slid
  up or not (`card._oneBig`). On main (`ec353bb`).
- **New groups pop in, groups you knew glow** (owner, 6 November 2026: "new groups should pop in and existing groups should glow").
  Zoomed out, a group whose people are all newcomers pops in like a person (a little past full size and back, 420 ms) at its first
  person's pop time, and isn't drawn before; a group with anyone you'd already met keeps the swell and blue ring. hub-src, the
  zoomed-out group loop (`gp`, `gs`). On main (`ec353bb`).
- **New Asgard from Endgame on** (owner, 6 November 2026, on Love and Thunder: "Shouldn't they all be new asgard from endgame onward?").
  `TEAM_AUDIT2`: Valkyrie, Korg and Miek New Asgard from Endgame (Thor names Valkyrie king of New Asgard there, Wikipedia's Endgame
  plot; not Love and Thunder); Thor New Asgard in Endgame (he lives there before the heist) and again in Love and Thunder once he
  leaves the Guardians (the Wakanda rule: Asgardian or living there), so `thor|Thor: Love and Thunder` left `TEAM_LEFT` and
  `split.json`; Sif New Asgard from Love and Thunder (she trains the children there); Axl New Asgard. "Asgard" (the people) stays
  for everyone before.
- **Clint is S.H.I.E.L.D. from Thor** (found with the above): his S.H.I.E.L.D. stage was keyed to Black Widow (the Budapest past),
  which sorts after Civil War, so he had no group in Thor and The Avengers. `TEAM_AUDIT2` A:clint-barton.
- **A circle shows only from the title that makes it true** (owner, 6 November 2026; the Network's circles never change as you watch,
  so Jane stood in "New Asgard" from Thor). `CIRC_FROM` in hub-src: [circle, title] per person; before the first they stand on their
  own. The circle check over all 184 circles found seven that showed early: Jane (New Asgard, now from Love and Thunder; owner's call 3C: not Valhalla, and Heimdall, Odin and the Warriors Three stay with Asgard), Clint (The
  Barton family, from Age of Ultron), Billy (The Maximoff family in WandaVision, The Kaplan family from Agatha All Along), Klaue
  (Klaue's crew, then Killmonger's heist crew from Black Panther), Jack Duquesne (Matt's resistance from Born Again S2), Goose
  (S.A.B.E.R. from The Marvels), the Collector (his museum; the Grandmaster as his brother is never said on screen). A new circle
  needs its title in `CIRC_FROM` when its name only becomes true later. Check: scratchpad-style `circ2.js` (each person's circles and
  the title each first shows at).
- **The audit never covered the Network's circles** (owner, 6 November 2026: "pretty pissed off that this was not caught in the
  audit ... This is the how many time I caught something that wasn't caught in the audit"). The nine parts checked records,
  connections and their stages, places, logs, reports, lists, the Agent File and the Multiverse; the circles (built in October) were in
  none of them, and the content check's too-early sweep didn't look at them either. Lesson: before calling an audit done, list every
  kind of data the app shows and name the part or test that covers each.
- **Alioth stands in The Void** (owner, 5 November 2026, asked why Alioth was "part of the Citadel at the end of time" but He Who
  Remains wasn't: option 1). The Citadel was only a circle the Network gives someone with no group; Alioth lives in the Void in all
  its titles and guards the way to the Citadel, so `HOME` in hub-src puts it in The Void. He Who Remains stays with the TVA, his group.
  A place is never a group (the screen never calls the Citadel an organization).
- The landscape layout is set aside (owner: "Ignore landscape for now").
- Ask every open question in one batch before any test run; the full suite runs only before a main push.

## Checklist (up to date, 4 November 2026)

**Done and on main**
- The owner's five notes: Bucky's groups (Wakanda from Black Panther, no group in The Falcon and the Winter Soldier, the Thunderbolts at
  the end); "in 2018" capitalization (already right); Bucky and Vision's stage and every "Now..." card line rewritten; the dock button
  on the page you're on goes back to its main page (every page); the Vienna bombing case linked from Ross's step, plus 391 more steps
  that name an incident.
- The wrap-up plan: the Files pass (89 fixes, checked twice); fresh random 600 rechecks (people 1.6%, Network 4.3%, files 1.2%, all
  fixed after a second check); the Network's last pass over all 7,357 stages (549 changes); the interactive report page.
- The owner's answers to questions 1 to 59, all applied after a second check:
  - Groups (1 to 24, 41): employers, schools, crews, support groups, familiars and the rest: 255 files. Finishing a school is leaving
    it, like dropping out.
  - Splits and merges: combined files split except Dum-E and U and the Toro brothers (25, 42); Gao's champions a group; Venom the
    symbiote alone (26); one Sabretooth file (27); Ralph Bohner's own file, "Pietro" until WandaVision episode 9 (36).
  - Earth numbers: Marvel's B numbers for the film worlds (28); Earth-6799 for the 1967 cartoon (29); no number for the Eminence (31);
    the X-Men as the database has them (52, option 1): original films Earth-41578, the changed timeline and Deadpool's world
    Earth-10005, Logan Earth-17315 with its own files and map (30); the changed timeline's Logan and Sentinels in their own files (35).
    Earth-TRN414 is gone (no source). Note: Earth-41578 and Earth-17315 come from the fan-run Appendix the database cites, not Marvel.
  - Broken-up groups end case by case (32); Robin Hinton stays active (33); the 1994 Electro and Fury tie dropped (34).
  - Names the screen never says are kept (37), except one that gives a reveal away.
  - Cover names until the reveal (51, 57): 22 people (the Goblin, Agnes, Sylvie, the Power Broker, Madelyne as "Jean Grey" and more),
    with kind lines, groups, aliases and the "Also on file" link held back too.
  - Places (39, 58): Wilfred Malick's estate, MJ and Ned's apartment, Elektra's childhood home, the Alchemax lab in Earth-1610B's new
    "Upstate" inset.
  - The calls left to Claude (44 to 50) made from transcripts; 54 to 56 needed no change; Iceman's office job (59); Mystique's groups
    including X-Factor as Val Cooper (53; Creed's "coalition" is only a newscaster's phrase, so he stays in the Friends of Humanity).
  - The Black Order (owner, 4 November): the four (Ebony Maw, Proxima Midnight, Corvus Glaive, Cull Obsidian), Thanos at the head;
    Gamora and Nebula are in "Thanos's forces" while they serve him and stay his children. "Children of Thanos" is what they are, not
    a group name.

**The close-out plan (owner, 4 November 2026: "Do the rest of the plan"), in this order:**
1. The Network's dock dot for every universe (option A). Done: on main (`c5d1946`, 4 November 2026, the owner's "push").
**The bar (owner, 4 November 2026): 1 to 1.5% wrong in a random 600** (it was 0 to 1%; "Let's keep going but 1-1.5% is a better
   window"). Over it, the part goes back through, targeted by the patterns the sample found, then a fresh 600.
2. A fresh random 600 of the Network's connections, so part 2 can be locked. Done 4 November 2026: 23 wrong (3.8%), all fixed after a
   second check (`network/rel/stage_fix_zzzzzzzz_sample5.json`, records in `audit2/net/ns5`). Over the bar, so it goes back through the
   part, **targeted by pattern** (owner's choice over a full re-pass): connections between two people who share no title, pairs both
   on screen after their last stage, a first stage later than their first title together, and every stage in Daredevil: Born Again,
   the Netflix shows and the 1994 cartoon; then a fresh 600.
3. The "Held" line under a file's entry, before the audit (owner: "I think I want a held line so maybe that needs to happen before
   step 3 audit"), so the audit covers it.
4. Audit parts 4 to 9, each with its second checker, its random 600 and the full content check. Done 4 November 2026 except parts
   6 to 9's random 600 and a fresh full content check (see "Where things stand").
5. The final round: the whole test suite, the owner's check of the test build, one push to main on their word, the handoff updated.
6. Landscape, stage 2, last of all (owner: "all the way at the end ... when all is said and done").

**Still open**
- (Updated 5 November 2026.) Everything in the old list here is done: parts 4 to 9, the Network's fresh 600 (1.5%), the Atlas leads
  (3 left), the Held line. Left: parts 6 to 9's random 600, a fresh full content check, landscape stage 2 (set aside by the owner).

**Not coming back** (owner's calls): the VisionQuest audit, the six October pitches, Doomsday and Secret Wars content.

## What the owner cares about

- **Accuracy first.** Every fact must hold up on screen. Verify it yourself against sources rather than asking the owner, and follow a fix
  through to every place it applies.
- **Completeness.** The indexes are meant to be a complete repository: "I could go to look up anything about anyone."
- **Consistency.** The same person, group or rule reads the same everywhere (hero and villain files, logs, boxes, Paths).
- **Intentional design.** Every visual element needs a reason for its shape and spacing ("proportion, intentionality, character").
- **Being asked, not surprised.** Questions come with clear options and a recommendation. Pushes to main wait for an explicit yes.

## Where things live

- **Repo:** `rdebraine248-code/mcu-tracker`.
- **`main`:** the built app that people use: `index.html` (every placeholder filled), `sw.js`, `manifest.webmanifest` and the icons. Nothing
  else goes on main.
- **Working branch `ccr-5d4aa1b8-sj0vmn`** (it carries on from `ccr-9703a988-d86jbb` and `ccr-260b58ec-boqbta`): the source. It holds `index.html` with its data
  placeholders still empty, `mockup-data/` (all the data, the build scripts and the tests) and this file. **Check this branch out**, not
  main. After every push to main it's synced with `git merge -s ours origin/main`, which keeps the source and records main's history.
  `claude/gracious-cray-lhdt2k` is a mirror of it from the October 2026 chat, and `ccr-537d906a-oxzbql` (the 5 November 2026
  drafting chat's branch) another: push all three, so they stay identical. This file (`HANDOFF.md`) is the only handoff.
- Helper scripts written during a session (agent briefs, change appliers, the faction builder) live in that session's scratchpad and are
  gone afterwards. Everything they produced is in the repo: `audit_fix.json`, `raft_teams.json`, `index.html` and the audit records.

## Build and push

All commands run from `mockup-data/`. Everything they write goes to `mockup-data/out/`, which is git-ignored.

```sh
# main: turns the mockup switch off, then fills the data in
python3 mainprep.py out/main_src.html && SRC=out/main_src.html python3 devbuild.py out/main.html
# the test build, for mockups only: everything watched, a "Test · start from" picker, a note card
python3 build_tb.py "what this test build is for"          # -> out/datapad-test.html
```

- `devbuild.py` reads `/home/user/mcu-tracker/index.html`, or `SRC=...` if set, and fills in the placeholders: `/*THREATS*/`,
  `/*ALLIES*/`, `/*COLLX*/`, `/*EPS*/`, `/*EPN*/`, `/*EPO*/`, `/*NEWSX*/`, `/*COMMSX*/`, `/*SRCX*/` and `/*IDMOVE*/`. A build that prints
  `audit: no step`, `audit: no file` or `raft factions: no file` has a broken op: fix it before going on.
- **Pushing main** (only with the owner's explicit go-ahead, every time):
  1. `git worktree add --detach <dir> origin/main`.
  2. Copy `out/main.html` over its `index.html`, commit and `git push origin HEAD:main`. Remove the worktree.
  3. Back on the working branch, run `git merge -s ours origin/main` and push the branch (and its mirror).
  4. Check: `cmp <(git show origin/main:index.html) mockup-data/out/main.html` prints nothing.
  4b. **The launch page is split** (owner, 5 November 2026, question 61: "Slim it"): after the Network step below, run
     `python3 mainsplit.py out/main.html out/mainroot`. It moves the files' data (`COLLX`, `THREATS`, `ALLIES`, `IDMOVE`, the `EPS` line,
     and since 27 December 2026 `DOSSIERS`, `AT_CASE`, `EMBLEMS`, `EPTAGS`, `FILEX`, `STEP_AUDIT`: 2.6 MB; add another big one-line table to its `MOVE` if the page outgrows 3.6 MB again) into `data.<hash>.js`, loaded by a plain `<script src>` just before the app's script, so the app runs as before. The
     launch page went from 4.34 MB to 2.97 MB. Main gets `out/mainroot/index.html` and its `data.<hash>.js` (`git rm` the old
     `data.*.js`), then the `cmp` check is against `out/mainroot/index.html`. The hash is the data's own: a code-only push keeps the same
     file, so the phone keeps its saved copy. `sw.js` serves it from the saved copy first, takes it from the internet only whole, and
     clears out old ones; the page retries once if it can't load it. Tests: the full suite runs on the split build (`ROOT` =
     `out/mainroot` with network.html and the icons); the ct tests' routes serve the data file next to the page they're given.
     Checked 5 November 2026: full suite 37 of 37 on the split build (ct46 and ct47 needed the same route change). On main since `3cd6996`.
  5. **The Network on main:** after devbuild, replace `/*EARTHS*/{}` the way build_tb.py does and `/*NETWORK*/null` with
     `"url:network.html"`, and copy `network/network-hub.html` to the worktree as `network.html`. `sw.js` saves it for offline (CORE).
     Never put the Network back inline on main: the launch page must stay near its old size (about 3.6 MB).
- **The mockup switch:** `const MOCK = true;` near the top of the script, with `body.mock` for CSS. `mainprep.py` flips it to false for
  main and asserts that it's there. Mockups go between `/* MOCKUP BEGIN ... */` and `/* MOCKUP END */` lines (CSS and script), which
  `mainprep.py` cuts, or behind `MOCK ?` / `MOCK &&` guards. Pending: the Time Machine (`timemachine`) and landscape.
- **Promoting a mockup to main:** don't just delete its markers. A mockup block often overrides main code at load (reassigns a
  function, deletes entries). Fold it into the code it overrides, delete what it replaced, sweep the CSS and comments it leaves behind,
  rewrite its comments as main's, and update or replace the tests for what it removed.
- **The published test build** is an artifact at https://claude.ai/artifact/LJbjs1D5nCM5BCKhqKdv4s (the old one, FpzxqjpMT8r7jSvb69mNKu,
  is retired). It's at v149 (5 November 2026: the Time Machine and Six Degrees drafts) and otherwise matches main (b5e096e, pushed 5 November 2026: mutual connections; before it 6f22626, the sliding How they're connected card, and 835b077, pushed 5 November 2026: Dottie's episodes, Team Thor on Earth-16828, S.H.I.E.L.D.'s time travel on Earth-19859) except for the landscape mockup, which only it carries. Republish it whenever a mockup changes: copy `out/datapad-test.html` to the scratchpad
  and publish to that URL.

- **The Endgame "On your left" egg plays once per datapad by itself; from 28 December 2026 holding the title plays it again** (see the top part). Before that (owner, November 2026: "forget the Endgame thing"): marking Endgame watched
  again, by hand or by holding a list to mark it all, doesn't replay it. Don't reopen.

- **A file's connections are a small web** (on main since 1 November 2026, replacing the three-row list) (owner, November 2026: "I like a preview of the web from network ... the
  list isn't super great looking"): `npWeb` in the app draws the person in the middle and up to a dozen connections round them (`pick12`
  in the Network takes them a kind at a time so every kind shows), each line in its kind's colour, rivals and enemies dashed, names
  beneath, a count of each kind under it. The box reads "Connections" (owner: cut "Their"); short names drop titles (Abraham, Chester),
  and the tally says "1 partner", not "1 partners". It's a preview, so it's small (owner: "it's supposed to be a preview, not the whole damn file"); it doesn't drag or zoom (tried,
  then cut: owner, November 2026), and only "Open Network ›" at its bottom right opens the Network ("See all N" is gone).

### Landscape (on main since cba03a9; stage 2 still in progress)

Owner, November 2026: "I want this app to work in landscape mode ... I want to be able to use this app fully in landscape". It's a
part of the app since 13 November 2026 (promoted from the test build; no mockup markers), one media query,
`(orientation: landscape) and (max-height: 540px)` (phones on their side; tablets keep the portrait layout).
- **Stage 1 (done; owner: "atlas and left column buttons look great"):** the dock is a rail down the side (`--dockw`; `--dockh` is 0; **on the right since 13 November 2026**, owner: "I meant right side", with Story's panel alone on the left), every page moves over for it, the ticker runs along
  the bottom of the content; Story's header and its mode buttons stand in a column of their own on the left (`.lcol`, `display:contents` in portrait), pinned and
  scrolling on its own, clear of the ticker (`--tkh`), while the boxes are the page on the right (owner: "left and right column should act
  separately"; the shared sticky column overlapped when scrolled far); the Atlas puts its map left and its list right, and redraws when the phone turns; a page's title
  and its tabs share one row.
- **Stage 2 (under way; owner, 13 November 2026: "lets continue landscape"):** the box panels, the Log, the Network's own header and
  card, the indexes and their files, then dialogs, toasts, eggs and the boot screen. Done (test build v202): **an open box keeps one
  column with a compact head that scrolls away** (the name smaller, the label, quote and count on one line, then the bar), so the screen
  goes to the titles. A two-column box (head on the left, titles scrolling on the right) was tried first and rejected (owner: "Why do I
  need to look at the title on the left hand side? I don't. Think a little bit about actual usability before doing some changes"):
  sideways, height is what's short and the titles are what's used, so give them the room and let the label go.
  **The Network (test build v204; owner: "Network looks bad the top section hides so much"):** one bar: the title, the universes as
  tabs like the Log's (mono capitals, a glowing line under the one you're in) and search as a round button (the first try, pills and a
  search field in one row, "looks cheap"); a person's card is a panel on the right that scrolls as one piece, name and file together,
  only its buttons pinned at the foot (owner: "if the network popup isnt interactive it shouldnt be stagnant and should scroll with
  the rest of the pop up"), the file filled on open (`#cMore`), and
  the camera frames them in the middle of the room left of it (`landCard`: half the panel's width, in place of portrait's lift).
  Built into hub-src behind `html.land`, which only the app's landscape mockup sets (`netLandOn`), so main's network.html carries it
  switched off. **The Sacred Timeline's left column has no backing** (owner: "the orange is split with the blue"): the page's own
  screen shows through it. **One header standard, as upright** (owner, 13 November 2026: "In portrait, all the pages and the headers
  all look the same ... Story is two columns, network has a very obvious straight line border cut through"): Story keeps its two
  columns (made one column for a moment and the owner: "Why did you make story 1 column? It looks worse now"; the note pointed out a
  difference, it didn't ask for a change), its title now 28px like every page's; its column is now a side panel (owner: it "doesn't
  look designed with intent just 2 columns split down the middle", and on the phone, about 832x384 sideways, it scrolled): a faint
  surface with a hairline edge, the title, progress and status stacked, the three views as a list down it with the one you're in lit,
  fitting 384px (352 with the ticker) without scrolling; every page's title at the top of its row (`.dockpg .maptop > h2{ align-self:flex-start }`); the Network's title
  28px and its bar's backing fading out over the room (no edge). Checked upright and sideways: the Log, the Atlas and the Network
  keep their headers pinned and Comms and the Agent File scroll theirs away, in both orientations (the owner asked; answered).
  Next: the indexes (the Compound, the Raft, the Collection) and their files, then the Log's Paths.

- **A box's head** (owner, November 2026): no Back row; **Close** (a thin pill, no focus ring round it) stands at the title's right,
  and the chapter label (CH. 1, EXTRAS) sits under the title, before the quote; a character's **Profile** takes that line, in the label's
  look ("PROFILE ›"; owner: "character boxes should match"), never stacked under Close. **Chapter boxes have no Log button** any more ("remove the log button from each chapter"), so the
  per-chapter log pages aren't reached from the box; the Log page's Chapters tab is unchanged.
  **A profile's head matches** (owner: the Back row was "too close to the titles and isn't cohesive"): its title with **Back** at
  its right in the same thin pill (Back, as it returns to the box), "CHARACTER PROFILE" under the title in the label's look, its title
  level with the box's (`pinTop(el)` measures the profile too).
- **A box's top row sits 6px down, beside the camera (1 January 2027; before that, under the status bar)** (owner, November 2026: "all the contents and headers are so low"): `pinTop()`
  measures each box as it opens and sets `--pinT`, since some wear a band across their top (Chapter 1's stars). Chapter 7's branching
  timeline band leaves the top of its open box (its row is level with every other box; owner: "the point is to have chapter 7 up
  like the rest") and sits between the progress bar and the titles, full width (`chBranch`). Its open box wears its own banner in the background (`CH7_BG`, on main since 1 November 2026; the band under the progress bar it replaced is gone): every strand leaves the one junction and
  finishes level like the original, four each side of the red, compact (300px tall) and faint, mid-box (owner: "splitting all from one
  point with 3 or 4 branches on either side all parallel like the original design but in the background ... not so wide apart". Not a
  tree that splits and splits again: that was a misreading). Four a side (owner's choice). Background
  versions of the band were tried and rejected ("very terrible, messy"): a straight copy of the TVA's monitor, unconnected extra lines,
  even strands, the banner stretched over the box, the banner split and split again.

### Testing checklist (everything on main, end of 1 November 2026)

Close the app fully (swipe it from recent apps) and reopen it online first.

- **Boxes:** the title with Close beside it (thin pill); CH. 1 / EXTRAS under a chapter's title, PROFILE › under a character's; no Log
  button on chapters; the title just under the status bar; Chapter 7's faint banner behind its box. Opening a box never moves the page.
- **Profiles:** Back beside the title, CHARACTER PROFILE under it; Path › on the story line; an On file list of its people's found files;
  reopened, it starts at its top.
- **Links:** a file's record line has Profile › and Path › (each profile's own main characters only; Riri is the Champions'; FoX-Men has
  the films' X-Men and Brotherhood); a Network card has Profile › and Path › beside Open file. Each opens on top and back returns where
  you were; Open Network on a file over a profile, with the Network under it, goes back down to the Network on that person.
- **Files:** one layout; no Transferred status; first and last seen as small lines in the name box; the Raft's name box plain; transfers
  name the Raft only once found; index colours; the connections web (still) with Open Network › at its corner.
- **Network:** Earths as named bubbles, The Void a group; Search the Network; titles by season, counted from the first episode with them;
  no one in 0 titles; resets when left; back lights the right dock button. **Connections change:** Wanda and Bruce enemies after Age of
  Ultron, allies from Infinity War; Darcy enemy to WandaVision episode 7, ally from 9; Coulson and Victoria Hand allies at Agents of
  S.H.I.E.L.D. S1 episode 17.
- **Pills:** swipe away even as the small icon; the page beside a pill can be tapped.
- **Everywhere:** Earth-199999; covers read Unlock / [ Classified ]; no tap text; the ticker plays over Comms.
- **Earlier on main:** the handover (Wanda, Bucky, Loki, Yelena, Vision); WandaVision's episode reveals (4, 5, 7 to 8); the corrected texts
  (Yondu, Frank, Agatha, Crank, "Cherry"); the Log's Chapters and Paths tabs; level page titles; full screen and backup; the
  Watcher's blink; Reset datapad; the sling ring only in the Atlas; Damage Control numbers and A to Z; the Collection holders.
- **Test build only:** landscape, stage 1 (the dock as a left rail; Story's left column scrolling on its own beside the boxes; the Atlas
  map beside its list). Atlas and the left column approved; stage 2 next.

### Owner's answers, 4 November 2026 (evening)
- Network ties kept although the two never really meet: Saunders and Fisk, Mace and Ward (the Framework), Hernandez and Rawlins,
  Valentina and Ross, J.A.R.V.I.S. and Edwin Jarvis, Lorelei and Thor, Gilgamesh and Laufey, Wenwu and Killian, Zola and Maria Stark
  (huge consequences: HYDRA's crash). Removed: John Walker and Steve, Wanda and the London Master.
- Gesture puns in hints stay ("Swipe your clearance.", "Hold on to the team's name"): wordplay, not instructions.
- Insignia: a single-title unlock is fine when that title is the team's only version (Red Star, the Fantastic Four, the Defenders in
  The Defenders, the Thunderbolts*). The Champions also unlock after The Marvels.
- The What If...? S3 Ultron entry stays on Ultron's world (a variant, but moving it would only make things messier).
- Atlas: Ancient Greece's pin on Crete; the First Class CIA scene on its own Langley pin; Wakanda's pin at Lake Turkana as on Civil
  War's map; the HYDRA Academy flashback labelled 1990 ("28 years ago" from 2018). Saint Mabyn's and Project Pegasus stay as they are.
- The Incredible Hulk (1977) keeps the two pilot movies in season 1 (12 episodes), as TVmaze and the DVD sets list it.
- Damage Control's Horde report (2396) stays on the Sacred Timeline: the last Black Panther's own future.
- The error bar (owner, 4 November 2026): the 1 to 1.5% bar counts wrong statements only (a wrong fact, episode, kind or tie). A missing
  stage, where the tie and its text are right but the story skips a turn or starts a title late, is completeness, fixed when found
  but not counted. The Network's seventh 600 is 1.5% on that count (9 wrong, plus 7 missing stages), so the Network is done.
- Network group names (owner, 4 November 2026, on Okoye and Ayo after Black Panther): any group of two or more is named on the floor
  once you're zoomed in, in the smaller lettering; only three or more fold into a bubble zoomed out (hub-src, the floor labels).
  A new group's name fades in once its people have landed (owner: "they should pop in or fade in after"), never on an empty floor.
- Extended cuts count (owner, 4 November 2026: "Both count"): an official extended or alternate cut (X-Men: Days of Future Past's Rogue Cut,
  No Way Home's More Fun Stuff Version) is part of its film; its scenes give stages under the film's own title. Disc-menu deleted scenes don't count.
- Hill stays in Far From Home (owner, 4 November 2026: "Keep it on Hill"): the film stays in Maria Hill's appearances though the Hill on screen is
  Soren. What "Hill" does there belongs to Soren's ties, so Hill gets no new stages in it.
- Reused footage is not an appearance (owner, 4 November 2026: "No, leave it out"): Logan gets no Deadpool 2 entry for the 1979 scene
  (X-Men Origins footage), so the checked Wade and Logan stage stays out.
- Jimmy Weeks has a Raft file (owner, 4 November 2026: "New Raft file"): pr-jimmy-weeks, Frank's FBI partner who sells him out in
  The Punisher (2004) extended cut. In answers_fix.json (q "jimmy-weeks"), at_case.json, earths.json (Earth-58732), and his Network
  ties with Frank and Howard Saint in rel/uni/cuts/out.json.
- The Widows are a group (owner, 4 November 2026: "Yes, from Black Widow on"): Yelena and the Widows file stand together as The Widows
  from the end of Black Widow until its post-credits scene, where Valentina recruits her (O.X.E. Group). Yelena's in TEAM_AUDIT2
  (index.html, A: and T:, the last word on her teams); the Widows file's in raft_teams.json.
- A collective file names everyone it stands for (owner, 4 November 2026, on Sonya and Ana in Hawkeye: fine "if the file is explicit with the
  names and beats of every featured widow ... if not then they need their own files" and the collective becomes a group, not a file).
- The Widows bubble stays a bubble (owner, 4 November 2026: "We don't name groups that are only one ... as it is now, I guess it's fine"):
  no name for a one-member group, collective or not. The owner would rather have the Widows named one by one inside a group; the
  file naming each featured Widow is the agreed alternative.
- No stage that reads before the two meet (owner, 4 November 2026: "Leave it out"): Bruce and Natasha get no Captain Marvel stage for the
  credits-scene pager, since the app orders Captain Marvel at 1995 and it would become their first stage, set after the Snap.
- Ask every open question before any test run, in one batch (owner, 4 November 2026: three full-suite runs in a row because questions
  came up after each one, "a waste of time ... a waste of credits"). Check the parked lists (scratchpad owner_*/held_* files, side
  findings from checkers) before running anything long.
- The full suite (about 15 minutes) runs once, right before a main push. A data-only change gets the quick checks: tests/content.js,
  tests/check.js and the tests that touch what changed (files: ct36, ct49; the Network: ct64, ct65), a couple of minutes.
- Team Thor is Earth-16828 on the Atlas too (owner, 5 November 2026: "Own Earth-16828 map"): the Marvel Database puts the three shorts
  there (a branch after Age of Ultron), as the Network already did. `ATLAS_UNI.teamthor` (Australia, Los Angeles), Multiverse pin `u-16828`.
- Agents of S.H.I.E.L.D.'s 1931 to 1983 episodes are Earth-19859 on the Atlas (owner, 5 November 2026: "Earth-19859 map"): the Marvel
  Database keeps seasons 6 and 7's present day on the main Earth (the team returns in the finale) and puts the time-travel stretch in
  the Chronicoms' branch, where the Network already has Sibyl and the Malicks. `ATLAS_UNI.chronicoms`, pin `u-19859`; file tags for
  those years point there. Area 51 and Malick's estate left the main map (their only entries were from those years).
- What If...? is in Beyond, each world its own (checked 5 November 2026; a "39 entries on the main map" count was a miscount).
- **Next major update ideas, all cut since (Six Degrees and the Time Machine parked; the rest cut 13 November 2026)** (owner, 5 November 2026: wants a new kind of experience that is NOT content heavy, no research, writing
  or audits; no pick yet, "[No preference]"). All four run only on data the app already has:
  1. Six Degrees (recommended): a daily puzzle connecting two people through the Network in the fewest steps, each step showing
     the real stage; scored against the computed shortest path; only watched titles, so spoiler-safe.
  2. Wrapped: a swipeable year-in-review from watch history (titles, busiest month, most-seen person, Earths and places lit,
     ties unlocked, streak), ending in one shareable card.
  3. Time Machine: a slider through story order; the Atlas lights, Network groups form and break, statuses change, up to what
     has been watched.
  4. Compare with a friend: progress as a code or QR; shows what both have seen and what to watch to catch up; no server.
- Families stand together (owner, 4 November 2026: "Why is Laura Barton not part of the Barton family?"): a family circle (rel/out1.json)
  holds every member, parents and siblings included, not only those with no group record; a member stands in it whenever they're in
  no other group (Clint with the Avengers in Endgame, with his family in Hawkeye). And a family or partner tie needs a stage in every
  title where the two deal with each other, so watching any one of them shows it (the Bartons had none in Hawkeye).

### Tests

The tests are in `mockup-data/tests/`. They use the Playwright in `/opt/node22/lib/node_modules/playwright` and Chromium at
`/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`; adjust those paths if the environment differs.

```sh
rm -rf out/root && mkdir -p out/root && cp out/main.html out/root/index.html && cp ../*.png ../manifest.webmanifest ../sw.js out/root/
export ROOT=$PWD/out/root                                                            # feat.js fails without it
for s in check smoke feat; do node tests/$s.js; done                                 # the app at $ROOT
for s in ct32 ct36 ct37b $(seq -f 'ct%g' 38 65); do echo "== $s"; node tests/$s.js $ROOT/index.html; done
node tests/ct35.js                                                                   # test build only (out/datapad-test.html)
```

| Test | Covers |
|---|---|
| ct32 | The Collection |
| ct35 | Specimens and Comms messages (test build) |
| ct36 | Organizations and group files |
| ct37b | Chapter names revealed by watching |
| ct38 | The chapter fold and its save migration |
| ct39 | Level milestones |
| ct40 | No level-up pill and no XP line |
| ct41 | Ids moved from Beyond to MCU |
| ct42 | Chapters 3 to 6 reorganized, and "Completed" once ever, with an old save |
| ct43 | X-Men '97 and I Am Groot seasons in release order only |
| ct44 | The episodes link follows its checkmark |
| ct45 | A chapter's Period from what you've watched; read marks kept |
| ct46 | Nick Fury and S.H.I.E.L.D. as two boxes, from a full old save |
| ct47 | Seasons shown with the title, never in the sentence |
| ct48 | Agents of S.H.I.E.L.D. S6 and S7 as two titles, from an old save |
| ct49 | Factions: staging, roster and group file, grouping, current and Former, the link back |
| ct50 | Opening an index starts at the top; backing out of a file keeps the list's place |
| ct51 | The Sort switch: First seen or A to Z, one setting for the three indexes |
| ct52 | Universe tabs named by the Sacred Timeline's rule; holding the Incursions line marks them all; the Doom egg stays on Doomsday's title |
| ct53 | First seen and Last seen by release order, season by season; the Void's Juggernaut merged into the Last Stand's file |
| ct54 | Search within the tab you're on; the Defenders in two Parts; pills take taps only while open; the Atlas reaches the pole |
| ct55 | Overlays pin the page behind them and give it back; every index file names its universe |
| ct56 | The S.H.I.E.L.D. keycard: in from Level 7, turned away below it, the doors open on the mission and shut again |
| ct57 | Back returns to the file you came from, across indexes |
| ct58 | Damage Control's incidents in the field reports: each on one report, search, case numbers, links and replay file buttons only into found indexes |
| ct59 | The Collection opens with its Atlas place (the Collector with Knowhere) |
| ct60 | The Space Stone in the Tesseract's case |
| ct61 | The Darkhold and the Accords held on their titles; only the Tesseract live in the Collection; the sling ring lands only in the Atlas (every realm and submap, never the Incursions); the Watcher's other realities, in his box and in Beyond the MCU |
| ct62 | A holder's name in the Collection: the list of what they held, their own Compound or Raft file only once found, the right person among a tab's many of a name, back to the list; holders go by their files' names; no Benny or AIDA left |
| ct63 | The Held line: the Collection objects a person holds under a title's last entry, gated by the Collection, linked both ways |
| ct64 | A person shows the group they're in during a title you've watched (Peter at Midtown with only Homecoming), files and Network alike |
| ct65 | A file opened from the Network: its group opens the Compound filtered by that group, and back returns to the Network |
| ct66 | No one's last group comes from a scene set in the past inside a later title (Endgame's 2012 visit): Sitwell, Pierce and Rollins end in HYDRA, Rumlow Independent |

**Fixed (November 2026):** six tests had been failing since before the 176c87b main push, five because the app had moved on and one
over a real bug. ct54 (a pill from earlier was still up; now it waits), ct61 (the Character log button left the rings; now the eye's
middle counts too, and the app takes a double-tap there), ct51 (the sort is `state.ixSort`; and its test server answered network.html
with the app, a second copy that saved over the first: tests must serve only the page itself), ct53 and ct55 (first and last seen and
the universe moved onto the ID card) and ct43 (steps carry episodes now). The real bug: a step tagged to an episode of a show split
into seasons ranked after everything, so it read as last seen (Sitwell "Agents of S.H.I.E.L.D. S1 · Episode 16" instead of Endgame,
Coulson S6 instead of S7). `seenRk` now ranks it with its season.
A failing test must stop a push. Don't pipe test output through `tail`, which hides the exit code. Test pages are served as
`text/html; charset=utf-8`, or the text comes out garbled. Screenshots after marking many titles watched: wait about 9 seconds, or the
insignia celebration covers the page.

## Data (mockup-data/)

- **`handover.json`** (November 2026): one person, one history between the Compound and the Raft. `{ allyId: { threat, ho, rewrite,
  drop, add } }`. `ho`: the stretches in order, `[side "C"|"R", title it starts in, 1 when that title is told in both, each its half]`;
  the Sacred Timeline orders by story (`atlOrd`), other universes by release (`REL_IX`, `hoOrd`). `rewrite`/`drop`/`add` per side:
  a step by title and `i` (its index among that file's steps for the title). The app applies it at load (`HANDOVER`); `hoKeep` hides
  the other side's steps, `hoChain` adds "File transferred / opened / reopened" lines (links once the twin is found), a closed file's
  status is Transferred. A one-stretch `ho`, or a Raft file shared by several people, is skipped.

- **Format briefs.** Read the brief before editing its files.
  - `ALLIES_FORMAT.md`: the Compound (heroes).
  - `COLL_FORMAT.md`: Collection objects.
  - `SPEC_FORMAT.md`: specimens.
  - `CUSTODY_FORMAT.md`: chain-of-custody rules.
  - `AUDIT_FORMAT.md`: the status audit.
  - `opp/OPP_FORMAT.md`: who opposed each villain.
  - `opp/ORG_FORMAT.md`: organizations.
- **The Raft (villains):** the `fc_*_out2.json` files, then `cameo_*`, `stages_*` and the opp files.
- **The Compound (heroes):** the `allies_*.json` files. The `allies_zz_*` files are patches applied in order: patch, patch2, patch3,
  patch4, zaudit, zzfix.
- **The Collection:** the `coll_*.json` files. `coll_spec_*` are the specimens. `coll_existing.json` is the old list, kept for reference
  only.
- **`audit_fix.json`: every later change to a Raft, Compound or Collection file.** Lists `T` (Raft), `A` (Compound), `C` (Collection) and
  `idmove`. `devbuild.py` applies them in order, just before the ABC move, so each op is keyed to the data as the ops before it leave it.
  - An op names its source in `f`. `id` is a file id, or a list (the MCU file first, then the show's file that merges into it).
  - `old` is a run of steps that must match exactly and `new` replaces it (an empty `new` deletes). `set` replaces fields (null removes
    one). `add` is a new file. `drop: true` removes a file. `idmove` sends a dropped file's saved marks to another id.
  - To change a file, append an op at the end of its list rather than editing the source files under it.
  - It holds, in order: the lore audit, the owner's decisions on the medium findings, the second sweep, the team-file removals, Area 55,
    and every hero file's teams from the faction work (completeness sweep, re-check, hand fixes) and the Raft group-file flags.
- **`raft_teams.json`: every villain's factions**, id to staged `tm`, read by `devbuild.py` after the ABC move (final ids). Group files
  carry their own name. To change a villain's factions, edit its entry: stages in story order, each keyed to the title that shows it,
  the last one where they stand at the end of the file.
- **`appear_fix.json`: the appearance sweep's changes** (October 2026), keyed to the final ids and applied after the ABC move, before
  `raft_teams.json`. Per file under `T`, `A` or `C`:
  - `ins`: `[anchor, [steps]]` puts steps right after an anchor step (`[sentence, title]`; null puts them first).
  - `fix`: `[old, [new steps]]` swaps one step for others.
  - `move`: `[step, before]` puts a step right before another.
  - `post`: `{old, new}`, `{old, before}` or `{after, new}`, matched against the file as the sweep leaves it.
  - `set`: replaces fields.
  - The top-level `merge` list turns one person's two files into one: the other file's steps join in the given story order, its
    opposers and links follow, and its id goes to `IDMOVE`.
  - To change a file again, add to its entry here (or to `audit_fix.json`), never to the source files under it. The scripts that wrote
    it lived in the session's scratchpad and are gone; `appear_sweep.json` holds what they produced.
- **The audit records:**
  - `audit_findings.json`: the lore audit, F001 to F705, each with its fix, source and status, all settled. `recheck` and `verify` hold
    the two later passes, `lead` the reviewer leads (R1 to R5, decided), `extra` D1 and D2. The 8 entries in `aside` are VisionQuest's.
    Report page: https://claude.ai/artifact/3bB2MxjEMd9mwbv64yWHt4.
  - `audit_sweep.json`: the second sweep and the team-file review with the owner's decision on each (`owner`).
  - `raft_teams_src.json`: the first faction sweep (the Raft's 54 group files), one entry per membership with its source; dropped
    ones are marked with why.
  - `factions_sweep.json`: the completeness sweep (every organization anyone served, with sources), the name map, the hand fixes,
    and `recheck`: the independent pass over all 1,042 claims, with every flag and what changed.
  - `appear_sweep.json`: the appearance sweep.
    - `sweep`: each of the 32 chunks' finds (adds, season fixes, stages, flags, unsure, complete).
    - `recheck`: the independent verdicts on every claim.
    - `flags`: the verdicts on the flagged steps and leftover gaps.
    - `overrides`, `flags_override` and `manual`: my rulings and hand fixes.
    - `owner_calls`: the owner's decisions and the open questions.
  - Log and timeline fixes went straight into `index.html` (DATA, DOSSIERS, SAGA).
- **Names:** `names_common.json` (id to the name the story mostly calls them, with the real name kept for its own row) and
  `names_fix.json` (every other name said on screen, staged; `hold` renames Collection holders to match). The sweep and its re-check are
  in `names_sweep.json`.
  - A Collection holder goes by the name on the person's file ("Ronan" became Ronan the Accuser). Add to `names_fix.json` `hold`, per
    object.
  - A variant in another universe goes by the main universe's file name, unless the sweep set its name on purpose or the screen names it
    differently (Kid Loki, King Thor). Rename a file with `set` in `appear_fix.json`, unless `names_fix.json` already sets its name.
  - Before renaming, check `names_sweep.json`: a name it set on purpose (Wenwu, from the script; Nova Prime Irani Rael, the owner's rank
    rule) is a decision, not a mistake.
- **Writing pass:** `prose_coll.json`, `prose_raft.json` and `prose_cp.json` (file id to `[old text, new text]`, matched on the text as
  built; the build reports any line that no longer matches).
- **In index.html itself:** Damage Control's reports (`DC`, 238 of them, kept in the order they happened, universe by universe), the tactical replays (`TR`, seven battles), the Level 7 files,
  the Watcher's other realities (`ALT_BOXES`) and the easter eggs (`EGGS`, `ROW_EGGS`, `BOX_ROW_EGGS`).
- **Organizations:** `opp/org_*.json`. Villainous groups go to the Raft, heroic ones to the Compound. Group files carry `grp:1`.
- **Ids:** a prefix says the universe tab: none for MCU, `st-` for street-level (also on the MCU tab), `by-` Beyond, `sv-` Spider-Verse,
  `fox-` FoX-Men, `pr-` Pruned.
- **Steps:** `[sentence, exact title, status(, holder or home)]`, in in-universe order.
  - One step per title, unless the status or the fourth field changes inside it.
  - Multi-season shows get one step per season, starting "In season N," in the data. The app hides that phrase and shows the season
    with the title. A scene from the past reads "In season 2, in 1945, ..." and sorts by its year.
  - Titles must match `alltitles.json` exactly.
- **Staged fields:** `n`, `k`, `tm` (and a villain's `cl`) are a string or a list of `[value, title]`; the app shows the last stage whose
  title is watched. Key a stage to a season's own title ("Agents of S.H.I.E.L.D. S3"), never the whole show. Each value must stay true
  until the next stage takes over, and the last one to the end of the file.
- **Statuses:**
  - Raft: Active, In custody, Captive, At large, Missing, Allied, Deceased.
  - Compound: Active, Off-world, Retired, Fugitive, Imprisoned, Missing, Deceased.
  - Collection: In use, Secured, Lost, Destroyed.
  - Specimens: Thriving, Endangered, Extinct.
- **Order of the build's merge stages:** cameo patches, stages, allies_zz patches, st- remap, organizations, the Collection, the
  one-step-per-title merge, opposers, name normalization, `audit_fix.json`. Then the last stage moves the ABC shows' files from `by-` to
  the MCU tab and merges HYDRA, S.H.I.E.L.D., the SSR, the Darkhold and the Kree into one file each, applies `appear_fix.json`, then
  reads `raft_teams.json`.
  `IDMOVE` carries saved "seen" marks to the new ids.
- **`answers_fix.json`: the owner's answers (November 2026), the last word on the files.** Applied by `devbuild.py` after everything
  else (after the writing pass), keyed to the final ids. Under `T` or `A`, ops naming their question in `q`: `add` a new file, `drop`
  (with `into`: the id that inherits its saved marks), `set` fields (null removes one), `steps`: `[[old step, [new steps]], ...]` (the
  old step matched on its text and title; an empty list deletes it). Splits, merges and moved steps are done here; `at_case.json`
  keys and `STEP_AUDIT2`/`TEAM_AUDIT2` entries follow the new ids and step positions.
- **Staged names show by watch progress everywhere** (owner, November 2026, question 51: a cover name until the reveal). The files'
  own staged `n` (`[[name, title or "Title#episode"], ...]`) drives the Files and the Network card alike: the Network takes the
  first name until a later stage's title or episode is watched (hub2 passes the stages as the node's 14th field, hub-src `nameNow`).
  A cover name ("The Green Goblin" until The Spectacular Spider-Man #26) is just a first stage.
- **The Network follows split and merged files** (`network/rel/retarget.json`, read by relbake): each rule moves a connection of a
  file that's gone, or of the steps that moved to another file, to the new file(s): `from` (a Sacred Timeline name, or an id in the
  other universes), `to` (a list; a split gives each their own copy), `titles` (only stages in those titles; none, all).

## How the app works (key ideas in index.html)

- **Three paths over one set of checks (since 29 December 2026; each had its own checklist before):** Chapters, the Sacred Timeline (story order or release order) and Characters. A checkmark
  key is `ck(box, title)`; the timeline uses `tl::title`, release order `tr::title`. `setAll(title, on)` writes them all together, `epPut` the episodes. A chapter still locked stays locked (`shutBox`).
- **`atlSeenT(t)`:** a title counts as watched if it's checked in any list. A season title also counts when its whole show is checked
  on a timeline.
  - `ATL_SEAS` maps a whole show to its seasons. `ATL_ORDER` is story order: the Chapters' titles in order, then the character boxes'.
  - `atlSeenStep` opens a file step written "In season N," when that season is watched.
  - `stageAt` picks a staged name or description by what you've watched.
  - The first Pick-your-path pop-up (`orderPick`) shows on a new agent's first boot.
- **Seasons on screen:** `stepTxt` drops "In season N," from the sentence, and `stepTtl` adds the season to the title, on the steps and
  on the First seen and Last seen cards (`seenTtl`).
- **The Chapters:** 11 numbered chapters (The Avengers Initiative, A Space Odyssey, Secret Empire, Avengers Disassembled, The Defenders,
  Infinity War, Fallout, Hall of the Gods, Generations, Dark Reign, Secret Wars), then Beyond the MCU, The Spider-Verse, The FoX-Men,
  Pruned Timelines and Incursions. The Chapters page has three missions, one per act.
- **A chapter's Period** (`perNow`) is built from the titles you've watched, in any order, as one range. A read Period stays read when it
  grows (`perInit`, `state.perV2`).
- **Character boxes:** 33, each with its own design (`h2`, `style`, `decor`, `tileDecor` for the tile only). Nick Fury and S.H.I.E.L.D.
  are two boxes (`FURY_BOX`, `SHIELD_BOX`): S.H.I.E.L.D. keeps the facility's hazard stripes; Fury's is black leather with a steel band
  cut by the three claw marks of his insignia (the long marks run down the tile only; the open page keeps just the cuts). Captain
  America's box doesn't include Agent Carter S1 and S2. Item notes show in every box.
- **Insignia:** `EMBLEMS`, `EMBLEM_NAMES`, `EMB_UNLOCK` (the character's main appearances, several per insignia), `EMB_HINT`, `MET_BY`
  and `NAMED_BY`. A file wears one through `em`.
- **Paths: Agents of S.H.I.E.L.D. season by season (owner, October 2026):** one stop per season (S1 to S7 and Slingshot), each placed by
  its premiere among the other stops; S1 is where Fury's and S.H.I.E.L.D.'s lines meet, the rest are on S.H.I.E.L.D.'s line. On main
  (`1b65cfc`). The owner wants Paths changes like this on main right away: the Network may not work out, and Paths may simply stay.
- **Paths:** `mapData` builds the layout at runtime from `DATA.map.rows` (one per character box, in `DATA.chars` order) and `cols` (one per
  title, with the rows standing at it, `o` the row that owns it). Changing who is at a title means changing `rows` and `cols` only.
- **Save migrations, all run at load:** `renameChecks` (`RENAMED`, `SPLIT`, `MOVED`, `FOLDED`), `chReorg`,
  `furySplit`, `logSplit` (`LOGSPLIT`), `perInit`, `relSplit`, `epSplit`, `epFold`, `newsKeysV2`, and the `IDMOVE` remap. There is no save code any more (owner, October 2026: progress lives in the
  Android app); the Agent File ends with Reset datapad.
- **Clearance levels:** counted from XP (`XP_AT`), shown on the Agent ID. The owner removed the XP bar, the "to next level" line and the
  Clearance raised pill.
- **Holds:** holding a chapter or character box, or a timeline's key, marks it all watched. Holding the Incursions line under Avengers:
  Doomsday (shown once Doomsday is checked) marks every Incursion watched; the Doom egg (holding Doomsday's row) skips that line.
- **Pills:** a chapter or character box says Completed once ever (`state.boxDone`). The Sacred Timeline and Multiverse pills fire only
  from the timeline page.
- **The three indexes:** the Raft (villains), the Avengers Compound (heroes) and the Collection (objects and specimens), found through
  discovery eggs in the Atlas. They share one scrolling panel (`collPanel`): opening one starts at the top; backing out of a file returns
  to the list's place (`collY`).
  - **Universe tabs:** Sacred Timeline, Beyond, Spider-Verse, FoX-Men, Pruned (`RF_UNI`, shared by all three). An Extra's tab reads
    "[ Classified ]" until its chapter box is opened, its Extras character box is opened (`MV_CHAPTER`, `state.charOpen`: the Watcher
    opens Beyond, the Sony Spider-Men Spider-Verse, and so on), or every title in it is watched (`slNamed`, the Sacred Timeline page's
    own rule). The same rule names the Network's universe tabs (`rfUniName`). Owner, 6 November 2026: finished the Watcher's box on the
    Characters path and the Network showed only the Sacred Timeline.
  - **First seen and Last seen** go by release order, season by season (`seenRk`: the season's title in `DATA.timelineRelease`, else the
    title, else the Chapters path after the rest). Owner's call, October 2026: the Chapters path ignored seasons and crossovers.
  - **Sort switch** under Group by: First seen (the same release-order rank of the first title, ties A to Z, grouped) or A to Z (the whole tab
    in one list, no groups), ignoring a leading "The"
    (`ixCmp`, `state.ixAZ`, one setting for all three). Groups by Status, Class or Type follow a fixed list; groups by
    Faction, Team, Holder or Opposed by are A to Z. Search results are A to Z.
  - **Factions and teams:** a villain's Factions row (`rfTeams`, `tmChips`) and a hero's Teams row list every group served so far, the
    current one lit (`tmNow`) and the rest marked Former; Independent shows only when it's where they stand now. A villain's header names
    the current faction, a hero's the current team. A tag opens that group's roster, with a Group file button when the group has its own
    file (`rfGroupFile`, `cpGroupFile`). Group by Faction (Raft) or Team (Compound).
  - **Names on files:** a file goes by the name the story mostly calls them (Red Skull, Captain Carter); where that's an alias, the real
  name gets its own Real name row, staged to the title that first says it, and searchable (`rnNow`, `alNow`). Aliases have their own row.
- **Damage Control** (in Midtown on the Atlas, hi-vis green): incident reports in every universe, under the Raft's tabs, with search,
  grouping (year, title, involved, team) and links into the indexes you've found. Seven battle reports carry a tactical replay
  (`trHTML`, `trDraw`): everyone on the field moving beat by beat, armies as swarms, the beat in words underneath.
- **Back always returns to where you were**, across indexes (`collJump`, `collRestore`). Every overlay pins the page behind it.
- **Links between indexes:** every link from one index into another goes through `ixFile`, which opens only an index you've found and only
  a file with a title you've watched (report names, replays' Open file, the Collection's holders, Also on file).
- **Holders in the Collection:** tapping a name lists everything they held. That list carries their own Compound or Raft file
  (`cxHoldFiles`): the file in the object's universe with that name that shares the most titles with the holder's steps. A tie links
  nothing. `CX_HOLD_AKA` covers Steven Grant, Marc's alter, and `CX_HOLD_PICK` the ties settled by hand (the young and the old Charles both
  on Cerebro, each labelled by where you first saw them). Back from the file returns to the holder's list.
- **S.H.I.E.L.D. Level 7:** a sideways swipe on the S.H.I.E.L.D. box's stripes brings up a reader with your own Agent ID; swipe it
  through for the Level 7 files, each tied to one title.
- **The Atlas** has sector codes when zoomed right in (A1 to J24 on the Earth), on every map but the Incursions wall.
- **Held objects:** holding Doctor Strange in the Multiverse of Madness in any list casts the Darkhold (`cxDark` with a scope); holding
  Captain America: Civil War brings up the Sokovia Accords to sign or refuse (`cxAccords`). Each is its own Classified file. In the
  Collection only the Tesseract answers to a touch (`CX_LIVE`): carry its mark off for the Space Stone.
- **The sling ring** (`slingDest`, `slingLand`, `slingPortal`): after Doctor Strange, three circles in one stroke anywhere open a portal
  onto a place in the Atlas you've charted, and land you there (owner, October 2026: Atlas only again). Earth with its cities' spots, the
  Cosmos, Beyond and the multiverse with the places inside its universes, never the Incursions. The realm first, then the place, so
  Earth's hundred places don't drown out Beyond's few; never the place you're looking at. The page is held still once the stroke is a
  circle, and a mouse stroke doesn't click or select what it's drawn over. (How it looks was redone on 25 December 2026, see "Three more" near the top.)
- **The Watcher's other realities** (`shatter`, `ALT_BOXES`, `altBox`): holding in the Watcher's box or Beyond the MCU cracks the box
  away onto one of twenty-four other realities' boxes: nine painted ones (`REALMS`, see "The final egg review" near the top) taking turns with fifteen (Captain Carter, Strange Supreme, Star-Lord T'Challa, Killmonger, the Hydra Stomper,
  Infinity Ultron, the Queen of the Dead, Zombie Captain America, Spider-Man, Survivor, Party Thor, Nebula of the Nova Corps, Hela of the
  Ten Rings, Kahhori, Storm, Blade Knight), in turn, each a twist on its hero's box with made-up titles (their own and other heroes'
  they turn up in, the same name in every box that shares it), nothing to tick. A few seconds later it shatters back. Its pieces are cut
  while it shows (once the first break's pieces are gone), stacked over it, so the break never blinks. Every piece has `will-change:
  transform` so its contents fall with it on phones. An invisible `.fx-lock` takes taps and scrolls for the whole egg. The Watcher is
  named (Extras cover and tile) with his insignia, after What If...? or Loki S1, the same moment the multiverse opens.
- **The Nick Fury box:** two fingers down throw Coulson's cards (blood on them after The Avengers); two fingers up (or dragging his name
  up with a mouse) play his last page: the pager flicked up, the box turned to dust, her star on the screen, the box gathered back.
- **The Snap** (all six stones, tap the colored line): half the character boxes crumble with Fury's dust (`snapBox`, a filter of its
  own per run), one after another, then they're gone from the Characters page and the list closes up (`gridFlip`); undoing it opens
  their places and they gather back. A heading with nobody left under it is hidden.
- **Hero and villain files of the same person link both ways** ("Also on file": `rf` on the hero file), each shown only once that
    index is discovered and its file has a watched title.

## Standing rules from the owner

- **Added 28 November 2026: no text is selectable anywhere in the app** (owner: "I dont think text should he selectable anywhere in the app
  point blank period. It interferes too often with egg activation"; a long press on Howard's connections selected text and cancelled
  the Expo model). One rule at the top of the CSS: everything `user-select:none` and `-webkit-touch-callout:none`; inputs, text areas,
  selects and contenteditable stay editable. ct75 checks Story and a file have nothing selectable.
- **Added 28 November 2026: the Mandarin sits on his throne in I'm the Mandarin** (owner, with a video of the earlier version: "The Killian egg
  thats in main is missing this figure on the chair. Add it and push"). `mandarin()` draws the robe with its gold trim, the hands at his sides,
  the face, the topknot and the long beard again, on the broadcast and after the clapperboard, sized and placed as in the owner's
  video (measured from it: his head among the sign's lowest rings, the topknot over the swords' hilts; the shoulders sloping from a narrow
  neck to full width by mid-chest; the throne solid dark wood with a thin lit top edge, no gold outline or armrests). Two redraws were
  rejected: too big and boxy on main's gold throne, then broad square shoulders and a see-through throne (owner: "why would you make the
  chair see through? Did I ask?"). Measure a reference by pixel, don't eyeball it. This overrides the earlier note to
  leave the MCU Mandarin undrawn.
- **Added 28 November 2026: an egg a hold starts plays through.** Letting go must not stop or reverse it (owner, on the Expo model
  folding away on release: "why does it stop when i let go? Thatd a stupid decision"). The Expo model now builds, records the egg, turns
  a few seconds and folds back on its own; letting go before the hold fires still does nothing. ct75.

- **Added 13 November 2026: what you only read scrolls; what you use stays** (owner: "if the network popup isnt interactive it
  shouldnt be stagnant and should scroll with the rest of the pop up"; then "Yes do portrait too"). The Network's card at full height
  is one scroll, upright and sideways: name, summary and file move together; only the grip (top) and the buttons (foot) stay; pulled
  down from its very top it slides back down (touch handlers on the card, not the file). Built 13 November 2026, waiting on "push".

- **Added 13 November 2026: never describe a design in text. Build it and show it** (owner: "How many times do i have to say I dint
  care about design breakdown by text. Either mp4 or mock it up my god"). Any look or animation goes to the owner as a mockup in the
  test build with an MP4, never as a written plan, an audit line or a report page. Text is for decisions about where things go.

- **Added 11 November 2026: when the owner asks what you think, say what you think.** Asked where VisionQuest belongs, a chat put the
  owner's own question back as options; owner: "I asked what you think and what you did was just ask me the question I had." Give a
  clear opinion with the reasons; options are for decisions that are the owner's to make, after you've said your pick.
- **The owner's chapter rules (11 to 12 November 2026):** a chapter needs a theme, a story with a beginning, middle and end, and a
  reason for being; not too long or too short; each title leads into the next within it, and each chapter into the next. A small
  credit scene isn't split into its own entry ("It's not a big enough end credit to be split").

- **Added 12 November 2026: a scene set in the past inside a later title doesn't move anyone** (owner, on Jasper Sitwell ending in
  S.H.I.E.L.D.: "fix it that way"). Endgame's trip to 2012 meets Sitwell, Pierce, Rollins and Rumlow inside S.H.I.E.L.D.; their files
  listed that stage first (as their earliest), but group stages sort by their title's place in the timeline, so it came out last.
  `PAST_VISIT` in index.html (after `TURN_KEEP`) drops those stages; they end in HYDRA (Rumlow Independent). ct66 checks it.
  The same check over every file (the app's files take the last group in the order written; the Network re-sorts by title order) found
  more, fixed in the Network by `split.json` "past" ("file id|title" -> the title it happens before; hub2.js `soP`): Yondu (the
  Holiday Special's memory of him as a Ravager; he ends with the Guardians), Foggy (Born Again S2's look back; he ends in Nelson,
  Murdock & Page), Janet (Quantumania's thirty years with the rebels; she ends Independent), the cartoon En Sabah Nur (X-Men '97 S2's
  ancient Egypt; he ends with his Horsemen), the 1967, Unlimited and Spectacular Peter Parkers (their own shows before Across the
  Spider-Verse, where they join the Spider-Society). Roxy Glass's Deke Squad stage was keyed to all of S7 instead of her episode, 133.
  ct66 checks all twelve in the Network. What's left differing between file and Network is by rule: Independent only counting at a
  real departure, and the zombie world.

- **VisionQuest aired in full (owner, 11 November 2026: "Indexes, files, networks, logs, paths, all need to be updated for the
  entire show").** It stays Chapter 9's last title (Generations: fathers and sons; it closes Billy looking for Tommy). Its finale's
  post-credits scene (Doctor Doom) is not split into its own entry (owner: "It's not a big enough end credit to be split"). Work in
  the scratchpad `vq/` (sources, briefs VQ_FILES.md, VQ_LOGS.md, VQ_PLACES.md). The episode names 5 to 8 are in `episodes_a.json`.
  Done (all fact-checked by a second pass; copies in `mockup-data/unfiled/visionquest/`): the files through episode 8 (answers_fix q
  "vq", each file's steps before VisionQuest kept, then its checked VisionQuest steps; ep_tags), Ultron's VisionQuest steps, Billy, Raza
  and both Wanda files' steps, new Simon Moorhouse, Victoria Horton and The NEST; the three logs' entries and rows; the Atlas; the
  Network (rel/stage_fix_zzzzzzzzzzzzzzzzz_visionquest.json for existing connections, rel/uni/newfiles/extra_visionquest.json for new
  ones): 51 connections with VisionQuest stages. Episode 8 had no transcript: its claims rest on Wikipedia and at least one of three
  recaps (single-recap details were cut). Left out by the rules: Clancy (one episode, named only in subtitle labels), Violette Horton
  (subtitle label only), the earlier Paladins, the bots, Doctor Doom (the hooded figure is never named).
  Owner, 11 November 2026: "Keep Logan, push when ready" (Earth-17315 Logan keeps his Deadpool & Wolverine step, so he stays in the
  Sacred Timeline room with no connections there; the VisionQuest update goes to main once files, ties, rebuild and suite are done).

- **Added 11 November 2026 (owner, on Darren Cross not showing in Kang's Empire): dying at the turn keeps the group.** Someone who
  turns on their group and dies in the same scene stays in the group they served (Darren in Kang's Empire for Quantumania). People
  who leave a group and live on stay Independent (or in their next group) as before. Done: of 122 people who join and leave a
  group within one title, the 42 whose step there ends Deceased were checked (scratchpad `turn/`); 12 turn and die in the same
  scene and now end in the group they served (`TURN_KEEP` in index.html, after `TEAM_AUDIT2`, drops their closing Independent:
  Darren Cross, Ivan Vanko, Maya Hansen, Jackson Brice, Leland Owlsley, N'Jobu, Daniel Blake, Kayla Silverfox, Caliban, Jack Murdock
  (2003), Dora Skirth, Aaron Davis with his Prowler file); 21 leave and live on (unchanged); 9 are the zombie world, which keeps its
  own rule (killed or destroyed, they leave their group).

- **Added 7 November 2026:** don't change how something works unless asked (Thanos was kept out of the Snap unasked: "Did I ask? No");
  no instruction words anywhere, "scroll" included; a count is fine, "out of X" and totals are not (the files aren't the population);
  check every animation frame by frame (and with the pop detector) before saying it's done; a long check is the owner's time too, so
  time it and say so.

### The owner's answers to the 43 morning-report questions (4 November 2026, submitted on the report page)
Numbers are the report's (`mockup-data/audit2/owner_answers`). Where the owner wrote "make a call", the call made is marked (call).
- 1 A: every named employer counts, even small or brief jobs. 15 A: unnamed workplaces under a plain description ("Anne's law
  firm"). 41 A: the further roles listed (the Lion's kingdom, Longshot at Mojo's network, Nightcrawler's monastery, Moira's Muir
  Island center, Jeri at Rand, Sheikh Abdullah's mosque, Amy's crew, Pilgrim's gang, Krista's hospital, Andre's ring, Raava as
  Rhodes, Dimitri with "Fury", the Fox jobs, Dirk Leyden, Anne and Dan) each count as a group.
- 2: the Watcher joins the Guardians of the Multiverse, then goes back to watching (Independent); Kahhori, Byrdie and Storm stay.
- 3 B: Hive's followers get their own plain-label group (not HYDRA). 4 B: Mace ends on the Framework's Resistance.
- 5 A: Wakanda = Wakandan or living there; Nakia stays. 6 A: students count (school from their first title; expelled or dropping
  out is a departure).
- 7 (call): a support group counts for whoever runs it (Curtis, Malcolm), not for those who only attend.
- 8 C: Havok (Apocalypse) and Victor Timely are members; the others are allies. 9 A: Kraglin a Guardian from Vol. 2.
- 10 (call): Wade ends with no group; his friends are not an organization. 11 B: the hired pair are crew members.
- 12 C: Nomak and Knull count as leading their groups; Dormammu and Arishem don't. 13 A: a familiar is in the house it serves.
- 14 (call, "better safe than sorry"): unnamed crews that stand across a story get a plain label; one-episode crews don't.
- 16 B: a short alliance inside one title is being an ally. 17 B: the Spider-Verse team under a plain label.
- 18 (call) A: Tuklo keeps her Choctaw Nation group only. 19 B: "Cassandra Nova's forces". 20 (call): "Bloodstone's hunters".
- 21 A: a plain label for Kraven's father's operation. 22 A: no Spider-Catchers group. 23 A: "Domingo's crew". 24 A: keep "The Omegas".
- 25 B: split combined files, except 42: Dum-E and U, and the Toro brothers, stay combined; Gao's champions split, made a group.
- 26 B: Venom (Sony) is the symbiote alone, a separate file from Eddie. 27 B: one Victor Creed file. 43 B: Colossus stays two files.
- 28 B: Marvel's "B" Earth numbers everywhere they exist. 29 B: Earth-6799 for the 1967 cartoon. 30 B: Earth-17315 for Logan's
  people, Wolverine's Logan and Deadpool & Wolverine entries in a file of their own. 31 B: the Eminence has no Earth number.
- 32 C: a broken-up group ends case by case ("At large" for the Brotherhood, "Allied" for Horsemen who switch sides, Genosha as is).
- 33 B: Robin Hinton stays active; the 2091 death is told in the text. 34 (call) C: drop the 1994 Electro and Fury connection.
- 35 A: changed-timeline steps go to the changed-timeline files. 36 A: Pietro's WandaVision step moves to a new Ralph file (noted).
- 37 B: keep the current names, even ones the screen never speaks (Graviton, Scarlet Scarab, Final Horsemen, Luphomoid, Wild
  Sentinel, Ryhno's Gang; taken to cover credits names like Crossbones too). A name that gives away a later reveal still goes.
- 38 A: extended and IMAX scenes count. 39 A: add the missing places. 40 B: Peggy keeps the Arctic.
- 44 to 47, 49, 50: "make a call based on what's true in the show" (Black Tom and Banshee, Mike and Raina, Fury and Gonzales,
  Dottie and Krzeminski, Cottonmouth and Diamondback; Marci and Foggy: "if they are said to be together off screen then they're
  together"). 48 A: Scott and Ross's deal stage moves to Infinity War.
- 51 A: a Network card shows the cover name ("Green Goblin") until the episode that reveals who it is, for every such person.

- **No "Layer 1/2/3", plain step-by-step plans** (owner, November 2026: "stop calling it Layer one ... it sounds outdated. Just give me
  step by step"). Call things what they do: the tests (do the features work), the content check (is anything shown too early, does
  anything contradict itself; a fast version before every push, a full one that ticks every title one at a time), the audit (is the
  content true). Lay a plan out as numbered steps.
- **Review passes end** (owner, November 2026: "every time I run a check, something always pops up ... will this nonsense ever be
  done"): a review acts only on factual errors with evidence. Rewordings and "either works" calls are dropped, never reported as fixes.
  A pass that finds only those closes the material; no more passes on it unless new content is added. Tell the owner plainly what a
  pass did and didn't cover.
- **Main only after the owner has checked the test build** (October 2026: "I thought this was ready to launch but this was pushed to
  main still with issues"). "Push when ready" means: fixes go to the test build first, the owner looks, then main on their word.
- **One title height on every page** ("No standard. I've said time and time again at consistency"): every page's title is 28px Anton
  at the status bar plus 6px, 20px in (raised from 26px in two steps, owner, November 2026: "my phone can accommodate them being higher"). Count the status bar once (`env(safe-area-inset-top)`); the Network, in its frame, can't see
  it, so the app passes it in (`netSat()` to `netSeen`, the `--sat` variable). Check with a status bar emulated
  (`Emulation.setSafeAreaInsetsOverride`, top 36): every title's top is 42.
- **The Log keeps its name; its tabs are Chapters and Paths** (owner, November 2026: "Characters" read like the character logs, renamed back) (owner, November 2026: "Story" clashed with the Story page; then
  "Rename paths to characters in the log tab", then back to Paths once character logs took the name). In the code the tab is `paths` (`data-logt`, `mapPanel`).
- **No tap flash anywhere**, inside frames too (`-webkit-tap-highlight-color:transparent` on `*`).
- **The ticker plays on over Comms** (owner, November 2026): opening Comms no longer stops it; each story joins the list as it
  finishes (`newsMark` keeps the open list up to date).
- **Nothing sits under the news ticker**: a card at the bottom of a page rises over it while it runs.
- **The main MCU world is Earth-199999** (owner, November 2026: "The main mcu earth is earth 199999"), the Marvel Database's number:
  every label, district and line of story text uses it (`earthOfFile`, `earthOf`, `HOME`, `earths.json`). The films call it Earth-616;
  Peter B. Parker's Earth-616B in the Spider-Verse is a different world and keeps its name.
- **No "tap / hold / swipe to..." text anywhere** (owner, November 2026: "cut the stupid tap to whatever text everywhere, it's
  immersion breaking"): text names what's there, never how to use it. Box covers read Unlock (can be opened; owner: "Change [ Locked ] to just Unlock") or [ Classified ] (not yet), the same on Chapters and Characters; a locked box
  tapped again counts down "Override: N to go"; the boot screen says AWAITING AUTHORIZATION. Only the eggs' own how-tos, revealed on
  purpose in the Agent File, explain a gesture.
- **Pop-ups have no Back button**: back, or a tap off it, closes it. **The phone's back closes the top thing only**: an open card in the
  Network has its own step back (`netcard`), so back closes the card and leaves the Network open.
- **A pop-up slides open the way it slides closed**, and only slides up for more when there is more to show.
- **A file opens only once it's found**: Open file in the Network shows only when `ixFile` finds them (the Compound or Raft found, and
  them in it).
- **The Network colours people by their group**, not hero or villain ("reductionist"): in the room each crew has its own colour (no
  two neighbours alike), in a web each group is what they are to them.
- **The Network reveals what's new like every page** (owner, November 2026: "there needs to be a reveal animation on network for new
  bubbles like how every other page reveals new additions"): someone you haven't seen there lights its dock button (`netFresh`, counted
  by the frame as you watch, via `newDots`); opening it pops them in, nearest first, with a gold ring (`reveal`, `p.popAt`), and they're
  remembered (`state.netKnown`, `netKnow`). Holding the dock button marks everyone as seen (`netKnowAll`).
  **Every universe counts** (owner, 4 November 2026, option A: a whole Spider-Verse watched lit no dot, since only the room on screen
  was counted): the dock dot counts newcomers in every universe whose tab you've opened up (`fresh`); opening the Network pops in the
  ones in the room it opens on (`freshHere`), a universe tab that still has newcomers wears the app's new dot (as Story's mode buttons
  do), and opening that tab pops them in. The dock dot goes out once every such tab has been opened (`freshTell`).
- **Each Earth is a district of the Network's room** (owner, November 2026: "I thought we separated them by Earths ... having
  Wolverine next to Logan"; then, against Earth tabs: "they could just be a bigger bubble and then within that Earth bubble are the group
  bubbles"): one room per universe, each Earth's crews packed together inside a big labelled bubble (`DIST`), districts placed as
  non-overlapping circles, the biggest in the middle. No Earth tabs, no All universes tab. A person stands where their story lives
  (`HOME` in hub-src): Sylvie, He Who Remains, Kang and America Chavez in Earth-199999; the Void's people (the Lokis, Cassandra Nova, the
  Deadpool & Wolverine variants and that film's Logan) in **The Void**, which is their group; Defender Strange in Earth-617 (the
  director's number, used by the MCU Wiki); Sinister Strange (Earth-TRN954) and The Marvels' Binary and Beast (Earth-TRN1225) by the
  Marvel Database's temporary numbers, which it marks unofficial. Their files keep the Earth they come from. The room opens zoomed out on
  its centre. Every person in every tab now has an Earth or The Void (November 2026 pass, `network/rel/uni/earth/earths.json`, each
  with its source): What If...?'s unnumbered worlds by the Marvel Database's temporary numbers (Earth-TRN908, TRN1089 to TRN1093,
  TRN1491 to TRN1495, TRN1502, TRN1503, TRN1516 for the Eminence, where Captain Carter traps him); the Pruned tab's Runaways, Inhumans and
  Cloak & Dagger in Earth-199999 (the Marvel Database files them all there); Agents of S.H.I.E.L.D.
  season 6's Benson, Keller, Sarge and Izel in Earth-199999, Sibyl in Earth-19859 with Malick; Across the Spider-Verse's Vulture in Earth-65
  and Prowler in Earth-928, where their stories happen; Deadpool & Wolverine's Gambit and Blob in The Void; Uatu in **The Fifth
  Dimension** (the MCU Wiki's home for him: he watches from outside every Earth).
- **Compound and Raft files share one layout** (owner, November 2026: "the same info ... designed the same way but stylistically
  different"): a name box (the Compound's with its round badge; the Raft's plain, no badge and no bars: owner, "cut the insignia thing and the prison bars"), the ID line, the name, who they are, the
  universe on its own line (`uniLine`, no Universe tile), and the status in the corner; then First seen and Last seen, as far from the
  name box as from each other. The Raft's Threat class tile and status banner are gone (its class is on the ID line). A transfer is a
  line of the record like the rest, its title small under it (`hoMark`), and names the other place only once you've found it ("File
  transferred out of the Compound" until then).
- **Network, Paths, the indexes and profiles link both ways** (owner, November 2026: "network, paths, indexes, profiles should all be
  connected to and from each other", the indexes only once found). Each profile links only its own main characters, the people
  its Subjects name, set by hand in `PROFILE_PEOPLE` (owner: "only Wanda and Vision go to that profile ... side characters don't go to a
  profile"): Captain America is Steve; Falcon & Winter Soldier is Sam and Bucky; S.H.I.E.L.D. is Peggy, Howard and the agents (Coulson,
  Daisy, May, Fitz, Simmons, Mack, Elena); someone named in two goes to their own (Bucky to Falcon & Winter Soldier, Kate to Hawkeye; Riri to the Champions, owner's call);
  FoX-Men has the 2000s films' team and Brotherhood leads, the prequels' Charles, Erik, Raven and young team, Deadpool, Laura and D&W's Logan;
  a Raft file goes where its Compound file goes. Other-world versions (Earth-838's Strange, Wanda, Reed) link to none. A new profile, or
  a new main character, needs adding there. Links, each only once the box is
  known (`boxShown`, `boxPath`): a Compound or Raft file's record line carries **Profile ›** and **Path ›** (`xLinks`); a profile's
  story line carries **Path ›**, and its foot an **On file** list of its people's found files (`boxFiles`; "See their path" is gone); a
  Network card carries **Profile** and **Path** beside Open file (`netLinks`, `netProf`, `netPath`); Paths' bar opens the character log (as a link on top, so its Path › comes back down to Paths). Every
  link opens its page **on top** of where you are (`jumpUp`, z-index 81 and up, over a profile's 80; `body.jumped` lifts the dock and the
  Log header) and back takes just that page away (`JUMPS`, `jumpBack` in `onNavBack`), leaving what was under it as it was. A link to a page that's already open underneath (Open Network on a file over a profile, when the Network is under them) goes back
  down to it instead of opening it again hidden (owner's recording, November 2026): each jump marks the history step it opened from
  (`jstamp`, `jt`), and `unwind` / `downTo` close the pages above and step history back to exactly there (`unwindTok` in `onNavBack`).
- **A page held still never jumps** (owner's recording, November 2026): `bodyLock` keeps the status bar's room (`netSat()`), so opening a
  box no longer drops the page behind it 36px. A profile measured while scrolled no longer pads its top (`pinTop` counts `scrollTop`).
- **Pills** (owner: "no longer swipeable away when they're in their icon form"; "touch what's underneath when the pill isn't explicitly
  covering it"): a pill takes touches only where it's drawn, and a swipe moves it with `translate`, so it works mid-animation. Redone 28 December 2026: the
  pill's box takes no touches itself; its child `.hit` does, with the same animation as the two corners (the closed frame plus 8px of room, up to the open
  panel). There's no `clip-path` any more: it ran on its own easing and got far ahead of the corners. A touch that began on the page stays the page's (`.under`,
  put on by `swipeAway` until the click has come), and the tap right after a swipe counts. `pass` is only for a pill that's already on its way out.
- **No "Transferred" status** in either index: a file the other index took over keeps its last status. **First and last seen** are two
  small lines in the name box (`seenLine`; "Seen in" when they're one title), not two tiles ("a space suck").
- **Each index wears its own colour** (owner, November 2026: "the Raft red, Damage Control green, but not neon or slime green"):
  `--ix` / `--ixt` on `.collpanel` (Compound blue #5E9BEF, Raft red #D45A4F, Damage Control green #5FAF7E, Collection gold #D9AE52)
  tint the title's glow, the section heads, the tiles, the name box, the search box and the connections box. Damage Control's old neon
  #7FD95A is now #6DBB8A everywhere, its replays included.
- **A file's connections open the Network over the page the file came from** (`netGoTo`, body class `netup`: the Network's panel sits
  under the Agent File and the Atlas otherwise, so it opened out of sight), and back returns to the file (`netFrom`), then to that page.
- **"Profile" is now "Character log"** everywhere it shows (owner, November 2026): the box's line under its name ("CHARACTER LOG ›"), the
  page's own heading, a file's link, the Network card's button, Paths' "Open character log", and the eggs' hints that name it.
- **The Network card** (owner, November 2026): pulled all the way down it slides away and closes; the grip slides it up from where it
  stands, as it slides down; every card's list starts at its top. Double tap on the open floor zooms in there, like the Atlas. New people
  pulse blue (the app's new-dot colour) and every one pops in on its own, within two seconds (it used to stop after 50 and show the rest
  at once). An Earth's bubble is drawn round its people as they stand, so it moves with them. Touching the Network counts as activity, so
  the Watcher's eyes don't open on someone using it (`netWake`).
- **Every page wears the same screen**: the Log's header and the Network (its room is drawn over the texture, its header fades it) use
  the pads' texture (`--padimg`), not flat dark. The dock is solid, so Story never shows through it.
- **Comms**: the filter row sits on the page (no band behind it), its picked chip light like every tab. What the ticker plays shows in the
  open list at once and the ticker runs on (opened from the dock).
- **The Log**: holding it marks both tabs read (Paths included); its entries carry no "Recorded" tag.
- **The Agent File's four indexes** (29 December 2026; the owner: "Field report and agent file has a blue dot, like something is new, but when I click it to see what that new thing, there is no blue dot in the index", then "if I hold down the file button on the dock, it says nothing new in agent file ... I should also be able to hold down the indexes on agent file to mark them all as read. Or whatever the rule is"). One rule now for Field Reports, the Compound, the Raft and the Collection (`IXS`, `ixNew`, `ixRead`, `ixLook`): the dot leads from the dock's File to the index to the tab (it opens on a tab with something new) to a **New** section at the top of its list. Leave a tab you've looked at and everything in it is read, opened or not; tabs you haven't opened keep their dots. A hold on an index, or on File in the dock, reads it all after a yes. A list passed over on the way to one file (under 0.4 s) hasn't been looked at. What was on file before this version counts as read (`state.ixDots`), and so does an index's first visit. The old NEW tag on a folded section is gone.
- **Every field report has an emblem** (same day: "Field report ms marvel, Ironheart etc get the Champions emblem / Agatha all Along get the WandaVision emblem / Any missing ones?"): 26 filled in `MS_EM`; everything in Pruned Timelines wears the TVA's, whoever it's about ("Everything in pruned timeline should get the Pruned or tva one"), and everything in the Spider-Verse the spider. Each still waits until its emblem is unlocked.
- **Zoomed out, a group shows its newcomers** (owner: the Network opens on the group bubbles, so the pop-ins couldn't be seen): a group
  that gains people swells a little and wears the same blue ring. The card's three buttons each stay on one line.
- **Tapping the ticker** opens Comms and the ticker goes: everything it still had waiting counts as delivered (it's in the lists), so it
  doesn't start up again. Opening Comms from the dock lets it run on.
- **A file's Character log › and Path ›** stand at the right of its record line as outlined pills in the index's colour.
- **Connections grow and change** (owner, November 2026: "I thought relationships grow and change"): a connection is stages in story
  order, each with its own kind, so Wanda and Bruce are enemies after Age of Ultron and allies from Infinity War, and Darcy is swept into
  the Hex (WandaVision episode 7) before standing up for Wanda's family (episode 9). Corrections and added stages live in
  `network/rel/stage_fix.json` (`edit` a stage by its place, `add` a later one; applied in `prof/relbake.js` after the text fixes).
  **The review pass is done** (owner: "push everything together"): the 374 connections that ended as enemy or rival while their words
  hinted at a turn were each checked against the sources; 23 really turn (or were mislabeled in their own title), the rest are left as
  they are. Their fixes are `network/rel/stage_fix_review_1..4.json` (each pair with its source): stages turned to ally where the two
  sides team up in that very episode (Coulson and Victoria Hand, Coulson and Gonzales, Matt and Vladimir, Silver Surfer and Sue,
  Ghost with Scott and Hope), later ally or family stages added (Adam Warlock and Rocket, Cal and Coulson, Manfredi with Peggy and
  Jarvis, Joy and Ward, Auran and Black Bolt, Mayhem and Dagger), foreshadowing taken out of earlier stages, and a few wrong details
  fixed (Crank killed BB, not Davos; Vladimir never tortures Matt; Sidewinder never ends up on Sam's side). `edit` can also move a
  stage to its `episode`. Closed by the stopping rule: no further passes on this material unless new connections are added.
- **Network titles are broken down by season** (owner, November 2026): a step on a show that runs several seasons counts at its own
  episode ("In episode 44," is `Show#44`; "In season 2," is the last episode of season 2, so no one shows before their season is done;
  `season` in `prof/hub2.js`), and is listed under its season ("What If...? S2", `lab` and `DATA.seas`); a season the app lists as its own
  title keeps it. "In N titles", Other versions, On screen together and Served with all go by season. Story order puts an episode at its
  season's place (`prof/ord.js`). **After hub2.js, always rerun ord.js and mapx.js before bake.js** (they index hub.json's titles).
  **Rebuilding the Network** (4 November 2026; the intermediate files had lived only in an old scratchpad): from `mockup-data/`, with
  the main build served at `ROOT=$PWD/out/root` (see Tests), run in `network/src/prof/`: `node hub2.js`, `node ord.js`, `node mapx.js`,
  `node relbake.js`, `node bake.js`, then copy `network/src/network-hub.html` over `network/network-hub.html`. `src/rel` links to
  `network/rel`; `prof/story.json` (the Sacred Timeline's titles in story order, `DATA.timeline`) and `rel/out1.json` (the crewless
  people's circles, recovered from the built Network) were rebuilt and checked: the whole run reproduces the Network byte for byte.
  A season counts as soon as you've reached an episode they're in (`epSeen`; owner: met in Agent Carter S1's first episode, yet "in
  0 titles"). Leaving the Network sends it back to the start, like every other page (`netHome`): the Sacred Timeline's room, centred and
  zoomed out, no one locked on, the search shut.
  An episode only brings someone in when that season is on their own file, so a tie that just mentions them (Thor in Agents of S.H.I.E.L.D.
  season 1) doesn't. Nobody stands in the room "in 0 titles". Deke Shaw and Flint stand in Earth-199999 (their stories carry on in the
  present); Kasius, Sinara and Grill stay in 2091's Earth-17516.
- **An Earth's name is written round the inside of its bubble's edge** (`arcName`), so it can't land on the Earth next door; every
  district is big enough to hold its name even with one person in it, and where the lens squeezes two bubbles together they give up
  their margins first.
- **One person played young and old is one bubble** (Fox's films: Charles, Scott, Jean, Ororo, Kurt, Hank, Moira, Raven, Erik, Stryker;
  `AGE` in the Network builder, `prof/hub2.js`). Their files stay separate in the app; the Network finds the bubble through `merged`.
- **The Network stands tight**: groups and people close together, no wasted floor ("I've said this like a dozen times").
- **Opening the Network never shows a reshuffle, a flash or a blank page**: it loads ahead, out of sight, a second after launch (while
  the boot screen plays); tapped sooner, its title already stands in place (`.net-ph`) while the rest arrives, and sets out
  the room then; reopening with nothing new watched changes nothing.

- Accuracy and consistency come first. Verify easily checkable facts yourself instead of asking, and follow a fix through to every
  place it applies. Ask, with options and a recommendation, when unsure or when it's the owner's call.
- **Ask before pushing to main**, and before major changes. A stop-hook message or a reminder to push is not a go-ahead for main.
  Everything else (the working branch, its mirror, the session's own branch) is pushed without asking, as soon as it's committed: the
  owner has said so in every chat.
- **Write the owner's rules down the moment they're said.** When the owner states a rule or a preference, or repeats one, add it to this
  file in that same session and push it. Don't wait to be asked or for the end of the chat: rules said only in chat have been lost before,
  and the owner has had to repeat them. Update this file when
  the owner asks, or when the owner leaves it to you.
- No em dashes anywhere. En dashes only inside exact titles ("Runaways S1–S2") and in "A–Z".
- Mockups go in the test build only and need approval before main, unless the owner says push. Show screenshots of any visual change.
- Don't change something that was deliberately set up without flagging it first.
- **Don't fix what isn't broken.** When the owner says they missed something, check it before treating it as a bug, and don't change
  data or behavior to "fix" it (October 2026: Wanda was in Rumlow's web all along; changing the teammate rule over it was wrong).
- **Network hub (mockup, October 2026, not in the app yet):** everyone in one room like the LEGO Star Wars hub, an Apple Watch lens,
  a tight honeycomb where bubbles never touch (the first bubble field was too close, the next rounds too spread out), crews packed close with only a small gap, the big crowds (Independent) a little looser; toward the screen's edges people shrink and draw in, so the edges stay full. Zoomed out, each crew folds into one bubble;
  zooming in opens it into its people, and the same goes for a locked person's web (their people stand in groups by crew). Locked on
  someone, tapping one of their people shows how the two are connected. Prototype: https://claude.ai/artifact/UkdcJ6p7b9aNw2Zm4m6xsH .
  Where it lives in the app is still the owner's call.
  - **Personal ties are the point of the Network (owner, October 2026):** "Family and personal ties aren't in Network? That's the whole
    point of this page." Jennifer Walters must link to Bruce, her cousin. Family, partners, close friends and mentors are links of their
    own (researched with sources, checked before use), alongside served with, fought and the off-screen ties.
  - **Every connection is explicit and has meaning (owner, October 2026):** "Relationship (to include but not limited to family, friends,
    personal ties etc etc) needs to have a pass done on everyone. This is the CRUX of the network page. Each network connection needs to
    be explicit and have meaning." So links come from a researched relationship list (family, partner, friend, mentor, boss, ally, rival,
    enemy), each with a one-sentence meaning, a title and a source. Sharing a crew is not a connection by itself; it only decides where
    people stand in the room. Fights from the Raft files stay (they're explicit, with the title).
  - **Relationships built (October 2026):** a pass on all 686 people from each character's MCU Wiki relationships, every pair then
    rewritten or reviewed against the wiki text: 2,793 connections kept (enemy 1,067, ally 600, friend 358, boss 316, family 237,
    partner 111, mentor 66, rival 60), 746 dropped (same battle or organization only, the Snap only, variants, never meet, unverifiable).
    Each has one kind, a 1 to 3 sentence meaning, the title it's shown in, and a source. Crews are no longer links. 148 crewless people
    stand in a circle (The Lang family, Midtown High, New Asgard...); 27 truly have no one. Deathlok merged into Mike Peterson and Lash
    into Andrew Garner (one person, one bubble). Working files in the session scratchpad: rel/through.json (the last word), prof/relbake.js. The through-line review changed 66 kinds
    (Steve and Sharon ally, May and Coulson friend, Ward and May enemy, Mordo and Strange ally, Aida and Fitz enemy since the romance is
    Framework only).
  - **No paths inside the Network (owner, October 2026):** "See their paths" is gone; the Network is the room, the webs and the
    connections. Paths stays its own page, likely moving into the Log (owner: "I think paths goes into Log, or is there a better place").
  - **Paths in the Log (owner: "yes it should be on log", October 2026), MOCKUP, NOT APPROVED:** in `index.html` on the working branch,
    not on main. The Story Log has a "Story log | Paths" switch (`logSwitch`, `data-logv`); Paths' header has the same switch; Paths
    left the dock (5 sections until the Network takes the slot; its new-lines dot moved to the Log and the switch); while Paths is open
    the dock shows Log. A picked line in Paths shows Open profile / Open box (`#mapAct`); a character profile has "See their path"
    (`data-dpath`). The switches swap in place (`closeDossier(true)` / `closeMap(true)` and `pushNav`), never through history.back.
    Any push to main before the owner approves must leave this out (build main from main's own source, or ask).
    **Log and Paths are one page (owner, October 2026):** the pill switch was rejected ("moves around and isn't fixed", "not two sides
    of the same coin"), and so was a link per chapter ("See this chapter in Paths is very very very stupid"). The owner prefers tabs,
    just not an on/off look: "Paths and logs now feel like the same page that belongs together." Now one fixed header (`#logHead`)
    sits over both: the title Log and underline tabs, Story and Paths, with a glowing bar that slides to the tab you pick. It never
    moves; only the page under it swaps, in the same history slot. The Chapters tab comes back with the same chapter open at the same
    spot (`logSaved`, `openDossier("saga", { open, y })`). Paths' own title and back button are hidden under it.
  - **The Personal log folds into the Log (owner: "I think personal log should be folded into logs too, not as a separate page though
    but as part of the log", October 2026), MOCKUP, NOT APPROVED, same rule as above:** every title in the Story Log carries your stars
    beside Recorded (or "Rate"), which opens the same rate sheet (`slRate`, `.sl-rate`); a chapter's header shows your average; a new
    rating redraws the open Log's chapters in place (`refreshRates`). The Agent File's Personal log section (`rateSec`) is no longer
    rendered; its Rated / Latest rows on the Agent ID stay.
  - **Episode-level reveals, LATER (owner, October 2026):** "Maybe show moments (comms, network, atlas, other related info) could be
    episode dependent but let's do that after this update launches." Not now; after the current update reaches main.
  - **Paths' picked line: only Open profile (owner, October 2026):** "there should only be open profile. I don't want an open box
    button." The bar shows only when the character has a profile.
  - **A character's profile counts a title watched anywhere (owner, October 2026):** they ticked Captain America: The First Avenger in
    Chapter 1, opened Steve's profile from Paths, and his service history still said No record (it only counted ticks inside his own
    box). Now a character profile reveals from any watch (`atlSeenT`), like the Log and Paths; a chapter's own log keeps its rule.
  - **Connectivity between pages (owner's ideas, October 2026, for when the Network goes into the app):** the Network's "Open file"
    opens their Compound or Raft file, and a file gets a way back to the Network; a person with a character box gets a button to open it
    (and the box back to the Network); the same with Paths (their box's line lit in Paths, and back).
  - **Relationships evolve, in stages (owner, October 2026):** "Relationships can evolve so friends can become partners, allies can turn to
    foes etc." Each connection is a list of stages in story order, each with its kind, the title it begins in and its own text about that
    stretch only. The web colours a connection by the latest stage you've seen, and the link card shows only the stages you've reached,
    so a later turn (Bucky as the Winter Soldier) stays hidden until its title is seen.
    Built: all 2,793 connections staged (rel/staged_1..5.json, which relbake.js prefers): 2,420 one stage, 321 two, 46 three, 5 four,
    1 five (Loki and Thor). Shows are keyed to the season a stage begins in, never the whole show. Limit: stages inside one season
    (Ward joins, then betrays, in AoS S1) both show once that season is seen, since the tracker counts seasons, not episodes.
  - **Connections only grow (owner, October 2026):** "Connections and networks are fluid and change over time. As movies are watched and
    relationships change, more are added, but none are ever removed, because even if the relationship dies, it's still a relationship."
    A connection appears once its first stage's title is watched; later stages add on; nothing is removed as you watch more (only
    unticking a title takes back what it revealed). A death or a falling-out is a stage, never a deletion. The card keeps every stage
    reached; the web's colour shows where it stands now. People move between crews over time, and their connections move with them.
  - **A connection needs two people who know each other (owner, October 2026):** "Connections are both people need to know one another.
    If Gilgamesh says Odin taught him a recipe, that is a connection implied by dialogue, but Agent Cleary isn't connected to Mysterio,
    he just has information." Knowing about someone (a case file, a name in the news, a story told about them, a dead man's legend) is
    not a connection. Off-screen ties count only when the dialogue shows the two really know each other.
    Implied ties stay (owner, 4 November 2026): "I hope you're not removing implied connections... A lot of lore is built in through
    implication and easter eggs. If character one has character two in their phone contact, and it's shown even if briefly then the
    implication is that they are connected through one way or the other." Anything shown on screen that implies the two know each
    other counts: a name in someone's phone contacts, classmates or a shared inner circle, a line that shows they've dealt with each
    other. Only knowing ABOUT someone with nothing that implies they know each other (a case file, the news, a legend) stays out, and so
    does a shared battle where they never deal with each other. When unsure, keep the tie and ask.
    Ancestors seen through visions are ties (owner, 4 November 2026, on Echo's ancestors Chafa, Tuklo, Lowak and Chula: "it sounds
    like a connection to me"): the ancestral echo is real power in the show, so a descendant and the ancestors who reach her are
    connected, and so are the ancestors with each other through the echo.
    Exception (owner): "If one person's knowledge or involvement in another one has huge consequences" it is a connection even if they
    never meet: Bruce Banner and Erskine (recreating Erskine's formula made Bruce the Hulk), Valentina and Clint (she sends Yelena after
    him). Cleary and Mysterio stay out: a case file with no consequence.
    The 70 off-screen ties are settled (owner, October 2026: "the keep cut are good to go"): 19 were already connections; of the 51 left,
    28 are kept (the owner's 17 keeps, plus the "know each other" and "big consequences" ones they left as proposed) and written as
    connections (rel/offscreen_out.json); the rest are cut. Decisions are in the review page's store (PhrBXtnSbMhVsb1o4x9T41).
  - **A connection's kind is its main through-line (owner, October 2026):** "Steve and Sharon aren't really partners in that sense. More
    co-workers or allies, that's the main through line of their relationship. Apply that to the entire thing." A kiss, a brief fling,
    a one-time fight or a late twist doesn't set the kind; what they mostly are to each other does, and the text leads with it.
  - **Connection text reads as real prose (owner, October 2026):** coherent, never choppy or crammed; two or three short sentences
    rather than one overloaded one. Rejected: "Rumlow leads the strike team Steve commands, then turns out to be HYDRA and fights him".
    Better: "Rumlow leads the S.H.I.E.L.D. strike team that works under Steve. When S.H.I.E.L.D. falls, he reveals he has been HYDRA
    all along and turns on him."
  - **No one stands alone who belongs somewhere (owner, October 2026):** "Independent is too big": Cassie Lang, Ned Leeds, Jane Foster,
    Tommy Maximoff and the like stand with their circle (a family, a school, a town, a group named on screen), not in Independent.
  - **Search (owner, October 2026):** a Search button finds anyone you've met by name or by another name they go by (aliases and staged
    names from their files: "she hulk" finds Jennifer Walters). A name that's a reveal only matches once you've seen the title that
    reveals it ("The Power Broker" finds Sharon only after The Falcon and the Winter Soldier). Picking someone locks onto them.
  - **Pull-up person card (owner, October 2026), MOCKUP for two people, awaiting a verdict before the rest:** "when I click one I can
    slide their little pop up up and it shows which projects they [were] in, a little sentence about who each of their connections are".
    Swipe the card up (or tap its grip): Also known as, Crews (in order), every title they're in (seen only), and Who's who grouped by
    kind, one short line each, tap for the whole story. Lines are hand-written for Jennifer Walters and Yelena Belova only (`WHO` in
    hub-src.html); everyone else falls back to the first sentence of their latest seen stage. Doing it for everyone means a short "who"
    line per connection per stage, so a later turn doesn't leak early (Yelena's "Alexei still acts like one" shows at Black Widow today).
    Owner liked it ("But I like it"). It slides like the Atlas: follows your finger, stays where you let go, settles full near the top
    and small near where it started; the grip taps all the way either way; pulling the list down from its top drags the card down.
  - **Credits scenes aren't titles (owner, October 2026):** "Black Widow post credit isn't a separate title (it's only used in chapters
    for narrative purposes)." The Network folds "(Post-Credits Scene)" / "(Mid-Credits Scene)" into the film (hub2.js, relbake.js).
  - **Fact fixes from the owner's check (October 2026):** Yelena never fights or meets Bill Metzger (removed from his opponents in
    opp/opp_mcu.json, so his Raft file changes too); she never meets Jean DeWolff (the sauna scene is with Spider-Man; the research
    mixed up Jean DeWolff and Jean Grey; that tie is gone, 2,792 now); Jennifer and Matt are friends with a one-night stand and a brief
    fling, not partners. Check Spider-Man: Brand New Day claims against the film's plot before trusting them.
  - **Network header (owner, October 2026):** "I don't like the 'sacred timeline everyone in one room, hero villains both sides' ... cut
    that, I don't like where the search button is." Subtitle and legend gone; search is a field under the title ("Search everyone
    you've met"); the universes sit under it as tabs like the indexes.
  - **Universes and other versions (owner, October 2026, MOCKUP):** "a built in way to include or toggle between the other universes
    like in the indexes", and how multiverse connections work (Peter and the other two Peters, Wanda and Earth-838, Strange). Tabs:
    Sacred Timeline, Spider-Verse, FoX-Men, Beyond, Pruned, All universes; each is its own room (crews keyed by universe; hub2.js now
    takes every universe, 1,466 people, the Sacred Timeline first). The rule shown: versions who actually meet get a real connection,
    drawn in the web and labelled with where they're from (the No Way Home Peters, hand-written in `XREL` for the mockup); versions who
    never meet aren't drawn (14 identical bubbles looked messy) but are listed under Other versions in the slide-up card, by universe,
    each with its file's description; tapping one takes you to its universe and onto them. Variants are matched by name (597 pairs) plus
    Sinister Strange and Strange Supreme to Stephen Strange. Gaps: no Earth-838 Wanda, Defender Strange or 838 Strange files exist;
    other universes have no relationship pass yet (Raimi Peter shows only fights).
  - **The Network is in the test build (owner, October 2026: "fold network into the test build, so I can see everything working
    together"), MOCKUP:** a Network button in the dock after Atlas (the slot Paths left). Its page (`#netPanel`) runs the built Network
    (mockup-data/network/network-hub.html) in a frame. The test build carries it inline (build_tb.py puts it into `NET_SRC`); main
    loads it as its own file, `network.html` in the repo root (`NET_SRC` is `"url:network.html"`), so it is fetched only when Network is
    opened. Carried inline it made the launch page 5.7 MB, and the Android app then showed its no-network page on every cold start.
    It follows what you've watched title by title (`netSeen` with `atlSeenT`; the Seen up to picker is hidden), and a universe's tab
    shows once the indexes have revealed it. Open file opens their Compound file (hero or both) or Raft file over it; Back returns to
    the Network, then leaves it. The Network's source and build scripts are in mockup-data/network/src (hub-src.html, prof/*.js); the
    staged relationships are in mockup-data/network/rel (staged_1..5.json, STAGE_BRIEF.md).
  - **Universes stay separate (owner, October 2026: "I prefer the different multiverses being separated. I just don't know how that will
    work when connections cross"):** each universe is its own room. A crossing: someone from another universe they actually meet walks
    into the web with a dashed ring and their universe under their name; the link card says how they're connected; Lock onto takes you
    across ("Crossing into the Spider-Verse"), where the one you left shows the same way, labelled Sacred Timeline.
  - **Network hint and empty room (owner, October 2026):** "Don't like the drag to wander thing." The hint line is gone. An empty room
    (nothing watched yet) shows No data with a small icon in the style of Paths' (a dashed, empty bubble with dotted lines reaching for
    it), not a blank screen.
  - **One place to look (owner, October 2026):** "If the network hub is folded into the test build, why are you still updating the
    network hub separately?" Don't publish the standalone Network artifact (UkdcJ6p7b9aNw2Zm4m6xsH) any more; build the Network into
    the test build (build_tb.py) and publish only the test build.
  - **Other universes have no relationship pass yet (October 2026):** only the Sacred Timeline's 2,792 connections have kinds, prose
    and stages. The other 780 people (Spider-Verse 313, FoX-Men 191, Beyond 143, Pruned 133) have only Raft fights (shown as Enemy, no
    text) and crews, plus three hand-written No Way Home crossings. Doing them means the same pass per universe, plus a list of every
    pair of versions who meet on screen.
  - **Compound and Raft files hand over, LATER (owner, October 2026, "something to ponder about later"):** a person has one active
    file at a time. When someone changes sides, the file they leave closes and the story carries on in the other one: Wanda's Raft file
    closes once she's an ally and is transferred to the Compound, and is no longer updated in the Raft "because she is no longer a member
    of the Raft", "so that we don't repeat entries every time". (Today both files can carry the same titles, with "Also on file" linking
    them.) Not started; raise it after the current update.
  - **False fights removed from the villain files (October 2026):** checking every fight with no written connection found 27 that never
    happened (Coulson and Kasius never meet, Ned never meets the Vulture, Gamora isn't in the Karja fight, ...). 17 were explicit
    entries and are gone from opp/opp_mcu.json, opp_st.json and opp_by.json (like Yelena and Metzger before). The other 10 (Agents of
    S.H.I.E.L.D. and Agent Carter villains) come from an old one-line "op" field ("fought S.H.I.E.L.D.") that the app spreads to every
    member of the team: the same "connected to everyone in HYDRA" mistake. They show nowhere new (the Network draws only written,
    checked connections), but the villain files' team-wide "op" should be replaced with real opponent lists one day.
  - **Earth numbers separate the multiverses (owner, October 2026):** "I like using the Earth numbers to separate the multiverses,
    because it's very in theme with this datapad." Incursions and the Atlas already do it. Anywhere the app tells two worlds apart (the
    Network's other versions and crossings, its circles, labels), use the Earth number, not a film title or a year.
    Owner: "The Earth number separations should have also been included in the indexes and their files, right? So that we know that
    Peter Parker is from Earth x y z, the other Peter Parker is from Earth x y z." MOCKUP: a file's Universe tile reads "Spider-Verse ·
    Earth-96283", and Compound and Raft index rows show the Earth under the name for anyone not from Earth-199999 (`EARTHS`, filled only by
    build_tb.py from network/rel/uni/earth/earths.json; main has an empty map, so nothing shows). Numbers are only ones stated on screen
    or Marvel's official designations (as the Atlas's), null otherwise.
  - **Never send the owner's personal details to outside sites (October 2026):** two research scripts written by agents put the owner's
    email in the User-Agent header of their wiki requests (fox/scripts/fetch.py, sv_new/review/fetch.py, scratchpad only; removed). Any
    script that fetches from the web uses a plain project name ("mcu-tracker-research/1.0"), never an email, name or account. Say so in
    every research brief.
  - **Open questions for the owner after the complete test build (October 2026):** (1) what goes to main (Log and Paths as one page,
    ratings in the Log, the Network in the dock, Earth numbers on files) and whether the data fixes go now (Metzger, the 17 false fights,
    Black Tom); (2) Peter B. Parker as Earth-616B (the film shows E-616); (3) the 70 off-screen ties list (artifact TXwTtZGo8K5NkNwXmnnb3B);
    (4) files for people who meet across worlds but have none (Earth-838 Wanda, Billy and Tommy, Mordo, Christine Palmer, the Illuminati,
    Defender Strange; Nicepool, the Deadpool Corps); (5) app data errors found: the Runaways parents' files list only S3, Affleck's
    Daredevil and Thomas Jane's Punisher are listed in Deadpool & Wolverine, the What If Peter "dies in Paris" is disputed, ten villain
    files spread one-line "fought S.H.I.E.L.D." to the whole team; (6) close calls: the Spider Wars living Uncle Ben as family to the
    1994 Peter, Apocalypse and Candra as partner, M'Baku and Killmonger / Ned and the Vulture left out as never meeting.
  - **Owner's answers to the open questions (October 2026):** (1) "When all remaining questions are closed, everything goes to main" (the
    whole update, with the data fixes); (2) Earth-616B for Peter B. Parker: ok; (3) the 70 off-screen ties: "let's take those one at a
    time or let me review them"; (4) people who meet across worlds with no file: "if they deserve a file then yes add them"; (5) fix the
    Runaways parents' titles, the Deadpool & Wolverine listings for the 2003/2004 Daredevil and Punisher, and the team-wide "fought
    S.H.I.E.L.D." villain lines ("fix what needs to be fixed to make it accurate and consistent"); (6) close calls: "fix what needs to
    be fixed".
  - **New files for people who meet across worlds (owner: "if they deserve a file then yes add them", October 2026):** Earth-838 Wanda,
    Billy, Tommy, Christine, Strange, Mordo (Raft) and the five Illuminati; Defender Strange; Nicepool; Ladypool and a Deadpool variants
    group (Raft); and the Runaways parents with no file, Catherine Wilder and Frank Dean (Raft). In allies_crossings.json and
    cameo_zz_crossings.json. Earth-838 is said on screen; Defender Strange's "Earth-617" is only in a commentary, so none is shown. The
    Sacred Timeline Mordo no longer claims a Multiverse of Madness fight (that was Earth-838's Mordo). Data fixes the same day: the Runaways
    parents' S1–S2 records, the zombie-world Peter and Scott with an unknown fate (not dead), Shang-Chi turned and Katy's fate unknown.
  - **ON MAIN (October 2026, commit ace4a4c, owner: "when all remaining questions are closed, everything goes to main"):** the Network in
    the dock, Log and Paths as one page, ratings in the Log, Earth numbers on files, and the data fixes. The main build now also needs the
    Network and Earth map put in: after `mainprep.py` + `devbuild.py out/main.html`, replace `/*EARTHS*/{}` and `/*NETWORK*/null` in
    out/main.html the way build_tb.py does (network/network-hub.html and network/rel/uni/earth/earths.json).
    **Left for the next session (stopped to save the owner's usage):** (1) write the 28 off-screen connections the owner kept
    (rel/OFFSCREEN_BRIEF.md, input offscreen_keep.json; relbake reads offscreen_out.json); (2) check the 100 suspect connections against the
    know-each-other rule (rel/KNOWAUDIT_BRIEF.md, input knowaudit_input.json; relbake applies knowaudit_out.json). Research inputs are in
    the session scratchpad rel/; copy them into mockup-data/network/rel/ first if the session is new (rerun the scripts in network/src/prof).
  - **Owner on process (October 2026):** "Can you just show me before you do all the suites running ... it takes forever." Show
    screenshots of a mockup first; run the full test suite only before pushing to main or when asked.
  - **No idle bob (owner, October 2026):** the bubbles stand still; the LEGO-hub bobbing was removed.
  - **Crews as of what you've seen (owner, October 2026):** the room isn't fixed at where everyone ends up. Each person stands with the
    crew they're in as of what you've seen: their final crew once you've seen them join it, otherwise the latest one seen, otherwise none
    (Tony at Stark Industries until The Avengers). The room re-packs as crews form and change.
  - **Served with means served together (owner, October 2026):** "just because Wanda was in HYDRA does not mean she's connected to
    EVERYONE in HYDRA". A file records each group at the title they join it; a group holds until their next change. Two people served
    with each other only if they were in the same group at the same time, in a title they're both in. (Wanda: 53 down to 16.)
  - **Paths: the old Paths plus anyone's path (October 2026):** cast stacks and per-person line maps were rejected too. The owner's list
    of what Paths was for: every main character's journey; how they weave in and out of each other's stories; how many and which
    characters are in one title; across the entire timeline, extras included; at a glance, in totality; and keeping things classified
    until revealed (the Ten Rings in Iron Man, Vision through J.A.R.V.I.S.). Now "See their paths" opens the old Paths story map, and it
    grows as you watch like Paths did (owner: not "stagnant to where they will all inevitably end up"): only seen titles, lines closing
    up, an open dot where each line goes next, a story nameless until one of its own titles is seen, with any one person's path in
    gold on top, minor characters too: tap a title for its whole cast, tap anyone for their path.
  - **Paths as cast stacks (October 2026, replaced):** 126 Paths-style lines were rejected ("too busy... useless"). Now each of their titles is a
    stack of bubbles (everyone in it), theirs on top in gold, tied people next; a line only joins someone to the next of these titles
    they're in (dashed where they skip titles or fought). Tap a bubble to pick that person out; tap a title for its full list.
  - **Paths show the whole picture, classified (owner, October 2026):** like Paths did, a person's paths show every title and everyone
    they'll ever cross, even before you've seen it, so you see how many lines are coming and where they weave in. Past what you've seen,
    titles read [ Classified ], lines turn grey, and anyone you haven't met (or a tie you haven't seen) is a nameless [ CLASSIFIED ] line.
  - **Off-screen ties count (owner, October 2026):** a connection counts if it's explicitly stated or implied, even if the two are never
    in a title together ("if character A says 'yea B, love that guy' but they're never in the same movie together, that still counts").
    The files don't record these: naming someone by full name in a step turns up only 2 such ties, so they need a researched,
    hand-checked list.
  - **One person, one bubble (owner):** a hero file and a Raft file of the same person under different ids are one person in the Network
    (Bucky / Winter Soldier, Sharon Carter / Power Broker, Bob / Sentry, Mole Man, Silver Surfer). Vision and White Vision, and Maria
    Rambeau and the Marvels' Binary, are different people and stay apart.
  - **Where it stands (owner, October 2026):** the owner rejected a separate path screen, a two-person path and a "story" layout (messy,
    no single vision, lost Paths' big picture). The old Paths map as the widest zoom was rejected too ("so stupid": it has to be built from
    the Network's characters). Being tried now: tap someone, and "See their paths" on their own card (a button, not a zoom; owner: "click a, see paths",
    not a connection's card) turns their web into lines through their titles (the paths have their own pinch zoom; "Their web" goes back), Paths-style (theirs through the middle; a line for EVERYONE in any of their titles, not just their web: owner, "See their paths should have everyone from that project, not just their connections"; the people tied to them sit nearest; lines also meet in titles the person isn't in); tap a
    title for everyone in it, tap a line for how the two connect and lock onto them to redraw. Owner: "I like the click the character
    and see their paths but I also like in paths that I saw every character involved in a particular movie". Tapping someone still shows their web, and a connection shows how the two are linked. The mockup has a "Seen up to" picker
    standing in for watched titles, with new people walking in and new lines drawing in. Not approved yet. Open: J.A.R.V.I.S. and Vision
    as one line (classified until Age of Ultron, or named, or kept apart).
- Don't schedule anything; the owner says when. The VisionQuest audit is dropped: don't bring it up.
- **No fourth-wall words in file text.** Never write "season", "episode", "finale", "credits", "flashback", "the film" or "the show" in a
  sentence; "In season N," stays at the very start in the data only.
- **Factions and teams record everyone who served a group, willingly or not:** brainwashed, forced and undercover service count (the
  Winter Soldier and the Widows in their groups, Simmons inside HYDRA, Natasha as Natalie Rushman); the steps say how. Any organization
  counts: agencies, armies, companies, crews. A captive, a victim, a one-job hire or an ally doesn't count. Gamora and Nebula are in
  "Thanos's forces" while they serve him (owner, 4 November 2026), never the Black Order. A hero file also notes a villain past, even outside its own titles (the older Magneto's
  Brotherhood). A person's hero and villain files list the same groups.
- **A group's name is the one said on screen:** the Queen of the Dead's Army (not "Red Queen"). One exception by the owner (4 November
  2026): Thanos's four are **the Black Order**, the official name; "Children of Thanos" (what Maw calls them) is what they are, not a
  group name, and all six (Gamora and Nebula too) are his children through their kind lines and family ties, while only the four are
  in the Black Order (sources say so: the MCU wiki keeps Gamora and Nebula out). This replaces the earlier "never the Black Order". Comics, marketing and wiki-only names don't count. A clearly shown but unnamed group may get a plain descriptive name
  ("Kid Loki's Crew").
- **Team files:** a team's own file goes when every member's file carries the team's tag and the team file has nothing of its own. This
  removed 36 Compound and 37 Raft team files; 17 Raft team files with steps of their own stay.
- **Insignia reveal:** each unlocks on the character's main appearances, several titles, not a single one.
- **Universes:** the Earth and universe distinction matters. Tab order: Sacred Timeline (the MCU tab, renamed by the owner in all three indexes), Beyond, Spider-Verse, FoX-Men, Pruned. No Incursions in the
  registries. Tag a group only within its own continuity.
- **Agents of S.H.I.E.L.D. and Agent Carter** are the same universe as the films. AoS seasons 1 to 5 and Slingshot are main line; S6 and
  S7 are two titles and stay in Beyond. Agent Carter's story order: S1 (1946), S2 (1947), then the One-Shot as Peggy's ending.
- **Status means real status**, not what the characters believe. A death revealed in a later title goes in that title's step. A villain
  sealed in another realm is In custody.
- **No visions, dreams or illusions as steps.** Real flashbacks are fine.
- **Every file is complete:** every title its subject is on screen in gets a step (one per season of a show that runs several), with no
  cap on how many. The rest of this rule was settled in the appearance sweep, October 2026.
  - **Counts:**
    - a brief cameo when they're clearly identifiable;
    - a cameo tied to the character only outside the screen, by later statements or actors' and writers' posts (owner's call);
    - someone posing as them, a shapeshifter or a Life Model Decoy, with the step saying who, while their own status stays real;
    - a new recording filmed for that title (Howard's reels, Steve's school videos).
  - **Doesn't count:** a mention, a photo or replayed footage from another title. The exception is a mention that changes where they stand
    (a death revealed), and the step says how.
  - **Avengers Endgame: Encore**'s new footage stays out for now (owner's call).
  - **Agents of S.H.I.E.L.D. seasons 6 and 7** go on the Sacred Timeline tab's files whose subject carries on there.
  - **One person filed on two tabs** becomes one file, on the tab of the show where they're a main character. The 1990s Captain America
    and Red Skull are on the Spider-Verse tab with their X-Men cartoon steps.
  - **Deadpool & Wolverine's Void characters** go in the files of the originals they evoke, even with new actors: we only care about
    them because we want to believe they're the originals (owner). Azazel, Toad, Callisto, Lady Deathstrike and the Omegas sit in their
    Fox files; the Void's Juggernaut is merged into the X-Men: The Last Stand file. The Void's Blob keeps its own file (owner's call:
    the Fox films have two Blobs).
  - **A person with a hero and a villain file:** neither file starts earlier than it does now, and each covers every title from its start
    on.
- **Collection chain of custody:** the holder is who has the object at the end of the step. See `CUSTODY_FORMAT.md`.
- Keep real team names, and a place's real name even when the story moves around it (Area 55 in Venom: The Last Dance). Revealed names
  stay revealed. Empty states say "No data." Every TV show gets a season subpage.
- **A file goes by the name the story mostly calls them**, with the real name on its own row (owner, October 2026).
- **Current context matters:** the Infinity Stones are destroyed ("I used the stones to destroy the stones"); the Time Heist's borrowed
  copies stay in their histories but never set where a stone stands now.
- **Animations need life, a reason and the right timing.** A sliding picture with no character is rejected. Re-enact the scene it comes
  from (Fury's last page plays the Infinity War scene), and record it for the owner before asking for approval.
- **Answer with specifics.** "What's on main" wants a list of what, not a count.
- **No unapproved additions, no rehashing.** Build what was asked; offer ideas as ideas.
- **Don't duplicate a feature.** One thing moves you somewhere (the sling ring); the Watcher only shows another reality.
- **Damage Control's case numbers:** one register a tab, each with its own letters (ST, BY, SV, FX, PR), so no case number is ever
  repeated anywhere: Case No. ST-001. Numbered in release order, the order the incidents reached the screen, as First seen goes; not by
  story order, or ST-001 would wait for a recent show (owner, October 2026). A report filed under a whole show goes by its first season;
  within one title, by year. `DC_NO` computes them, so a new report needs no number; First seen lists by case number.
- **Index orders** (owner, November 2026), in all four indexes: First seen, Last seen (latest on file first), Most seen (Damage Control:
  Most people, plus Most losses: the losses each report records as far as you've watched, since the reports give no casualty
  figures), each sorting inside the groups; and A to Z, which is the whole tab in one straight list (October 2026, kept: the owner
  turned down A to Z inside groups). Ties go A to Z. `ixMode()`, saved as `state.ixSort`.
  Grouped by a name (Team, Faction, Opposed by, Held by, Involved), the groups start folded, so the order sorts the groups themselves
  (owner: it looked broken): First seen from the group's own first record, Last seen the most recently active, Most seen the most titles
  (`ixGroups`; Damage Control by case number, report count and losses). The catch-all group stays last.
- **A person stays in a group until the story moves them** (owner, November 2026): they quit, retire, are fired or disavowed, the group
  splits or ends, they turn on it or join another. A title where they act alone is not a move. The checked list of real departures is
  `split.json` "left" (`network/src/prof/split.json`, from `network/rel/departures.json`) and the same list is `TEAM_LEFT` in index.html,
  so a file's Teams and the Network always agree. An unsure case keeps the group. New "Independent" records need a verdict first.
- **No catch-all "Independent" bubble** in the Network (owner, November 2026: "I don't really love the independent group"): someone in no
  group stands on their own.
- **Groups change by what you've watched, not by story position:** a group step counts once its own title is ticked, so a later change
  is never shown early. **But a person shows the group they're in during a title you've watched** (owner, 4 November 2026, option 1:
  with only Homecoming watched, Peter stood alone, his school being recorded at Civil War, and Tony too): the group they belong to at
  the latest title you've seen them in counts even if they joined it in a title you haven't watched; nothing after that title shows.
  The Network and the files' Teams rows follow the same rule, so they agree.
- **The zombie world's groups go episode by episode** (What If...? S1 episode 5, Marvel Zombies): The Survivors while alive; turned, The
  Zombies, or The Queen of the Dead's Army once in Wanda's horde; killed or destroyed, they leave their group. `split.json` "steps", from
  `network/rel/zombie_timeline.json`; unsure fates keep their last group. Checked against Wikipedia's episode summaries (Marvel Zombies (TV
  series)), which corrected the first pass: Peter, Scott, Katy and Shang-Chi die in episode 4's battle, Thor is zombified between episodes 3
  and 4, Riri is alive at the end. Check fates against a source, not memory.
- **Group records fixed by hand** (`TEAM_FIX` in index.html, November 2026): Bob joins the Thunderbolts and the New Avengers at the end of
  Thunderbolts* (owner); Buck works for Fisk from Born Again S1; Kara and Akela were S.H.I.E.L.D. before HYDRA and Centipede, then freed.
  Steve stays an Avenger after Endgame (owner).
- **Fox's X-Men split at Days of Future Past** (owner, November 2026): the films before it share one Earth; from it on, the changed
  timeline (Apocalypse, Dark Phoenix) is another. **Numbers (owner's answer 52, option 1, 4 November 2026): the Marvel Database's.** The
  original films are Earth-41578 ("Original X-Men Cinematic Timeline"; the number is the fan-run Appendix's, not Marvel's), the changed
  timeline and Deadpool's world are Earth-10005 ("Revised X-Men Cinematic Universe", named on screen in Deadpool & Wolverine), Logan is
  Earth-17315 (also the Appendix's, from the filmmakers' interviews). Earth-TRN414, used before, has no source and is gone. The Deadpool
  files moved with Earth-10005 into the changed timeline (their Atlas entries to `ATLAS_UNI.foxtrn`; Wade's 1979 jump to Three Mile
  Island stays on the original map). A person played young and old is one bubble for the shared past (First Class), and their younger
  self is a bubble of its own in the changed timeline from Days of Future Past on. Havok, one file
  across both, gets a second bubble (`fox-havok-trn`) that opens his one file. In the indexes, young and old were already separate files.
- **The Avengers stand in the middle of the Network** (owner, November 2026): the layout puts them first and the screen centres on them.
  Every other tab opens centred on its biggest Earth, the one with the most people (owner: the tabs opened off to the side, on another
  universe's Avengers or the empty space between Earths). `fitRoom` in hub-src.
  The Earths are a honeycomb, like the Apple Watch's app grid (owner, November 2026: "too much empty space", then "some overlap, not
  sensibly placed", then "the little Earth by itself looks ridiculous ... it doesn't fit the honeycomb"): the biggest in the middle,
  everyone pulled toward it and pushed apart to one even gap (wide enough that the screen's lens never pulls two together), so small
  Earths settle between their neighbours; a little taller than wide for a phone (`applyCut`, hub-src).
- **The file's ID card** (owner, November 2026), the same in the Compound and the Raft: the status stamp sits in the card's top corner so
  the text runs the full width. First and last seen are the two ends of the person's path, a line in the index's colour, with "N titles on
  the path ›" between them opening Paths. One person is first and last seen once: someone on file in both indexes counts both files, so
  their Compound and Raft cards show the same two ends and count. The same for status where a file hands over between the indexes: both
  cards show where the person stands now, from whichever index holds them at the latest title watched, in each index's own words
  (`personSt`, `RF2CP`/`CP2RF`: At large = Fugitive, In custody or Captive = Imprisoned, Allied = Active). Wanda reads Deceased in both. Under it, "Character log" and the box's name open the character log, not the box. Both only
  where the person has them (`seenLine(S, o)`). No Character log or Path buttons on the record's header line. Where the record hands over to
  the other index, that entry is the link, in the other index's colour (red to the Raft, blue to the Compound), and the "Also on file" box
  goes; a twin with no hand-over keeps the box.
- **At and Case under each record entry** (owner, November 2026): the places (At) and the Damage Control reports (Case, number and name on
  one line each) where what the entry describes happens, whether or not the sentence names the place ("sides with Steve" is the airport;
  Infinity War's Mind Stone entry is Wakanda only). Each file shows its own side: Wanda's Raft file has Johannesburg, her Compound file
  doesn't. A place shows once lit, a case once Damage Control is found; each opens on top of the file. Data: `mockup-data/at_case.json`
  ("A|T:file id:step index" -> at: place keys "id|view|sub", cases: report ids), tagged by eight agents from each title's own Atlas
  and Damage Control entries (`mockup-data/atcase/BRIEF.md`); a show's whole world is left off for people who live in it.
  `at_case_missing.json` was the list of 333 places the stories used that the Atlas didn't have; they're now added (below).
- **The missing places, added** (owner, November 2026: "I absolutely want those places added", before the audit). 72 new places, 72
  entries on places that were there, every step re-tagged. Rules from the owner:
  - **Look every place up** ("literally two seconds of googling"): Tony's lake house is upstate New York, Afterlife is in Nepal, the
    Lighthouse is under Lake Ontario, the Playground in Virginia. "Location unknown" only when no source gives one; the pin then sits
    at a stand-in spot and its note says so. Each place's sources are in `mockup-data/places/out*.json` (brief: `BRIEF.md` there).
  - **Ships and bases are places where their location is known**, pinned there like the Lemurian Star (fictional places in real spots).
    The Red Room is a place in the skies over Russia, beside where it comes down. A vehicle with no stated location is left untagged.
  - **The animated world (Earth-92131) has its own Earth map** (`ATLAS_UNI.animx`), like Fox's X-Men: Xavier's School, Genosha, the
    Savage Land, Muir Island, Asteroid M and more. Its Multiverse pin opens it (`uni:"animx"`), and its episode tags moved there.
  - **Off-world places go in an orbit submap, not on the map's edge** (owner, November 2026: the edge "just looks like it's in the south
    pole"; "I kind of like an orbit submap, especially if it can be applied to all orbits"). Every Earth map with something off-world
    has an Orbit inset in its bottom-left corner: a little globe in its ring, with a dot while anything in it is new. In another
    universe it opens that Earth's orbit map (`ATLAS_UNI["animx-o"]` etc.: `map:"orbit"`, `up:` its Earth; the Earth's own list has an
    "Orbit" row, `{uni:"animx-o"}`, drawn as the inset instead of a pin): the Earth in the middle, a low orbit, the Moon's orbit with
    the Moon, and deep space at the rim (Asteroid M, Doom's station in low orbit; Attilan on the Moon; Klyntar, the Beyonder's planet,
    the Axis of Time, the Dark Dimension out at the rim). Its crumb and back go to its Earth, then the Multiverse (`atlorb` step).  The
    main Earth has no inset (owner, November 2026: cut it): the Cosmos already has Earth at its centre with S.A.B.E.R. and Mar-Vell's lab. The Savage Land is
    on Earth, below the map's 58°S edge, so it sits on that edge.
  - **The Atlas splits Fox's X-Men at Days of Future Past, like the Network** (owner, November 2026: "the timeline earth difference
    after DOFP like in networks etc, consistency and accuracy"). Two maps on the Multiverse: Earth-41578 (`ATLAS_UNI.fox`, "The original X-Men films") and
    Earth-10005 (`ATLAS_UNI.foxtrn`, pin `u-foxtrn`, "The changed timeline and Deadpool's world"; question 52). Changed-timeline titles: Days of Future Past's
    1973, Apocalypse, Dark Phoenix. Days of Future Past's 2023 (the Chinese temple, Moscow) is the old timeline's future, so it stays on
    Earth-41578, as the old cast's bubbles do in the Network. Deadpool 2 is on Earth-10005 everywhere (owner, November 2026: "whatever
    makes the most sense for his story as a whole, not a quick punchline"): Deadpool & Wolverine calls Wade's world Earth-10005, so the
    young X-Men's glimpse at the mansion doesn't move it. The Network's split list (`split.json` `post`) no longer has it. A place in both timelines is on both maps with each one's own entries
    (Xavier's School, New York, Washington, Alkali Lake...). Jean's childhood home: New Jersey on Earth-41578 (The Last Stand), Red
    Hook on Earth-10005 (Dark Phoenix). At lines in the files point at the map of their own title.
  **Step indexes:** the keys count a file's `st` steps, so adding or removing a step shifts the rest: re-tag that file. The audit checks it.
- **Links in messages: cut** (owner, November 2026: "useless right now, I'll think of it later"). Tried twice: pills, then the names
  underlined in the text. The problem was that file links can't show before the Compound (Age of Ultron) or the Raft (Civil War) are found,
  so the early messages had none. Parked, not in the app: the matcher `mockup-data/msg/mech.js` and its output `msg_anchors.json` (every
  name with a file, case or place, by universe and title). Don't bring it back unasked.
- **Replies:** the code is in place (`MSG_REPLY`, two choices, kept in `state.cmReply`, changing nothing else) but there are none: the
  owner deleted the first drafts and is writing their own (November 2026). Don't add any. No reply on the Sokovia Accords message: signing
  is the Accords egg's moment.
- **News and messages are separate feeds** (owner, November 2026): tapping a ticker clears only its own feed; the other still gets its
  ticker.
- **Card lines: pronouns only where the person is clear** (owner, November 2026: "He fought him and he won when he lost" is the problem,
  not pronouns themselves). No leading name (the card already shows it); name the card's own person instead of a second him or her.
  Example, Sharon's card about Captain America: "Infects Sharon on the survivors' train." Done, November 2026, before the audit: 11,524
  lines rewritten by ten agents from the owner's 20 approved examples (`network/cards/BRIEF.md`), applied last in relbake from
  `network/rel/line_fix.json` (only where the old line still matches). Each card keeps one short name for its person. On the way the
  agents found and fixed lines describing the wrong person (swapped pairs) and wrong facts against the stage text.
- **A dock button for the page you're on goes back to that page's main page** (owner, November 2026: "im in agent file > compound >
  character file and I press agent file button on the dock again it should bring me back to the main agent file page ... This should
  apply to other pages"). Every page the same: what's on top of it closes, the page opens fresh at its top. Story's box covers the dock.
- **Card lines don't read as live news** (owner, November 2026, on Bucky and Vision: "makes it sound like it's in the present. Shuri is
  working on vision now. What does that have to do with the relationship"). No "Now ..." sentence in a card line ("Once shot by Bucky.
  On the same side in Wakanda.", not "Now on the same side"), and a stage says what happens between the two people, not what a third
  person does nearby. Swept: 58 lines, in `network/rel/line_fix.json`.
- **A step that names a case's incident links that case** (owner, November 2026: Ross's Civil War step names the Vienna bombing and
  showed no case, "Seems like an oversight"). Taking part in it, caught up in it or its aftermath links; sharing a city doesn't.
- **No link in an index opens an index you haven't found.** That includes battle replays and anything added later: use `ixFile`.
- **One person, one name:** a Collection holder reads as the person's file does, and a variant in another universe as the main universe's
  file, unless the screen names it differently. Spellings follow the screen and its credits (Bennie Pollack, Aida).
- **Sources:** Wikipedia raw pages (`https://en.wikipedia.org/w/index.php?title=<Page>&action=raw`) and the fan wikis, which answer only
  through their API (`https://<wiki>.fandom.com/api.php?action=parse&page=<Page>&prop=wikitext&format=json`; marvelcinematicuniverse,
  marvel, spiderman, xmenmovies, marvelanimated, sonys-spider-man-universe). Their `/wiki/` pages return 403. Space requests a second or
  two apart (Wikipedia answers 429 when rushed), and never put personal information in one.

### Rules carried over from older handoffs (October 2026, restored November 2026)

These were the owner's standing rules in earlier handoffs and were lost along the way (owner, November 2026: "some information may have
been lost over the different handoffs that I said to remind new chats about, especially writing and consistency"). They still hold.

**Talking to the owner**
- Answer only what's asked; no unrelated commentary. When the owner says "don't edit", only explain.
- Explain in plain words: lead with the outcome, keep it short, and spell out anything the owner has to do on the phone.
- Show, don't describe: screenshots of any visual change, and an MP4 (never a GIF; it won't play) for anything animated.
- Confirm which page the owner means before changing one ("the log" once meant the Agent File).
- Don't recommend Chrome. The app lives in Samsung Internet on a Galaxy S25 Ultra.
- A big, costly rewrite is shown as a small sample first (two characters, two chapters) before doing the rest.

**Consistency**
- A fix for one place applies to every equivalent place: every submap, pill, box, empty state and index. Search the whole app before
  calling something done.
- Chapter, timeline and character users get parity: whatever one view gets, the others get.
- Empty and waiting states are just their status, with no "yet" and no instruction: "No data", "No signal.", "Awaiting data.",
  "No headlines." (with the no tap-text rule above).

**Writing**
- MCU-accurate and spoiler-safe. A line may use only what the viewer knows by that title, in that box's order: no foreshadowing. No
  actor names.
- Titles from 2026 on get entries only once the owner confirms they're out; look them up first.
- A log's entries are real recaps of their title (three to six sentences: names, places, turns), so a reader remembers what happened,
  never "this happened, then this happened". Each log follows one theme across the whole journey, and every entry reads as a step in
  it. Stories aren't finished, so the last entry stays open. Chapter entries are written from the chapter's angle, not copied from the
  character logs. (The themes agreed per log are in the logs themselves: each chapter's Theme row, each character log's throughline.)
- New titles go into Release Order and the Sacred Timeline automatically; where they go in Chapters and Characters is recommended only,
  and waits for the owner.

**Eggs and effects**
- Every egg ties back to the MCU; no bloat. Quality bar: researched, recognizable, nothing flat or "jpeg" looking, well paced, sized for
  the phone, premium and cinematic. Winter Soldier's egg is the benchmark for emotion and pacing.
- Each pill gets its own moment: one after another, never stacked or cut short. An egg's Agent File pill shows after its animation
  ends (the few that ride their spoken line keep it there: Worthy, Puny god, Eyes only, Dance-off, the Watcher).
- Effects use `fx-` class names.
- **Never propose again:** a build-your-own Avengers lineup, the Citadel at the end of time, a "Previously on" recap, "unlock characters
  as you meet them". **Scrapped by the owner:** every Falcon egg, Ship of Theseus, the Scarlet Witch egg, a face doodle as a file
  photo, the paper case-file / S.H.I.E.L.D. dossier look (replaced by the data log).

**Phone gotchas**
- A phone's hover sticks, so hover effects only apply to a real mouse (`@media (hover:hover)`).
- Samsung's dark mode recolours light SVG art: paint light art with CSS gradients.
- Samsung keeps the icon and name from when the app was added: a change needs the app removed and added again. Icons stay plain, not
  maskable, or Samsung frames them in white.
- A fade read as a blink and a sideways slide as a shake: prefer an instant swap.
- When the owner reports something desktop can't show, ask for a screen recording, pull frames with ffmpeg and measure them (the phone
  is 1080x2340 screen pixels, 2.5 per page pixel).

- **Test build (7 November 2026): the Snap report, built** (owner: "build the report, ticker, memorial etc idk about atlas ... build it
  I guess and let me get my hands on everything"). Worked out once from that Snap's list (`snapReport`, kept in `state.snapRep` until
  Whatever it takes): a priority message in Comms (`COMMS` entry `__snap`, its fields getters; `cmExtra` draws the report, `snapRepHTML`)
  signed by the first survivor of `SNAP_SENDERS` (Natasha, Steve, Rhodey, Okoye ...); the ticker's headlines (`NEWS["__snap:<id>"]`,
  `newsLiveT`); Last seen in the Atlas (a Lost switch beside Fit, red pins with counts, "Last seen here" names on a place's sheet;
  `snapLSPins`, `snapSheetBits`); the Vanished memorial in San Francisco's sheet (a door like Damage Control's; a tab per universe; a name
  several versions share carved once with a count). Names open their Network card (`data-netid`), places open the Atlas with the layer on.
  Undone: "All accounted for" and two headlines; the memorial and the layer go. The Network's `netPool` now also gives each person's
  name, universe, group and connections. Not on main: built straight into the app's code (no MOCK), so it goes with the next main push.
- **The Vanished is a full page** (owner, 7 November 2026: "should open full page to give the impression of a true full sized monument"): `#vnPage`, a stone slab with a cap and base over a dusk sky, the title carved large, a tab per universe, names in two columns; opened from San Francisco's door and from the report's "+N more" (`snapWallOpen`); ✕ or the phone's back closes it and nothing under it (its own history step, `popstate` caught first).
- **The report is on your Agent ID** (owner, 7 November 2026: "don't make it an index, make it on the agent card"; an Archives card came first): while the Snap holds, the ID card gets a row under Files, "THE SNAP · N unaccounted for ›" (`.hf-snap`), opening the report in Comms (delivering it if the ticker hadn't yet). Gone once undone.
- **The lost open nothing** (owner, 7 November 2026: "I can still click them, it opens their Network and then I can still open their file and character log?"): the report's Missing and Last seen names are only names ("Subject lost in the snap."); the Network's `netGo` and its search skip anyone in `SNAPS`. Those still reporting in open their file (owner: "should open their file not their network"; the Compound's, else the Raft's, via `fileGo`, so back returns to the report; a name with no file you can reach yet is plain).
- **Paths' redraw no longer freezes the page** (owner, 7 November 2026: "the path animation took a long time to go through and settle"): sampling each line through the browser (`getPointAtLength`) took 8 s before anything moved; lines are now read from their own M/L/C commands (24 ms). Paths' dust is quicker too (1.3 s over 1.6 s; coming back 1.2 s).
- **Paths closes up and opens like the lists** (owner, 7 November 2026: "it just kind of pops up fully spaced out, or fully closed
  out ... that doesn't match the rest"; and its dots flashed before coming back). `snapMapRedraw` now moves the map on the Characters
  list's curve: each line drawn between its old and new shape, matched title by title (by length they swung); stops, titles, names and
  years slide; a stop that changes shape crossfades (`.snap-old`); anything new waits hidden for its dust. Coming back, a shortened name
  dusts out first. Pop detector clean both ways, several runs.
- **The Snap report's words (owner, 7 November 2026; corrected the same day: "I want the count of how many are gone, just not out of X"):** the report shows how many are gone (Unaccounted for, a big number; a count beside each universe; Hardest hit "N gone" or "Wiped out"), never "of X" or a total. Earlier wording, kept where it still holds: no "of X" and no totals anywhere ("there aren't 1400 people on Earth": the
  files aren't the population), no Earth number in its heading; the message reads "Half of the population is gone. This is the count so
  far. We keep checking."; the first headline "Half of Earth gone in an instant", a place "hardest hit" with no count, a team "only N
  left";  The wall carves a name several people share once
  per Earth, with that Earth under it (the Sacred Timeline's own plain), never "· 2".
- **Rules from this round (owner, 7 November 2026):** don't change how something works without being asked (I kept Thanos out of the
  Snap unasked: "Why would you exclude Thanos? Did I ask? No"; reverted; anyone can be snapped). No instruction words anywhere, "scroll"
  included (the memorial mockup said "362 NAMES · SCROLL"; it reads "362 NAMES").

## Coverage: everything the app shows, and what checks it (7 November 2026)

Owner, 7 November 2026 ("And the audit missed this why? ... Just do other circles and coverage list"). Before calling any audit done,
walk this list; anything new the app shows gets a line here, with its check, the day it ships. "Audit part N" is `mockup-data/audit2/`
(the facts, against sources); "ct.." are the tests in `mockup-data/tests/` (the app's behaviour). **GAP** means nothing checks it.

- **Titles, orders and seasons** (Sacred Timeline, release order, chapters, character boxes, episode names and counts): audit part 7;
  ct42, ct43, ct45, ct46, ct48. **Box quotes:** part 7.
- **Logs** (recaps, staged rows: period, aliases, affiliation, status): audit part 5.
- **People's groups and their stages** (`TEAM_AUDIT2`, `TEAM_LEFT`, split.json), shown in the files and as the Network's teams: audit
  part 1 (locked at 1.1%); ct64 (a person stands in a title's group).
- **Files** (the Raft, the Compound, the Collection: kind lines, steps, statuses, aliases, factions, At, Case and Held lines, First and
  Last seen): audit part 3; ct49 to ct53, ct57, ct60 to ct63; `content.js` (nothing too early, nothing pointing nowhere).
- **The Atlas** (places, pins, Earth maps, the At lines' places): audit part 4; ct54, ct59.
- **Damage Control** (reports, replays), **news headlines**, **Comms messages**: audit part 6; ct58. The news outlets' names (`SRCX`):
  **GAP** (not in part 6's brief; small).
- **The Agent File** (eggs, stones, achievements, insignia, level, keycard): audit part 8; ct40, ct56.
- **The Multiverse map, the Incursions wall, the Watcher's realities:** audit part 9; ct52 (tabs), ct61.
- **The Network's connections** (kinds, stages, texts, who lines, episode tags): audit part 2 (fresh 600 at 3.8%, fixed); the episode
  second pass (`mockup-data/episodes/`). Mutual connections are built from these (no data of their own).
- **The Network's circles** (families and places someone stands in when they have no team): Sacred Timeline, all 184 checked 6 November
  2026 (7 staged); the other universes, all 126 people in 81 circles checked 7 November 2026 (the 1988 Peter Quill and the zombie
  Vision moved; Dazzler and Carnage staged; Leech at Worthington Labs, the Brood at Weapon X, Finesse with Daredevil, Bruce with the Gamma
  Beasts confirmed). One-off reads: **GAP**, no test keeps a circle from showing before its title (`CIRC_FROM`).
- **Which Earth a Network person is on** (`earths.json`, the card's top line off the Sacred Timeline): the Earth numbers are part 9's;
  who stands on which Earth was owner calls, never sampled. **GAP**.
- **The Network's cards as shown** (the top line, Groups, In N titles, Who's who) and the room's group names, in every universe tab:
  ct64 and ct65 open cards on the Sacred Timeline only. **GAP**: nothing reads a card off the Sacred Timeline ("Starforceby" got through
  this way, 6 November 2026). Offered to the owner as "read every card on screen"; not taken up 7 November 2026.
- **The universe tabs' names** (indexes and the Network): ct52 (`slNamed`, the chapter box, the Extras character box, every title).
- **Offline and loading** (sw.js, the split data file, the Network's frame): swtest; smoke.
- **Wording rules** (no em dashes, the owner's words): `check.js`, `content.js`.
- **Parked mockups** (the Time Machine, Six Degrees, landscape): test build only; not covered, not on main.

## Mistakes not to repeat

- **Laying out a page without asking what it's used for (November 2026):** landscape's open box was split into a header column and a
  title column because Story's page had been; the owner: "Think a little bit about actual usability before doing some changes". Before
  any layout change, name what the person does on that page and give that the room.

- **Matching people by name alone, again (November 2026):** the Network merges a Raft file into a Compound file of the same name,
  and links same-name people across universes as "other versions". When the left-out characters went in, Phastos's son Jack (the
  Compound) was merged with Hammer's assistant Jack (the Raft): he stood in Hammer Industries with Hammer's and Vanko's ties, out of his
  family's circle, and five Jacks plus Bobby, Dave, Luis, Sergei, Raza, Talos and Blackwell were each other's "versions". The owner
  found it ("so fucking obvious things that you think would have been caught when I did a multi day god damn audit"). Fixed: a
  name merge also needs a shared title (hub2.js), `NOTVER` keeps first-name and codename matches from being versions, Ben and Jack
  stand in "Phastos's family" (one spelling; the old "Phastos' family" entry went), and ct67 checks every person's current group
  against their own file, every merge for a shared title, and the version links. After adding people, run ct67 and read every new
  person's card in the Network.

- **Rerunning a generator over hand edits, and not reading the build (November 2026):** `unfiled/merge.py` rebuilds its adds and
  episode tags from the `chk*.json` batches. Rerun after VisionQuest and the Roxy Glass fix (both edited elsewhere), it put the
  adds after VisionQuest's edits and reverted the tags and Roxy's stage. The build printed 7 "answers: no file" lines and the
  push went out anyway. Fix data at its source (the chk file a generator reads), never only in its output; after any rerun,
  `git diff` what it wrote; and read every line the build prints (rebuild.sh now stops on them).

- **A stage written for story order, sorted by title order (November 2026):** the group audit put Endgame's 2012 stage first in
  Sitwell's, Pierce's, Rollins's and Rumlow's files, meaning "earliest", but every group stage is ordered by its title's place in the
  timeline, so Endgame's came out last and left all four in S.H.I.E.L.D. with everything watched (the owner found it). Each stage was
  checked as true for its title; nobody checked where the person ends. After any group change, check the last group with the whole
  timeline watched (ct66 does it for past visits in later titles).

- **A gate on the wrong record name (November 2026):** the Case lines and the links into Damage Control asked `earned("damagecontrol")`,
  but the Agent File records a discovery as `egg-damagecontrol`, so no one ever saw a Case line (the owner found it). `dcFound()` reads
  `state.eggs.damagecontrol`, as the Archives do. The content check now fails any `earned("...")` naming a record that doesn't exist.

- **Gathering data with a mockup switched on.** The episode pass gathered its moments from the dev build while the WandaVision mockup
  was in it, so Wanda's real entry took a mockup entry's tag. Gather from a build with no mockups (or the main build), and check a
  sample end to end (`episodes/check.js`) before pushing.
- **Two Sacred Timeline people with one name** (Vision and S.W.O.R.D.'s Vision, Maria Rambeau and Binary, every Earth-838 variant):
  connections are matched by name, so the later one took all of them; the main Karl Mordo had none. relbake's `BY_ID_ONLY` lists the
  ones reached by id only. After any new variant, list the names shared inside the Sacred Timeline and check both sides' connections.
- **The Network laid out while hidden walked everyone over when shown** (it only moves people while on screen). Anything set out out of
  sight must be put straight on its spot.

These happened in earlier chats. Each cost the owner time.

1. **Inferring a group from a place or a person.** Cyclops and Nightcrawler were tagged Weapon X because Stryker brainwashed them at
   Alkali Lake; X2's operation is Stryker's own. Before tagging, confirm the screen shows this person serving that named group in that
   title.
2. **Using names the screen never says.** "Red Queen" comes from comics and marketing (the Black Order is the owner's exception). Fan wikis list affiliations
   from comics and tie-ins: check the film or episode supports them.
3. **Reading an unclear answer as a decision.** "A servant isn't a group, it's an affliction" was taken to mean "drop them", and the owner
   meant the opposite. When an answer can be read two ways, ask again with both readings as options.
4. **Trusting agent output without a second pass.** A sweep of about 1,000 additions had 97 problems that an independent re-check found.
   For any agent-made data, run a separate pass that tries to disprove each claim; give it the claim and the file, not the original
   reasoning. Show the owner what changes before main.
5. **Merging slices without reconciling them.** Separate agents named the same group differently ("Cerberus" and "Cerberus Squad") and
   disagreed on rules. Reconcile names before merging, and check a person's hero and villain files agree.
6. **Leaving past memberships open.** The Winter Soldier showed "U.S. Army" as his current faction and Shaw "Nazi Germany". After any
   faction change, check the current (last) stage of every touched file is where the person really stands.
7. **Keying a stage to a whole multi-season show.** It only opens once every season is watched. Key to the season's own title.
8. **Arbitrary design.** Fury's first band of "redacted bars" had no reason for its spacing. Build one motif with a reason, evenly spaced,
   and show screenshots before committing.
9. **Setting scroll on a hidden element.** A hidden panel ignores `scrollTop`, so the indexes kept each other's scroll. Show first, then
   scroll.
10. **Treating stop-hook messages as permission.** They are not; pushes to main wait for the owner.
11. **Restarting agents after a usage limit.** When parallel agents stop on a limit, resume them with SendMessage after the reset; their
    work is kept.
12. **Capping steps, and only checking what's there.** The original briefs said "2 to 8 steps, merge minor appearances", so Maria Hill had
    no Agents of S.H.I.E.L.D. steps and Jasper Sitwell 2 of his 8 titles. Every audit since had only checked existing steps. Never cap a
    file. A completeness check compares each file with its subject's real appearances.
13. **Letting rulings drift between agents.** Re-checkers ruled differently on Agents of S.H.I.E.L.D. seasons 6 and 7 and on Life Model
    Decoys. When a convention comes up, write it into every brief at once and override the stray verdicts.
14. **Easing on a whole multi-keyframe animation.** It warps every keyframe's timing (Fury's pager dropped early and vanished
    mid-exit). Put the easing on each keyframe.
15. **Answering with a count.** The owner asked what was on main and got "six". Give the list.
16. **Building a feature twice.** The sling ring and the Watcher both teleported. Check what already does the job first.
17. **Building copies at the moment of a swap.** The Watcher's return built ten full-screen copies in the same frame it removed the
    original, so the phone blinked. Build the copies early, stacked over the original, and only start them moving at the swap. But not
    so early that two sets of full-screen pieces exist at once: twenty layers were too many for the owner's phone.
20. **Trusting desktop and emulation for phone rendering.** The Watcher's pieces fell whole in headless Chrome, emulation included, but
    on the owner's Samsung phone their contents stayed behind (fixed-position children not moving with a transformed parent). Make a
    moving element its children's frame explicitly (`will-change: transform`, children absolute), and ask the owner to check on the
    phone before main.
21. **An effect you only watch must not pass taps through.** The Watcher egg's layers ignored taps, so rows under it got ticked. Cover
    such an effect with a layer that takes them.
18. **Copies that miss the box's variables.** `pinCopy` dropped the box's colour variables, so the ticks' boxes went blank on every
    effect that copies a box. A copy carries the box's custom properties.
19. **Testing with a mouse only where a finger is the real input, and the reverse.** A circle drawn with a mouse clicked the box under
    it. Check both, and remember headless can't scroll natively, so touch scrolling needs the owner's phone.
22. **Changing source steps under the fix files.** Adding a "past" label to the Time Heist steps in `coll_mcu_a.json` made two audit
    ops (F640, F650) stop matching, and the Eye of Agamotto's and the Soul Stone's fixes dropped off main until the build's
    `audit: no step` lines were read. After touching any source step, build and read every line the build prints.

23. **Matching people by name alone.** In the Spider-Verse tab "Peter Parker" is nine files, and a name-only match linked the Raimi suit
    to Miguel O'Hara; a hand-made lead sent What If's Helen of Troy to Helen Cho. Require a shared title, let a tie link nothing, and test
    every hand-made link against the data.
24. **Asking to push the working branches.** Only main needs the owner's yes. Asking for anything else (the handoff, the working branch)
    wastes the owner's time and was called out more than once. Push those yourself, and say so in a line.
25. **Filing a found problem instead of raising it.** The Collection's holder list mixing eight Spider-Men was noticed while building the
    holder links and only written under Open items. Tell the owner the moment you find something wrong, with what it is and a fix.
26. **Writing an audit brief from a sample instead of from these rules** (November 2026). The people second pass told checkers that a
    group someone left before their first title is "backstory, not a stage", that brainwashed service and workplaces don't count, and
    let them take group names from fan wikis. HANDOFF says the opposite on all four (a hero file notes a villain past even outside its
    titles; brainwashed, forced and undercover service count; any organization counts, companies included; a group's name is the one
    said on screen). ct49 caught the Winter Soldier's war years; the rest were found on reading HANDOFF and reverted or re-checked.
    Before writing any brief, copy the binding rules from this file into it (`audit2/people/RULES_HANDOFF.md` is the people set).
27. **Changing a file's steps while other data points at them by place.** A file's places and cases (`at_case.json`, "g:id:step"), its
    episode tags (`ep_tags.json`, "title|n"), its handover rewrites and drops (`handover.json`, by title and n) and the Network's card
    rewrites (`line_fix.json`, "a|b|stage|side") are all keyed by position. Inserting or moving a step shifts them all. Re-key them with
    the change and check the result against the built app (every changed file equal to what was checked, every other file unchanged).

## Open items

- **Audit status (4 November 2026, all on main as of ab088a6):** parts 1 to 3 (people, the Network, the files) are done: checked, second-checked,
  applied, then a fresh random 600 of each rechecked (people 1.6%, the Network 4.3%, files 1.2% wrong, all fixed after a second check),
  then the Network's last pass over all 7,357 stages, then the owner's answers to the 59 report questions. Parts 4 to 9 followed the
  same day (see "Where things stand"), all on main since `0695617`. The owner's bar is 0 to 1% wrong; parts 1 to 3's last samples were over it for the Network
  (4.3%), so a fresh Network sample is owed before calling part 2 locked. Audit records: `mockup-data/audit2/`.
- **The round report (5 November 2026)**: https://claude.ai/artifact/4VKPvWnF5NY3zcyirGemoX, decisions 60 to 63 (push the audit fixes
  and the Watcher; slim the launch page; the Doctor Strange & Wong quote; recount part 1's sample under the wrong-only rule). Answers
  save in its `answers` collection and come back as a comment thread on Submit, like the first report's.
- **The report page** (questions and answers): https://claude.ai/artifact/ABJLLQ9XwpJvrReuCNjfny. Answers come back as comment threads
  (the page's Submit). All 59 answered and done; new questions go on as 60 onward.
- **Held (built 4 November 2026; approved by the owner, "Love the held item"; goes to main with the next push):** under a file's entry, beside At and Case, `recHeld` lists
  the Collection objects whose step in that title ends with this person as holder (`heldIx`, matched to files the way a holder's
  list is, `cxHoldFiles`), on the title's last entry only, once the Collection is found and the object's own step is reached; each
  opens the object's file on top (`data-held`). A show's running "In episode N," finds its season (`heldKey`). Specimens have homes,
  not holders. Test: ct63. Holder entries that match no file entry are audit leads in `mockup-data/audit2/held/leads.json`.
  The first ask was a "Held" line under a file's entry, beside At and Case: the Collection
  objects that person holds in that title (the Darkhold under Wanda's Multiverse of Madness entry), shown once the Collection is found.
  It comes before audit parts 4 to 9, so the audit covers it.
- **The audit plan** (owner, November 2026): step by step, in HANDOFF's words above. 1) Build the content check and run it in full,
  fix what it finds. 2) The audit in nine parts, in order: people (groups, Earths, versions), Network connections, files (records,
  statuses, hand-overs, At and Case), Atlas, character logs, Damage Control and Comms (messages and headlines), the story lists and the
  boxes' own text (titles, order, years, running times, episode lists and tags, quotes, unlock lines, rename notes), the Agent File (64
  eggs, 6 stones, 136 achievements, insignia names and hints), the Incursions wall and the Multiverse (lost Earths, TVA notices, the
  Watcher's realities). Paths and the Log have no text of their own: they're covered through the files and logs. The Atlas part also asks
  what's MISSING (owner: Earth-67 had no season 2): the content check flags each file step whose At line names a place with no entry
  for that title, and the Atlas checkers add the entry or correct the At line. Parts 7 to 9 were
  added because nothing had been checked under the locked rules; the October lore audit and the eggs audit were single unlocked passes. Each part: fixed yes/no questions, a change needs
  a source, a second checker confirms it, every checked entry is locked, patterns fixed as a whole. 3) After each part, a random 600
  of the passed entries are rechecked from scratch; the owner's bar is 0%, at worst 0.5 to 1% ("if I can't get 0% wrong then .5-1%"):
  0 wrong in 600 passes, 1 to 3 are fixed with their pattern and a fresh 600 drawn, more goes back through the part. 4) The full content
  check again after each part. The audit's agents need the owner's "use a workflow".
- **Cut completely (owner, 13 November 2026: "It's so bad", then "Cut it completely"):** Story events, the datapad living through
  a title's big turn after you watch it (Ultron getting into the datapad and the Vision burning him out was mocked up and removed;
  the Winter Soldier, Endgame's five years and No Way Home's spell were offered). Don't pitch it again in any form.
- **Cut (owner, 13 November 2026: "These are all terrible and useless"):** Origins (a tree of where powers come from), the Codex
  (a staged glossary), Redacted (guess a blacked-out file), and Wrapped and Compare with a friend ("should have been cut"). Don't
  pitch any of them again.
- **Owner's calls, November 2026:** the six ideas pitched in October (the Doomsday update, a watch diary, time on the clock, a release
  radar, a home screen widget, a share card) are cut: don't pitch them again. Dropped, don't raise again: Doomsday and Secret Wars
  content, the Encore revisit, Banner and Doom, the sky's first-minute redraws, confirming the cold-start fix. The weakly fitting kinds
  on the off-screen connections (Ezekiel and Tony, Walker and Steve, J.A.R.V.I.S. and Edwin Jarvis, Banner and Erskine, Valentina and
  Ross, Ridley and Karen, Lorelei and Thor) stay as they are.
- **Done, on main (November 2026):**
  - **Episode by episode** (owner: Comms, the Network, the Atlas and related info "could be episode dependent"). A title-keyed moment
    can be `"Title#N"` (news keys, a message's `t`, an Atlas entry's title, a Network stage's title); a file step can open "In episode
    N," like "In season N,". `atlSeenT` counts it seen once that episode or a later one is ticked in any list, or the whole title is
    watched (`epMax`, `epReach`: a show filed whole and by season, like Agents of S.H.I.E.L.D., counts ticks in either); `tn`/`tnh` show
    "WandaVision · Episode 7" or "Agents of S.H.I.E.L.D. S2 · Episode 3"; `atlOrd` sorts it inside its title. The Network gets the
    episodes ticked (`netSeen`'s 4th argument), counts an episode-tied stage as meeting, and shows the episode on the connection.
    **The data:** `mockup-data/ep_tags.json` (the app: `st` file steps, `at` Atlas, `nw` news, `ms` messages; applied at load,
    `EPTAGS`) and `network/rel/ep_tags.json` (the Network's stages, applied by relbake). Eight agents tagged all 5,717 moments in 115
    shows with the episode by which everything the text says has happened (never earlier); 4,437 got an earlier episode, 1,280 are
    finale events and stay as they were. `mockup-data/episodes/`: the brief, the gatherer (`dump.js`), the checker and merger
    (`merge.py`: every moment answered, in range, an "In season N," step inside season N), and an end-to-end check (`check.js`).
    Rerunning: gather with the handover applied, then merge. A moment the agents couldn't place falls back to the last episode.
  - **The Compound and Raft handover: done, on main (November 2026)**, see "How the app works" below. 77 people have both files; 54
    are handed over (`mockup-data/handover.json`, researched by four agents against the wikis, validated by
    `validate.py` rules: every pair once, statuses from each side's list, no dashes or fourth-wall words, no title lost, each switch
    title told in halves). 15 who stay on one side all along keep both files whole (a handover would empty one file and make it
    vanish: Leo Fitz as The Doctor, Lash, Sony's Venom, Morbius and Kraven, the Bloodpack, Brigid O'Reilly, the white Vision and
    others). The 8 Runaways parents share one Raft file (PRIDE), which is never handed over.
- **The appearance sweep's open calls are settled** (`appear_sweep.json`, `owner_calls`): Muse gets a Born Again S2 step (Heather's
  memories of his attack, not her hallucinations), Peggy an Agents of S.H.I.E.L.D. S7 step (Simmons posing as her in 1955). No step for
  Jameson in Venom: Let There Be Carnage (promotional footage). Uncle Ben keeps his "Intervention" step (the real night Peter relives;
  the spirit guiding him is a vision and stays out). Jean keeps X-Men: The Animated Series seasons 4 and 5.
- **Drafts: the Time Machine and Six Degrees (5 November 2026, test build v147, mockups, on the back burner).** The owner
  asked to "draft up 6 degrees and time machine in the build". Both run only on data the app already has; nothing new was written or
  researched. Screenshots were shown in the chat.
  - **The Time Machine** (`/* MOCKUP BEGIN timemachine */` in index.html's CSS and script). A "Time Machine" pill on the Sacred
    Timeline page, under its legend, opens an amber band over the dock (the ticker hides under it while it runs): the stop's year
    (the timeline's era, "Undated" where it has none) and title, a slider with ‹ ›, "13 / 147", and Present, which leaves it. The stops
    are the Sacred Timeline's titles you've watched (or reached an episode of), in story order (`DATA.timeline`, always story order).
    It opens on the last watched title. At a stop, `atlSeenT` and `atlEvSeen` (now `let`, the mockup
    wraps them) count a title only up to that stop (`tmIdx`: a title's place on the timeline; an episode of a whole show finds its
    season; a whole show counts once its last season has come), so the Atlas, the Network, the files (steps, statuses, first and last
    seen), Damage Control and Comms all show the story as it stood then. A title off the Sacred Timeline (the Incursions) is outside
    time and stays as watched. On the Story page the titles after the stop dim and the stop is ringed. Nothing is saved while it
    runs (`persist` is held; the state is snapshotted on the way in and put back on the way out, so read marks and the Network's
    known list are as they were). A tick or an episode changed while travelling brings you back to the present with the tick kept.
    Checked in headless Chrome: at The Avengers the Atlas lights 111 places of 278 and Tony's file has 4 entries; at Civil War,
    7 titles, Active, last seen Civil War; back at the present, everything as before.
  - **Six Degrees** (in the Network: `network/src/hub-src.html`, its CSS block and the script at the end; `network/network-hub.html`
    rebuilt by putting the existing baked data back into the new source, so nothing else in the Network changed). A gold "Six
    Degrees" pill at the right of the Network's title, hidden unless the app calls `netMockOn()` (only the app's timemachine mockup
    block does, so main's network.html carries it hidden). It opens a full-screen sheet like Search, on a pair to start from: From
    and To with Par N between them (the shortest chain), a line saying what to do, **New pair** and **Start ›** (owner, 5 November
    2026: "how am I supposed to play? ... no like start or go"). Either name can be tapped to pick your own from a list of everyone in
    the room with a connection (searchable); a pair with no chain says so and can't start. Playing: the chain so far (each link with
    its kind, the latest stage you've watched in full and its title or episode), then "Link N · <name>'s connections", each a card
    with an arrow, by kind; Undo, Reveal (gives up and shows a shortest chain). Linked: "6 links. 2 over par." with both chains,
    **New pair** and "Lock onto <name> ›". A new pair is two familiar faces in the room you're in (the top fifth by titles seen), three
    or four links apart where the room allows, at random. Only people you've met and connections you've seen count, so it's
    spoiler-safe; with the Time Machine on it's that moment's room.
  - **Six Degrees, reworked (owner, 7 November 2026: "make the game in the actual network map ... as I tap on each it becomes a
    chain instead of the list"; "hidden somewhere else so it's a discovery").** No pill: hold the Network's title (0.8 s; `SIX_ON`
    still set only by the app's mockup call, so main's network.html has it off). Played in the room (`GAME`, `gameStart`, `gameTap`):
    the view centres on From (owner: "the camera needs to center on the starting point"); From and To in gold rings, To pulsing; the last link's connections lit with faint threads in their kind's colours, everyone else
    dim; a tap on one adds a gold thread and the view follows; a tap on a link already in the chain goes back to it; a tap on anyone
    else says "Not linked to N". A bar at the bottom (`#six6`): From › To, "Link N · par P", Undo, Reveal, New pair, Done; linked,
    "N links · par" or "N over par", Shortest (a white dashed chain), New pair, Done, and the view pulls back to the whole chain
    (`gameFit`; the chain's people stay standing as themselves, not folded into their groups). The old sheet's code is still there,
    unreachable; cut it when this is promoted.
  - **No daily anything** (owner, 5 November 2026: "Wtf is this daily shit nonsense"): no daily puzzle, daily pair, streak or
    anything else that runs on the calendar. A game gives a new round whenever you ask.
  - **Parked (owner, 5 November 2026: "put them on the back burner"), not to be raised until the owner comes back to them.** Open
    questions, asked in the chat on 5 November 2026: where the Time Machine's way in goes; Release Order;
    ticks while travelling; Six Degrees per universe or Sacred Timeline only; the names. (The daily pair was cut on the owner's word.)
  - main is untouched: mainprep cuts the timemachine block (checked: no `tmBand` or `netSixOn` call in the main build), and check,
    smoke, ct64 and ct65 pass on a main build with the new network.html.
- **Home screen: cut (owner, November 2026: "Cut it completely").** A datapad Home page leading the dock (an Agent ID strip, Up next,
  readouts, every page and archive as a card, then restyled as S.H.I.E.L.D. hardware with dials and a power-up) was tried in the test
  build and removed entirely. Story stays the front page. Don't bring it back unasked.
- **The Classified eggs:** the audit is at https://claude.ai/artifact/5tqx9SYTYccbT2whKbNgfJ (64 ranked, cuts, fixes, gaps, 40 ideas). The
  owner kept all 64. The Agent File's eggs are split as evenly as possible over its pages, and the number of pages grows as eggs are
  added so no page gets long (owner, 14 November 2026: "My rule was never to add agent files by groups of 4 ... It was to split them
  evenly (or as much as possible) over x amount of pages ever growing as more eggs are added"; "add eggs in fours" was a misreading). Its bug list, by number: fixed
  are #4 (the replays' back door), #8 (the mouse holds take a 10px wobble), #9 (On your left's edge counts only above the titles, never
  beside one), #10 (Sorcerer Supreme's rings reach 120px round the corner, never the Profile button) and #11 to #17 (every wrong hint and
  how-to, text only; Marvel Studios is now titled The Marvel Cinematic Universe, like its card). The rest are features, not bugs (owner,
  October 2026), so leave them as they are: #1 Worthy needs the whole Thor box ticked, Doomsday and Secret Wars included; #2 One last
  page and #3 the Battle of New York play without a watch gate; #5 Variant draws a [ Classified ] name's lines; #6 Level 7 counts when
  you tap outside its files; #7 a repeat hold stacks Hello, Peter., Mutant powers, the Uni-Mind and Thwip. The bug list is closed.
- **The Android app (`android-app/`, October 2026):** the owner's chosen way past One UI 9's grey strip. A plain Android shell, no framework:
  one full-screen WebView onto the live site (`MainActivity.java`), so every push to main reaches it with no reinstall. The status bar is
  hidden (a swipe down from the top shows it for a moment), the page draws around the camera (`viewport-fit=cover`, its own
  `env(safe-area-inset-*)` padding), the navigation bar is left alone (the owner goes back with NavStar's side swipe), Back is the page's
  own history (`webView.goBack()`, from the front page the app goes to the background), vibration allowed, an offline page until the site
  has loaded once. Its storage is its own, and progress lives there: there is no save code to move it any more, so Android's own backup
  is on (`allowBackup`, version 1.1, versionCode 2): the phone backs the app's data up to Google with the rest of the phone. Raise
  `versionCode` for every new build, or the phone won't install it over the old one.
  - **Updating:** site changes reach the app when the owner fully closes it (swipes it from recent apps) and reopens it online; Back only
    sends it to the background, so a reopened app keeps the old page. The owner is happy with that: no auto-refresh (October 2026).
  - **A new APK is only for the shell:** full screen and the system bars, the icon or name, Back with nothing left to go back to,
    permissions (notifications, camera, widgets), the offline page, the site's address, or an Android update breaking the shell. Everything
    else is the site.
  - **Build** (from `android-app/`; Android SDK at `/opt/android-sdk`, platform 36 and build-tools 35, with `sdk.dir` in
    `local.properties`): `gradle --no-daemon -I mirror.gradle assembleRelease -PdpStore=<key.jks> -PdpPass=<password>`. Maven Central
    answers 429 in this container, so `mirror.gradle` (an init script, kept outside the repo) puts
    `https://maven-central.storage-download.googleapis.com/maven2/` in front of the project's repositories.
  - **The signing key** is never in this public repo. The owner holds `datapad-release.jks` and its password (sent in the October 2026
    chat). An update to the app itself must be signed with it, or the phone refuses it and the old app has to be uninstalled, which wipes
    its storage: ask the owner for the key before building one. Changes to the site need no new app.
- **The owner's phone:** the Android app above, installed October 2026, fixed the grey strip (owner: "It's fixed"). Before it, the app was
  installed from Samsung Internet. After One UI 9, SystemUI Tuner still hides the status bar, but the
  installed app kept a grey strip where it had been (Samsung Internet itself stayed fully immersive), so `manifest.webmanifest` now asks
  for `"display": "fullscreen"` (October 2026). Nothing in the code checks the display mode. A manifest change needs the app reinstalled
  from Samsung Internet. Wrapping it as an Android app (Capacitor) was discussed and not
  started; battery came first.
- `cxDark` still takes the Collection's case as well as a title (`b`), though only titles use it now.
- **Cut in October 2026 (don't bring back unasked):** J.A.R.V.I.S. search, Sound and the sound board, the War Room, the TVA and Wakanda
  skins, the clearance exams, Eyes Only, the Eye of Agamotto, the arc reactor, the Aether, the Rolex and the other eleven touchable
  cases, Handle with care, and the Watcher's jump elsewhere.
- Upcoming titles (Avengers: Doomsday, Avengers: Secret Wars) stay on the main line on purpose: the main line is finished once they're
  out and watched.
- Decided and closed: Ant-Man and the Wasp stays out of the S.H.I.E.L.D. box; Bucky's hero file keeps HYDRA; Gamora and Nebula are in
  Thanos's forces while they serve him, never the Black Order (owner, 4 November 2026).

## The November 2026 round, all on main (newest last)

- The Network as its own file (`network.html`), loaded ahead out of sight; the launch page back to 3.65 MB.
- The Network: group colours, a tighter room, no jump on open, the camera framing what you've watched, no Back buttons, back closes
  the card (`netcard` step), Open file only once found, a file previews its first connections, a reveal for newcomers (dock dot and
  pop-in). Every page title at one height. The Paths card above the ticker. The main Karl Mordo's own connections (`BY_ID_ONLY`).
- The Log's tabs: Chapters and Characters.
- The Compound and Raft handover: 54 people, one history between their two files (`handover.json`).
- Episode by episode: 5,717 moments in 115 shows (`ep_tags.json`, `network/rel/ep_tags.json`).
- Texts the episode research flagged, checked against the wikis (`mockup-data/episodes/flag_fixes.json`): 21 Network texts rewritten
  and 6 cut through `network/rel/text_fix.json` (relbake applies it last, after the episode tags); D.W.'s Luke Cage step fixed in its
  data files; two Atlas entries that never happen in their titles removed (What If's monster fight in Peggy's world, Slingshot in
  Bogotá), their places' episode tags renumbered. 13 flagged texts checked and kept.
- **The review pass** (the owner asked whether everything had a writing and accuracy pass; it hadn't, fully). An independent review of
  all 124 texts written this round (the handover's rewrites and the earlier corrections) found 3 real errors (Yondu, Joy Meachum,
  Cherry's name). Eight agents re-derived every early episode tag blind (`mockup-data/episodes/`: `BRIEF_second_pass.md`,
  `compare.py`, `apply2.py`): 90% agreed; where the second pass was later, the later episode stands (225 tags moved, so nothing shows
  before it happens). Their sources turned up 11 more wrong texts, each checked against the wiki before fixing (Frank tortures Wolf, not
  the reverse; Agatha kisses Death; Polaris's dismissal; Koenig at Providence; Kazi dies in Hawkeye; Skully's pawn shop; May's
  "strongest recruit" is season 3; Fury's Iliad order; Mack and the Chinatown Crew; Elena's powers; Trip's Quinjets). `text_fix.json`
  now also fixes who lines, and holds `sub` (a name a title never says: Cherry is only "Cherry" in Born Again S1). Unconfirmed, left as
  they are: Marci and Matt in The Defenders, Madisynn's night out with Jen, Black Tom and Banshee as brothers (an earlier deliberate
  call), a Malick hostage date in AoS S7, a May and Yo-Yo line in AoS S7, how Lonnie Lincoln gets his powers.
- **The handover's last calls (owner: "close out the choices"):** Vision is handed over (the Compound, the Raft for WandaVision as
  S.W.O.R.D.'s weapon, the Compound again from VisionQuest). Five who are never on the other side lose their duplicate file
  (`close: 1` in handover.json): Sony's Venom, Morbius and Kraven and the Bloodpack leave the Raft, The Spectacular Spider-Man's Black Cat
  leaves the Compound. Nine whose villain side is a persona inside one show or film keep both files, the Raft file being that persona's
  own record, linked by Also on file (Fitz as the Doctor, Lash, both Jeans' Phoenix, Gambit as Death, Madelyne as the Goblin Queen,
  Mayhem, the Lizard, the Stomper pilot). The Runaways parents keep their own files beside the PRIDE group file (a group's record, like
  HYDRA's). Settled: don't reopen.
- **The owner's stopping rule (November 2026):** a review pass acts only on factual errors with evidence; wording preferences and
  "either episode works" are dropped, not reported. When a pass finds only those, the material is done: no more passes unless new
  content is added.

- **The owner's answers round (4 November 2026, on the working branch, waiting on "push").** Everything checked twice before applying.
  - Groups: all 1,503 people swept under the rulings (30 chunks), every proposal second-checked: 255 files changed, 13 rejected
    (`TEAM_AUDIT2`; records in the scratchpad's `aud/people/job` and `jv`). A finished school is left like dropping out.
  - Cover names (51): 21 files staged (Spectacular Spider-Man's Goblin, Agnes, Sylvie, the Power Broker, Rama-Tut and the rest), with
    their kind lines, groups, aliases and the "Also on file" link (`coverOn`) staged to the reveal too. The Network follows every
    file's staged names. Madelyne Pryor left out (an impostor case; question 57).
  - Files: the combined files split (25, 42), Venom as the symbiote (26), one Sabretooth file (27), Logan's world (Earth-17315: its own
    Logan and Charles files and map, 30), the changed timeline's Logan and Sentinels (35), Ralph Bohner (36, his name from WandaVision
    #9), Robin Hinton (33), Jon Jon, the cloaked stranger, four new places (39), all in `answers_fix.json`; the Network's connections
    follow (`retarget.json`). The 1994 Electro and Fury tie dropped (34). Marvel's B numbers (28) and Earth-6799 (29).
  - New questions for the owner: 52 to 59 on the report page.

## The third October 2026 round, all on main (newest last)

- Battery: the Watcher's eyes blink one blink at a time instead of one looping animation, and the dock drops its blur (idle redraws fell
  from 10 to 15 a second to under 3).
- The sling ring lands only in the Atlas again, every realm and submap, never the Incursions.
- Damage Control's replays open files only in indexes you've found (`ixFile`).
- A holder's list in the Collection carries their own file; holders go by their files' names; Bennie (Item 47); Aida; a variant goes by
  the main universe's name (Ronan the Accuser, Wenwu); Nova Prime Irani Rael in both universes.
- A holder's list is the tapped person's alone (the Spider-Verse's Spider-Man had mixed eight of them).
- The Compound in the dark: dark ID-badge rows, status as an edge stripe, team on the right, about eight people a screen (owner: "too
  white and bright and wasted space").
- The Network is its own file on main (`network.html`), loaded when opened; the launch page is back to 3.65 MB from 5.7 MB, the
  likely cause of the Android app showing its no-network page on every cold start. The 28 reviewed off-screen connections are in.

## The second October 2026 round, all on main (newest last)

- Search within the tab; the Defenders in two Parts; pills let taps through; the Atlas reaches the pole; a box's list waits for its
  first line.
- Insignia: The Avengers opens its heroes' own. Overlays pin the page; every index file names its universe.
- Names and aliases for everyone in the Raft and the Compound; ranks back in titles with ranked forms as aliases; the Incursions box
  quote.
- The S.H.I.E.L.D. Level 7 keycard; Fury's egg renamed "They were in his jacket"; Atlas sector codes.
- Damage Control: 234 incident reports in every universe (Morbius, Madame Web and Kraven included), hi-vis green, archives in order
  (Compound, Raft, Damage Control, Collection); back returns to the file you came from; every index opens with its place.
- Captain America's insignia also unlocks with The Avengers. The writing passes: 376 Collection steps and 812 Raft and Compound steps
  rewritten to read naturally with the same facts.
- Coulson's blood on Fury's cards after The Avengers; Level 7's pill waits for the files to close; the Space Stone in the Tesseract's
  case; the hints pass (every egg and stone hint in one voice, checked against the code).
- The Battle of Titan's report; the stones' cases read Destroyed; every file by the name the story mostly calls them (Real name rows);
  Captain Carter by that name.
- Tactical replays in seven battle reports; Fury's box gestures (cards down, last page up).
- The Darkhold and the Sokovia Accords on their titles, the sling ring anywhere, the Watcher's fifteen realities, the Aether cut (`b846e30`).

## The first October 2026 round, all on main

- **The lore audit** (`51a7b95`): 705 findings with sources over every file, log and both timeline orders, each re-checked. Chapters 3
  to 6 tell one story each. The One-Shot comes after Agent Carter S2. Completed once ever.
- **X-Men '97 and I Am Groot** (`ccb1a6c`): seasons in release order only.
- **Episode sheet** (`1467b4e`, `70922d7`): the episodes link follows its checkmark; no blink.
- **No XP line or level-up pill** (`ec0ec2d`); S.H.I.E.L.D. agents wear the S.H.I.E.L.D. eagle.
- **The medium findings** (`9c93021`, `9e714fe`): 337 re-verified, 265 applied, 48 owner calls. Three act missions. Periods from what
  you've watched.
- **Second sweep** (`9411afd`): 226 changes to stale descriptions, teams and names; seasons shown with the title; AoS S6 and S7 as two
  titles.
- **Nick Fury and S.H.I.E.L.D.** (`78059ce`): two character boxes, with Fury's own insignia, quotes, logs and Paths lines.
- **Team files and Area 55** (`b147d16`): 36 Compound team files removed under the team-file rule.
- **Raft factions** (`58a12e4`), **Raft team files and hero links** (`2f9a9ce`), **factions completeness sweep** (`c2a98be`): every
  organization anyone served, on villain and hero files, current lit and past Former, links both ways, 37 Raft team files folded in,
  24 organizations' own files made group files. Nick Fury's box got its own look.
- **Weapon X only where it is on screen** (`550e553`); **Captain America's box without Agent Carter** (`ed73d74`).
- **Re-check, Sort, scroll** (`310650e`): the independent re-check's corrections, the Sort switch, indexes opening at the top.
- **Last consistency fixes** (`6bfecfc`): Raimi's Otto never worked for Oscorp, Vision's hero file notes S.W.O.R.D., Heather Glenn
  leaves Fisk's administration when Fisk falls.
- **Maria Hill** (`b1f7739`): her Agents of S.H.I.E.L.D. seasons and Soren posing as her in Far From Home.
- **The Sacred Timeline tab** (`5c1ca98`), and **tab names and the Incursions hold** (`e74de76`): the indexes' first tab renamed; Extra
  tabs named like the timeline's; holding the Incursions line marks them all.
- **The appearance sweep** (`ed4dec1`), with First and Last seen by release order and the Void's Juggernaut merged:
  - All 2,132 files were checked against their subjects' on-screen appearances, in 32 chunks, each re-checked by a separate agent.
  - Steps went from 4,782 to 5,421 across 490 files, and 297 steps were given their seasons.
  - 66 flagged existing steps were settled against sources.
  - Captain America and the Red Skull (1990s cartoons) were merged into one file each.
  - The step caps came out of the format briefs.

## Earlier rounds, all on main

- Chapter names revealed by watching. The Sacred Timeline and Multiverse pills come from the timeline only.
- Specimens in the Collection. Fact-check passes over the Collection, specimens and organizations, and a chain-of-custody pass.
- Agent Carter in story order. AoS and Agent Carter folded into the Chapters, with save migration.
- Weighted clearance levels. Stones on the amber line. The ABC shows' files on the MCU tab, with the five duplicates merged.

## The egg redraft (14 November 2026)
- The effect kit: 17 effects that only use the file itself (Rewrite, Recolor, Knock, Fade, Stamp, Counter, Glitch, Slash, Assemble, Freeze, Glow, Stitch, Shrink/Grow, Split, Rewind, Dust, Warp), mocked on Drax's Compound file as an MP4. The kit's code is in the session scratchpad (fx/fxkit.js), not in index.html yet.
- The redrafted list (86 eggs, each tagged with its effect) is on the egg plan page, https://claude.ai/artifact/MBUUmqKYw5ZLeSrAsqhNHj (db collection `picks`, ids r0 to r85). Waiting on the owner's keep/cut/change; nothing is built until they've picked.
- Owner's verdict on the redraft (14 November 2026): most are terrible, or repeat a character or moment the app already has (Loki has several eggs; the Eye of Agamotto is in the Atlas; Wolverine is in the FoX-Men; Pym Particles is a weaker Quantum Realm). Kept: Drax (the whole file fades out completely, a touch brings him back) and Pepper (Extremis burns inside every item of her file, lingers, then cools item by item). Both mocked as an MP4 (scratchpad fx/fx2.js), not built yet. Rule from this: an egg can't repeat a character or moment that's already an egg or a feature somewhere else.
- The Watcher's egg (shatter): its box's pieces now go in while it cracks (put in at the break, a phone drew the other reality for a frame first: the blink), and sideways the copies take the sideways box layout (they didn't, so the box jumped and broke apart wrong). In the test build, not on main.
- Built (14 November 2026, owner's "push the 3 things"): Drax's egg "Invisible" (after Infinity War, leave his Compound file untouched 7 s and the whole file fades to nothing, which records it; the first touch brings it back and isn't passed through as a tap) and Pepper's "Extremis" (after Iron Man 3, hold her name or mark in her file: every item catches at once, red heat inside each with a crisp burning edge, never near off, throbbing bright to brighter and hotter for 9 s, then dies in 2.5 s; no scrolling). Agent File eggs 66 and 67 (5 pages). Pepper took six rounds: amber one-by-one read as comforting; veins, flashing red ("warning lights in a hangar"), lava-lamp hot spots, convulsions, and creeping fingers were all rejected. What stuck: the first design, redder, faster pulse, harsher edges, all at once, always on and growing. Test ct69.
- The Watcher's egg, again (owner: "still blinks but now the backdrop disappears as the animation starts"): the box's copy (pinCopy) had only the titles, none of what's behind them (the band, the watermark, the Watcher's rays and light), so whenever the copy took over, the backdrop vanished: at the break before (likely the blink), as the cracks start after the fix. panelBack() now copies the backdrop too, anything moving in it at the same point of its motion. On main.
- Three new eggs mocked (MP4 only, scratchpad fx/fx3.js), waiting on the owner: T'Challa (tap his name, the suit absorbs five hits, purple charge, then a shockwave knocks the file back; after Black Panther), Mysterio (hold his name, the file is shown as a projection, outlines on a grid, then pulls back together; after Far From Home), the arc reactor (hold its case, its light beats like a heart, slows and goes out, then comes back; after Endgame).
- The egg plan, redone (14 November 2026, owner: "We are gonna stop now because I told you my path forward was the main ones get one ... get an understanding of everything already done and my previous notes and redo the egg idea list"). On the egg plan page (picks collection, ids p0 to p49). Main characters = the people each Story character box is built around (PROFILE_PEOPLE). Their box eggs move into their files (22, the shield to the shield's file; team eggs stay on team boxes); main villains and signature objects get one only where nothing covers them already (the six stones, the Atlas, rows, logs, the Network and Comms all count as covering); 14 new ideas (the dance for Steve and Peggy, Hela, Killmonger, Fisk, Kilgrave, Agatha, Namor, Gorr, Mjolnir for Steve, and five hidden: Groot, Ned, Rocket, Howard, Selvig). Lesson: check the stones and every other hidden interaction before calling a character uncovered (T'Challa's Power Stone and Natasha's Soul Stone were missed), and never pitch anything off the owner's plan.
- The egg plan, villains and objects redone the same day (owner: that plan "doesn't follow my original plan which was every main"): every main villain of a film or show gets a Raft egg (20 new; covered: Thanos, Ultron, Zemo, Loki and He Who Remains, Dormammu, Arishem, Valentina, Gravik, Harrow, Wenwu; no idea yet: Mysterio, Vulture, Malekith, Abomination, Kang, Dar-Benn, Galactus), the main objects five new (Mjolnir, Stormbreaker, the Orb, Iron Man's armor, Spider-Man's suits) plus the shield moved. Ratios on the MCU tab if all kept: Compound 1 in 23, Raft 1 in 24, Collection 1 in 46; offered: object-led eggs (Thwip, Never misses, Quantum Realm, Ten rings, Awesome Mix, the Power Stone) to the object's file, making the Collection 1 in 25.
- 100 eggs (owner: "In total there should be a fun ideal number like 100"): the plan's 33 new (two objects added: the Nano Gauntlet, "I am Iron Man"; Kamala's bangle, "Entangled") on the 67 there, and Awesome Mix moves to the tape's file (owner: it fits the Collection; the eggs where you play as the character, Thwip, Never misses and the rest, stay with the character). The rundown, every egg's page now and planned: https://claude.ai/artifact/ALzzjYME7rCCCLCuiRkPR8 (Story 41 to 19, Atlas 14, Compound 2 to 26, Raft 0 to 21, Collection 0 to 9, logs 4, Network 1 to 2, Comms 2, Paths 1, Agent File 1, anywhere 1, Damage Control 0). Next, asked for: the Agent File reorganized to be more engaging than one long list of pages (owner: "by pages or types or something"), to be mocked up, not described.
- Eight of October's cut Collection pieces come back (owner, 14 November 2026: "Aether, Billy clubs, widows bite, terrigen, reset charges, gambit cards, arc reactor, surfer board all sound good"), each as it was built then (in git: dceb60d's `CX_LIVE` and EGGS rows); not the Rolex, Star-Lord's mask, the broomsticks, Coulson's cards, Mysterio's drones or the Eye. That makes 108 on the plan, 8 over the owner's 100; the Collection 17 eggs (1 file in 19 on the MCU tab). Both pages updated.
- The rundown and the egg plan are one page now (owner: "Egg rundown and egg plan should be a single Egg Plan artifact"): https://claude.ai/artifact/MBUUmqKYw5ZLeSrAsqhNHj. All 108, grouped by the page each would live on, with where it lives now; keep/cut/change on the 63 that move, are new or come back (picks in `picks`, ids `e-<egg>-<file>`); the by-page chart, the indexes answer, and the main ones with no egg of their own at the end. Generator: scratchpad merged.py (from rundown.json and plan3_data.py). The separate rundown page (ALzzjYME7rCCCLCuiRkPR8) is superseded.
- Now on main, see "field reports" at the top. Idea for later, not started (owner, 14 November 2026, "maybe not just an idea"): a summary card per title, opened by tapping the title's name, in the style of the rating pop-up (name, runtime, summary, characters); the tick box alone would check it off. To weigh when it comes up: tapping anywhere on a row has always checked it off, so this changes what people's thumbs already do; the box becomes a small target on a phone; the title holds that run eggs (Age of Ultron, WandaVision and the rest) must stay holds, not taps. Mock it before deciding.
- The title card, mocked (MP4 only, scratchpad fx/tcard.js; owner asked to see it and how to solve the habit): in a box, the tick box checks a title off and the name opens a card in the rating sheet's style (chapter, when, Mark watched / Rate it, what happens from the Atlas's lines for that title, who's in it from the files). Habit: the first name-tap shows a one-time tip under the row and rings the box, then opens the card; the card's first button is Mark watched, so a habit tap is one more tap away. Runtime and a written summary aren't in the app's data; they'd need a sourced data set.
- **Next big thing after the eggs (owner, 14 November 2026): files as S.H.I.E.L.D. would keep them**, "all encompassing like it would if this were in universe". Mocked (MP4, scratchpad fx/fileplus.js) on Wanda, Mjolnir and Peter Parker. People: Index classification, Abilities (cards with the title each shows in), Known weaknesses, Registrations (the Sokovia Accords, the Blip, Identity, each a run of stages with their titles), Equipment on file, Incident reports, Last known location. Objects: Classification, Enchantment (Mjolnir's inscription), Properties, Worthy on file, Containment, Incident reports, Last known location. Equipment, incidents and location come from the app's own data (match holders by full name or a set alias list, never a first name: "Peter" pulled in Peter Quill's things; the last place in the record can be stale, Wanda's was Westview, so a written one wins). The rest is written per file and needs the usual fact check; scope to the main files first.
- The S.H.I.E.L.D. files, take 2 (owner: "Not every line item needs to be a separate box, that's not how files usually work"; identity "should go in the main name box"; "Not everything needs a sub line like abilities"; "grief isn't a weakness ... kryptonite to Superman or ways these characters have actually been defeated before because a weakness was exploited"): headers with plain items under them; Index and Identity are lines in the ID card; abilities one plain line; Registrations label and value rows; Incident reports and Last known location plain lists; an object's Classification is one more tile beside first seen and held by. Known weaknesses only where one was used against them (Wanda: the Raft's shock collar and straitjacket, Civil War; Peter: Mysterio's illusions, Far From Home); a file with none has no section.
- The S.H.I.E.L.D. files, take 3 (owner: no film names on everything; weaknesses cut ("too reductive"); the ID card's label-left/answer-right lines waste space and weren't built with a plan, aliases belong in it, the path should leave the card as one left-to-right line, the universe in the middle is weird; incident reports by report number, not film; "Worthy on file" and "Hands it has passed through" are the same thing; the Collection's boxes at the top aren't liked; "The three indexes are formatted very differently ... they should be distinct in feel and theme but ... part of the same app"). Mocked (MP4, scratchpad fx/fileplus3.js `ufBuild`) on Wanda, Hela and Mjolnir: one layout, each index its own colour (Compound blue, Raft red, Collection gold). The ID card: index label and file number with the status; the mark, name and description; the facts as a tight two-column grid, label above value (Aliases, Index, Identity, Universe; an object's Kind, Held by, Classification, Universe). Under it the path, one line, first seen to last seen with the count in the middle; Path and Character log links. Then the same section order everywhere: Abilities (or Properties), Teams/Factions, Registrations, Opposed by, Connections, Items on file, Incident reports (case number and name), Last known location, the record. Objects: "Who's held it" is the one list (holders and the worthy together).
- Take 3, fixed (owner: insignia small and off; Path and Character log badly placed; Index "should be like from a list of predefined terms, enhanced, mutant, super soldier etc."; the Sokovia Accords signed or not, the Blip blipped or not, "None of that step then step"; incident reports linked?): the file's own insignia at full size ringed in the index colour; the path's title count is the link to Paths; Character log is a fact in the ID card; Index one term from a fixed list (to settle: Human, Enhanced, Super soldier, Mutant, Inhuman, Android, Asgardian, Alien, Sorcerer, ...; Wanda is Enhanced, the word Age of Ultron uses for the twins); Registrations a yes or no (Sokovia Accords: Signed / Not signed; The Blip: Blipped / Not blipped); incident reports open their Damage Control report, items on file open their Collection file.
- Incident reports: the list is dropped (owner agreed: the record already shows each case under its entry, beside At and Held). The ID card has "Incident reports · N ›" as a fact; it opens Damage Control grouped by who's involved, on that person's group. Items on file and Last known location stay (a kit list and "where are they now" at a glance). A path seen once still has a circle at both ends.
- **Built (test build v226, not on main): the files as S.H.I.E.L.D. would keep them** (owner: "Build the whole thing but I swear if I find easily findable mistakes"). One layout for the Compound, the Raft and the Collection (`ufHead`, `ufPath`, `ufPersonFacts`, `ufObjFacts` in index.html), each in its own colour: the ID card (index, file number, status; mark, name, description; facts in a grid, label over value: Aliases, Real name, Index, Identity, Threat, Universe, Incident reports (a count that opens Damage Control on that file's reports alone, `dcOnlyF`), Character log; an object's Kind, Held by, Origin, Universe, Incident reports, your Accords signature), the path line (first and last seen, a circle at each end, the count is the link to Paths; a show's seasons count as titles), then the same sections everywhere: Abilities or Properties, Teams/Factions, Registrations (Sokovia Accords, the Blip), Opposed by, Also on file, Connections, Items on file (what the record already shows held, `recHeld`), Last known location (only from the person's latest title across both their files, else none), the record. Objects: Properties (an on-screen inscription, then what it does), Who's held it (the record's holders plus `alsoHeld`), Containment. The Tesseract's case is the card's mark (`.uf-mark[data-live]`).
- The researched fields: `mockup-data/filex.json` (201 main files: 105 Compound, 41 Raft, 55 Collection; a person in both indexes has one entry, the Raft file reads it through `rf`), filled into `const FILEX = /*FILEX*/{}` by devbuild. Four researchers wrote it to SPEC.md (scratchpad research/: the fixed Index list, Identity only for codenames, Accords only for those it was put to, Blip only where the titles say), with web checks on every 2025-26 title; my review and an independent fact-check (15 findings, all applied: Valentina's gala is in D.C., the Orb's 2014 holders, Awesome Mix has '60s songs, the Quantum Band, Peter's organic webbing in Brand New Day, abilities that were jobs or events) came after. Notes and confidence per entry: `filex_notes.json`. Blank wherever the titles don't settle it. ct70.
- Record slips the research flagged (not changed, for the owner): Sitwell's AoS steps (the academy flashback is 5x15, the Hub is 1x07); Karli's "In episode 3" step; Tommy's capture (episode 1 or 2 of VisionQuest); the Orb's Endgame 2014 step has holder Nobody though Rhodey and Nebula take it; empty holders on Spider-Man's suits (Endgame) and the skull vest (Punisher S1); the Iron Spider's No Way Home holder; Brand New Day's Jean Grey/Hulk step may be too strong.
- The other universes' files, researched (owner: "yes extend the research to the other universes i want it fully built"): 270 more entries in `filex.json` (now 470) for the main files of FoX-Men, Spider-Verse, Pruned and Beyond: every lead, everyone in three or more titles, villains in two or more, objects in two or more, and each film's or show's main villain even if they're in one title (Strange Supreme, Killmonger, Infinity Ultron, Deacon Frost, Nomak, Drake, Galactus, Kingpin and Bullseye 2003, Sebastian Shaw, Trask, Vuk, Knull, Carlton Drake, Ezekiel Sims...). Nine researchers to SPEC.md plus SPEC_X.md (scratchpad research/: ground each field in that file's own titles, never the MCU version; Accords always blank; Blip blank unless that version's titles show the Snap; Mutant for the X-Men and anyone their titles call one; a symbiote's host is Enhanced, a god of the symbiotes a Cosmic being; one new Index term, **Vampire**, for Blade, Frost, Nomak and Drake, while Morbius, made by an experiment, is Enhanced). My review (abilities that were jobs, items or events cut; origins to one phrase; containment only where an organization locked it away; who's held it only real holders), then three independent fact-checks (44 findings; taken: Wolverine, both Logans, older Magneto and Mystique Public; Kraven's healing was Calypso's potion; Yukio's electricity; Mojo's portals were Spiral's; the Staff of One was stolen from a vault; the ASM suit's lenses; Pumpkin bombs, Cerebro, the Fistigons and Blade's sword gained holders. Declined: powers only a fan wiki names, padding one-ability files to two, operating counted as holding). A Raft villain and a Collection object that share an id (the X-Men '97 Sentinels) share one entry. Every one of the 2938 files still renders. Build steps: scratchpad research/x_merge.py (with x_over.py, my overrides) writes x_merged.json; the notes went into `filex_notes.json`.
- **The Network's loners stand by their people (owner, 16 November 2026: the single bubbles between crews "should be reserved to people that are somewhat connected to the groups around them ... right now it feels random").** First try pulled the crews toward who they're tied to with each crew's loners round it: owner: "Horrible. You seperated everything. There's so much empty space when you zoom in" (the room grew 44 to 47-55 bubbles across, the crews drifted apart). Reverted. What stands: the room packs exactly as before; afterwards the loners only trade single spots (hub-src.html, after `P.place` in `applyCut`): each loner tied to a crew takes the free spot nearest that crew, the closest pairs first, and only where all of them, name included, fits with the usual gap (`Q.fits`, so no label crowds another; 0 overlaps in every tab); those tied to no crew fill what's left; one who fits no spot takes the next free one out. Loners beside a crew they're tied to: 18 of 387 before, 63 after (capped by how many single spots each crew has beside it). Don't move crews for it. Measuring scripts: scratchpad fx/netlook.js, netsize.js, netover.js, netshot.js, netzoom.js.
- The Atlas's "Beyond" tab is "Dimensions" (owner, 16 November 2026: "Atlas beyond isnt beyond the mcu is beyond the plane of reality. Maybe another word should be used"; picked Dimensions): only the label; the view's id stays "beyond", and three egg answers say "in the Atlas Dimensions".
- **The universes' order, everywhere it applies (owner, 16 November 2026: "In network why was beyond moved out of order? The app should also be ordered when applicable: Sacred, beyond, spiderverse, foxxmen, pruned, incursions").** Checked every list: Story's chapters and Characters' Extras, the Log, the Agent File, the Compound, Raft, Collection and Damage Control tabs (`RF_UNI`) and the Atlas's tabs (Earth, Cosmos, Beyond, Multiverse, Incursions) were already in order. Out of order and fixed: the Network's tabs (`UNIS` in hub-src.html had Beyond after FoX-Men since the Network was first built, `c10a4e1`; it was never moved), and the Atlas's Multiverse list (What If...? realities last, and one "Other universes" heading whose worlds sort A to Z, so Deadpool's Earth-10005 led): now What If...? realities, then Beyond (Earth-16828, Earth-19859), Spider-Verse, FoX-Men and Pruned, each its own heading (a heading shows only once one of its worlds is charted). The Sacred Timeline page's lane labels follow the story (FoX-Men branches first): a timeline, not a list.
- The owner's "3-8 go" (16 November 2026). (3) The structural record slips: animated Jean's episode 43 step (it told episode 29's bonding; now "on the Moon, the Phoenix leaves Jean, and she survives"), animated Gambit's season 2 step (now only his return; his Raft file Death tells the rest), the Earth-65 Lizard's ITSV step (no lizard: he dies in Gwen's arms), animated Beast's episode 14 (he repairs the time bands and Magneto sends the team home, laughingplace S2E4 recap; nothing about building a device from the Ship), all in STEP_AUDIT2; the Ship's missing step (in 3000 B.C. Apocalypse sends it against the city and Magneto destroys it) added in answers_fix "C" (nothing after its first step is keyed by place). Kept: fox-logan-17315 (the owner's "Keep Logan"), the live-action Jean twins (the handover already shows each side once), Earth-17315 Charles (his original file has no Logan step). (4) VisionQuest episode 8's transcript: still none readable (foreverdreaming loads by script). (5) STEP_AUDIT2's stale F.R.I.D.A.Y. entry removed. (6 to 8) were already done (the Network's seventh 600 at 1.5%, parts 6 to 9's 600 and a full content check on 5 November); a fresh full content check (`audit2/content_full_1116.json`): 0 failures in 1,356 states and 18,425 texts; new leads: Vision's Madripoor step (see below), Vanessa Fisk (another universe's Vanessa: fine), Ultron Captive in VisionQuest and Wanda waking under Wundagore (both right).
- **Found doing it: STEP_AUDIT was undoing VisionQuest for Vision and Tommy.** The audit's runtime copies of their records (written before the finale) replaced the 11 November update when the app started: Vision kept 3 of his 8 VisionQuest steps, Tommy 3 of 10, with the old steps' tags off by episodes (Vision's Madripoor step showed at episode 4). Both STEP_AUDIT entries removed (their earlier steps, places and cases were identical to the build's), Tommy's three STEP_AUDIT2 fixes of the stale text with them, and Vision's two STEP_AUDIT2 place entries pointed at the full record's Edinburgh and Madripoor steps. Checked: no other STEP_AUDIT file keeps fewer steps for any title than the build. Lesson: a runtime copy of a whole record freezes it; anything updated later at build time is lost under it.
- "In episode N," is never shown: `stepTxt` strips it and capitalises what's left, and the episode shows as its own label. It stays in the data because the episode label, the episode-by-episode unlocking (`atlSeenStep`), the order (`seenRk`), the Held line (`heldKey`) and `tmLast` read the number from it. The case of the word after it matters to nothing, so the pass that lowercased it was removed (owner, 16 November 2026: "I thought in episode x was hidden text", "Why even keep it in?").
- Speed (owner, 16 November 2026: "The indexes take like an extra beat to open is it because they're bloated?"; "Same slowdown happens going to scared timeline tab in network"). Not bloat: repeated work. `hoPair` (a file's Compound/Raft handover) was worked out again for every list row, each Raft file searching all of the Compound for its twin; it's worked out once per file now (`HO_MEMO`, cleared once the handovers are on the files). At 4x CPU: the Compound opens in 0.6 s (was 1.9), back to its list 0.2 s (was 1.5), the Raft 0.3 s (was 1.3). The Network re-packed a tab's whole room on every visit (`place`, about 1.5 s for the Sacred Timeline at full speed); a tab now reuses its room while its crews are the same (`LAY` in hub-src.html, keyed by who's in which crew): 0.3 s at 4x (was 7 to 8). Tried and reverted: `content-visibility:auto` on the list rows (another 0.15 s) moved you off your row coming back to a list. Measure with scratchpad fx/perf3.js (indexes) and fx/perfnet.js (Network tabs).
- A file's Network preview (owner, 16 November 2026: "Christine palmer in beyond mcu tab network preview has no lines or preview why?"): `netPreview` only counted people in the tab the Network last showed, so with it left on the Sacred Timeline every Beyond file's preview was empty, and the other way round. It now works a person's ties out from what's watched, whatever the tab. ct73.
- VisionQuest's episode names 5 to 8 (owner: "Visionquest episode names have not been updated"): `episodes_verified.json` (read after `episodes_a.json`) still had them blank from before they aired; filled in (Firewall, Deadlock, Immolation, Forever). Everything else from VisionQuest was updated through episode 8 on 11 November; episode 8's transcript check is still open (none reachable).
- The Agent File's Classified by sector (owner, 16 November 2026: "Ohhh thats a very very cool idea yea. Dont like the list i want a pop up over the screen"; "what is lead thats a hint before the hint"; "No i like the full sized pop up for consistency. Push"). The five pages of egg cards are gone: a tile for each part of the datapad that has eggs (`EGG_SECS`: the Compound, the Raft, the Collection, Story, Atlas, Character logs, Network & Comms, Elsewhere; a sector with no eggs yet doesn't show), each in its own colour with its count, a tick per egg and a CLEARED stamp; the header says eggs recovered and sectors cleared. `EGG_AT` gives every egg its sector and the place a found egg says it was found ("The Iron Man box", "Drax's file"): an egg that moves (the egg plan) changes its sector there; ct72 fails if an egg has none. A tile opens `afSecOpen`, a full-size pop-up over everything but the confirmation and notifications (z 86/87; the dock is 75, `ask` 88), grown out of its tile: found eggs (Recovered, name, place), then the rest as [ Classified ], no lead; ten taps give the hint and twenty the answer as before (`achTap`, shared with the page). Back, the ✕ or a tap outside closes it (its own history step, `afsec`); closing the Agent File takes it along; a notification opens the egg's sector glowing on it (`fileAt`). Mockups: scratchpad agent-file-sectors.mp4 (the inline list, turned down) and agent-file-sectors-2.mp4.
- Spoiler-free files (owner: "Sokovia and blip line item are hidden until their movies right", then "As well as items, incidents etc right everything should be spoiler free"). Items on file, incident reports, last known location, the path, aliases, real name, threat class, kind and the record's holders already count only what you've reached. The researched fields didn't: they showed their latest state from the start. Now every value in `filex.json` is a stage, `[value, title]`, shown only once `atlSeenT(title)` (`fxList`/`fxOne`): Index, Identity and Origin show the latest open stage (Peter: Secret, Exposed at Far From Home, Forgotten at No Way Home; Wanda: Enhanced, then Witch at WandaVision; Bucky, Monica, Trish, Ross, Pepper-free of Extremis, Quill, Shuri, Darren Cross, Harry, Carnage, the Spot change too); Abilities, Properties, Containment and Who's held it list every open stage, in order. The Accords show once Civil War is watched; the Blip once you've reached the person in Infinity War or later. A show filed as one title across seasons (Agents of S.H.I.E.L.D., What If...?, X-Men '97, I Am Groot) opens only once every season is watched, so a late-season value can come late but never early. Nine taggers (scratchpad stage/BRIEF.md), my overrides (stage/st_over.py: Blade's and Elektra's basics at their first films, Human at a person's earliest-released title, Pepper's cure, Thor's Mjolnir split from Stormbreaker, Cerebro's X2 copy, Blade's sword holders, Jack and the ASM mask), merged by stage/st_merge.py, which checks every title is one of the file's own and every current value survives. ct70: everything staged by a known title, Wanda before WandaVision, Mjolnir without Steve before Endgame, the Accords before Civil War.
- The record slips, fixed (owner: "If they're mistakes then what do you think"): two checkers went through the 40 flagged slips against episode guides and recaps (scratchpad slips/: BRIEF.md, out_1.json, out_2.json). 36 fixes are in `STEP_AUDIT2` (index.html; it now also takes a `holder`), matched by text after the episode tags, one step for one so nothing moves (places, episode tags, handover and Network cards are keyed by position). A step's leading "In episode N," is what opens it, so a step covering two episodes leads with the later one and names the earlier inside. Fixed: Sitwell's Hub (episode 7); Karli's one GRC raid; Tommy's VisionQuest steps (1, 4, 6, with what happened between); Spider-Man's suits' Endgame holder (Peter Parker) and the skull vest's (Nobody); Jean Grey possesses Banner (Brand New Day); the Daredevil and the Punisher named among Cassandra's dead (no speaker); XTAS Beast released through Kelly, still a senator; '97 Apocalypse raised Gambit in episode 16; War found in Rio; Deathbird's Cortez rescue is episode 49; What If Killmonger's takeover is episode 6; zombie Cap's typo; zombie Shang-Chi bitten in Paris in episode 4; Captain Carter's serum (episode 1) and Steve's death destroying the Red Room (episode 14); the Silver Surfer's ending told once (on his Compound file; the Galactus case followed it in CASE_AUDIT); Earth-67 (Miguel, the watches); YFNSM Otto jailed in episode 8; the 1967 Rhino caught under the zoo in episode 8; SSM Doc Ock's accident in episode 8; SSM Venom's cement in episode 13; 1994 Venom's 37/38/50 steps (its Dormammu case re-pointed); the Spot as Johnathon; Nomak holds Blade's sword; Hannibal King's inhaler. Kept after checking: the Orb's Nobody (the Time Heist pattern), the Iron Spider's holder, X-23 kills Juggernaut, Death brainwashes Nightcrawler, Candra unnamed in 1993, the Phoenix destroying Scott's glasses, the claws' burial, Infinity Ultron (the season 3 Ultron is another variant), the Gentleman, Blade's glaive. Havok stays Deceased (implied, clearly meant).
- Record slips left for the owner (structural: they remove steps or files, which moves every position-keyed reference, so they need re-keying per rule 27): (fox-logan-17315: settled 28 December 2026, all three Logans stay); fox-jean-grey's Last Stand step and fox-phoenix's Days of Future Past step repeat each other; fox-anim-jean-grey's episode 43 step repeats its twin fox-anim-phoenix; the Ship's missing step (Magneto destroys it in 3000 B.C., '97 season 2); fox-anim-gambit's season 2 Horseman step repeats fox-anim-gambit-death; maybe fox-charles-xavier-17315 like Logan; XTAS Beast's episode 14 "builds a time device" (a recap says Magneto sends him home); the Earth-65 Lizard's ITSV step says he "becomes a lizard creature" (ITSV only hints). Also an old warning: STEP_AUDIT2's F.R.I.D.A.Y. entry ("In episode 3, F.R.I.D.A.Y. lives in Vision's mind...") matches no step.
- Still blank on purpose: the original-trilogy Cyclops, Storm and Iceman's Identity (their younger selves are Public; nothing settles the older ones); Deadpool's Identity; Index for Omega Red, Silver Samurai, Candra, Bella Donna, Spiral, Kirigi, the 1967 Rhino and the Zombie Avengers.
- Record slips in the other universes the research flagged (not changed, for the owner): fox-logan-17315 duplicates fox-wolverine's last two steps; fox-jean-grey repeats the Last Stand death and DoFP return (twin merge); Havok's death in Apocalypse is implied, not shown; X-23 killing Juggernaut in Deadpool & Wolverine rests on one weak source; Gambit naming Daredevil and the Punisher among the dead in Deadpool & Wolverine is unconfirmed (so Thomas Jane's Frank as Deceased is an inference); XTAS Jean's episode 43 step repeats episode 29; XTAS Gambit's ep 18 "brainwashes Nightcrawler" (recaps: his New Orleans family); XTAS Beast's ep 13 "Kelly is elected and pardons Beast" (Kelly was still a senator); '97 Apocalypse raises Gambit in ep 16 not 18; War found via Emma Frost, "through Caliban" unconfirmed; Candra never named in XTAS ep 19; Deathbird's XTAS appearances are silent, the Cortez rescue unconfirmed; the Ship's destruction by Magneto ('97 S2 E4) is missing; What If Killmonger's takeover is episode 6 not 9; Infinity Ultron may lack a season 3 step; zombie Captain America's "In episode 1, A zombified" typo; zombie Shang-Chi is killed in Paris, not shown turning; Captain Carter's Red Room rescue is episode 14 not 18; the Silver Surfer's first step is the film's ending, out of order; Miguel's and the Spider-Society watches' "Earth-6799" is Earth-67 on screen; Otto's YFNSM arrest is ep 8 not 9; 1967 Rhino's ep 14 step mixes eps 8 and 14; SSM Doc Ock's lab accident is ep 8 not 11; SSM Venom's wet cement is probably ep 13 not 14; 1994 Venom has near-duplicate ep 38 steps with ep 50 out of order; the Spot is "Johnathon" in the name but "Jonathan" in his step; the ASM Gentleman's credited name Gustav Fiers could be an alias; Blade II's sword holder when Nomak kills himself is Nomak, not Blade; no source for the Phoenix destroying Scott's glasses in The Last Stand; the Blade: Trinity inhaler step and Blade killing Azazel with the glaive are unconfirmed.
- **Hela's ceiling, built (28 November 2026, the owner's "Great finalize lock it in", then "Build and push to main").** Designed
  over many rounds in the mockup https://claude.ai/artifact/3yxijBu7pkjg94hCQjqaG8 (its HTML is the reference; the egg plan's "hold her
  name" line for "The ceiling" is superseded). How it plays: after Thor: Ragnarok, pull Hela's Raft file down from its very top, as if to
  refresh it (the owner's earlier version, seen only in their video, worked this way and is in no branch or test build). The page slides
  down and uncovers Odin's ceiling, pinned to the top of the screen; a short pull is a peek and springs back. Pulled all the way and held,
  it cracks from the middle at a steady pace, then the plaster comes down along those cracks, and under it is the mural, which records
  the egg (`found("hela")`; Agent File "The ceiling", the Raft sector's first egg, `EGG_AT` "Hela's file"). Let go and the page springs
  back; the ceiling is painted over again for next time. Code: `helaCeil` in index.html (after Pepper's egg; the scene functions, the
  plaster engine, the pull on `#collPanel`: touch from scrollTop 0 holds the scroll back with a non-passive touchmove, a mouse press and
  drag does the same; another file, another index or closing ends it), CSS `.hc-sky` (fixed at the top, z 64 over the Collection panel's
  63; the page's `.maptop` and `#collView` move down by the pull). On a wide screen the scene is drawn smaller and centred, so a full
  pull (74% of its height) still shows the figures, its border's diamonds carried to the edges and its sides faded into the sky.
  The owner's rules from the rounds (keep them if it's touched):
  - Ceiling 1 is the owner's own drawing: Thor (Mjolnir raised), Odin (eyepatch, Gungnir, winged helmet) and Loki (horned helmet) on the
    Bifrost under a teal border with gold diamonds. The capes are narrow and square at the top and flare like a bell; the bodies are slim
    columns in front with a rounded top above the collar ("the cape is square as a cape should be but the bodies ... are rounded and
    body shaped"; not fat). Mjolnir is the app's own emblem (`EMBLEMS.mjolnir`), never a drawn hammer.
  - Ceiling 2 (the mural), same flat style and border: Hela and Odin, Odin without the eyepatch (as in the film's mural), Hela's arm
    raised the way Thor's is, holding Mjolnir; her crown is blades attached at a band, of different lengths (longest in the middle; not
    spiky hair, nothing falling round her shoulders); behind them an even semicircle of blades all the same length; the Einherjar below.
    No stray crack lines on it ("random strands": removed).
  - The cracks: one fixed pattern from the centre (spokes that split as they run out, rings joining them), the same every time, at a
    steady pace (never sped up to follow the finger). Each falling piece is exactly a shape the cracks drew; not too many (about 100),
    small and ragged, plaster not glass (no white glassy edges, no big triangles). They fall unevenly under gravity: from the middle
    outward but in clumps, some hanging on and dropping late, each tumbling. Not in rings or any order (the owner: "Thats not how things
    fall of a ceiling"). Light dust only (a heavy haze once built a beige blob over the mural).
  Test: ct74 (a peek springs back with nothing found; a full pull let go mid-break finds nothing; a full pull held uncovers the mural
  with no plaster left and records the egg; scrolled down, or on another Raft file, a pull does nothing; a real touch pull holds the
  scroll back and finds it). Checked frame by frame at 390 by 844 and sideways at 844 by 390; not yet on the owner's phone.

