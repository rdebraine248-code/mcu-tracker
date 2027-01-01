# Making a theme: the checklist

The owner, 29 December 2026: "Remember all these bugs and notes when we build the other themes so it can go quicker". Everything they found in Mystic Arts, and everything found while fixing it. Go down it before showing the next one.

## What a theme is
- **Not a coat of paint** ("It should be a new theme"), **and not another app** ("the structure of the app probably should stay the same"). The same pages, rows, tabs and gestures; every *material* is redrawn: page, box, dock, map, network, letters, icons, type, notifications, opening.
- **A place or a thing from the films**, not a colour. Look up references first, then show it from the real app.
- **Not too busy.** Nothing vanishes: everything leaves the way it came.

- **One object, said in one sentence, before anything is drawn** ("It doesnt know what it is. It feels very retro fitted"). Mystic Arts is a spell book: so Story is its contents page, the Log its written pages, the Atlas maps folded into it, the Network a diagram in ink, Comms letters left between pages, the Agent File the page inside the cover, the dock its ribbons. **Every page, and every tab of a page, has to be a part of that object.** If a page can't be, the idea isn't good enough.
- **Finish one page, show it, then do the rest.** Not every page half done.
- **As good as the normal app or it's cut** ("Unless ... we can delivery as good an experience with this theme as the normal one then we shoukd cut it"). Time both, same machine, 4x slowdown, worst frame, before showing.
- **Real ornament.** Public-domain engravings, scans and type from the right period; drawn-from-scratch flourishes look like clip art.
- **A box says who it is with the name covered up** ("I don't really know what most of these mean"). The thing they're known by, drawn as the theme would make it, and only what belongs in that theme: in Mystic Arts a spell, never a camera or a sweater (owner: "it's supposed to be like magic and spells"). An abstract pattern that needs explaining is redrawn.
- **The theme's own power, not just the object** ("pretty on the nose. It's a bow and arrow. It doesn't look really super magical"): in Mystic the bow is written in the air and the arrow is light.
- **Whole circles, and every mark inside its own** ("the bottom of the A bleeds out of the circle again"): size marks with the app's `EM_FIT` (spells4.js `fit`), centred by their middle, a triangle by its centroid. Draw them on a sheet with that sizing too.
- **Lightning belongs to Thor.** None on the Thunderbolts ("for the 1000th time"), none on Hulk, no cracks that read as lightning.
- **Asked to fix one thing, fix that thing** ("I don't know why you changed the whole design ... You just needed to fix it"). The design stays.

## Every theme has
1. **Its own opening.** "this goes for all future themes, the app opening animation needs to also be mystic." The very first start (the S.H.I.E.L.D. clearance) stays S.H.I.E.L.D.
2. **Its own dock**: icons, names, material. The page keeps its place.
3. **Its own words.** "mission complete, recruited, agent ID etc all those little words spread throughout need to get a mystic treatment too": whole lines only (`SAY`, `PAT`, `RANKS` in `skin.js`), so names, quotes and the record are never touched. Sweep every page and every notification for leftovers.
4. **Its own way of telling you something.** "The pills look loke pills and not spells being cast": a notification is a thing that happens in that world, not a box in its colours (`skin/spell.js`).
5. **Its own chapter marks**, line-drawn, from the chapter itself. No borrowed character emblem ("Why is infinity war using WandaVision emblem?"), no box round one ("it should be line drawn like the A"), nothing childish. **Character emblems never change.**
6. **Its own Atlas and Network**, whole rooms and not a tint.
7. **A dock picture for the switch** (`themes/docks/`, `switch.js`), and a ring of its own when you change to it.

## Where it breaks
- **Eggs that take the page apart** ("snap (create a black box around the dissapesing charafter boxes)"). They draw the page themselves with `sheetSkin`, `cssBg` and friends, which only know the app's flat colours. `skin/paint.js` replaces them with one that also draws pictures, border images, `::before` and `::after`; it is not tied to Mystic Arts, so load it in every theme.
- **Eggs that draw the Atlas again** ("Some eggs break the theme ullusioj like sokovia"): Sokovia, New York, Tiamut's hand, the expo draw the map in the hologram's blue. `skin/eggs.js` maps those colours to the theme's. The other Atlas eggs have colours of their own and stay.
- **Play every egg in the theme** (`HTML=<draft> node tools/rec.js SCENE`) and look for the datapad's blue and black, a black box, a flash of the old page.
- **The Network is its own page in a frame** ("network still looks blue and datapad like, the boxes for networks are transparent"): the theme has to go into it. Colours in `HUES`, `KC`, `CPAL`, `NOCREW`; `HUES.on` draws the discs; the card, tips and search need **solid** grounds. `skin/net.js` is the pattern.
- **Battleworld is its own thing, whatever the theme** ("So the opening is the same whatever theme you choose. The region oages are the same whatever theme youre on"): its opening, the world in the dark, the region pages with their own colors and lettering, its notifications. While `state.reign` is set the theme is off altogether (`turn` in `mystic/skin/skin.js`: the class comes off, and everything the theme changed in the app checks for it), and it's on again when Battleworld ends ("Will undoing battle world remember the theme im on?"): go in, open a region, reopen the app, end it, reopen, and look each time.
- **An opening doesn't start on the emblem** ("Do we need the shield logo?"): the phone shows it by itself while the app loads and fades it out over our first frame, so ours begins on the dark.
- **The Atlas must hold still** ("atlas os spazzy because of all the building and drawn elements"): nothing repainted in the middle of a gesture; what's drawn is fixed to the map and dealt once; **every place is a dot, in a color that suits the map, on every map of every theme, and nothing is drawn in place of the dot or beside it: no planets, homes or monuments** ("Color appropriate dots will do just fine"); a new place's own animation is the theme's and not the hologram's pulse (Mystic Arts: a quick zap comes down and leaves the dot; "Not too much to overload the machine"); time a pinch and a pan and look for a frame over 50 ms.
- **The title and the Infinity Stones' line** at the top of Story: other type is taller ("The Infinity stone color line and mcu title at the top of story was off"). Check at 360, 390 and 432 wide.
- **Hardcoded colours**: search the theme's screenshots for `#0A0E17` and its neighbours; the page behind a closing box, the strip under the dock, the space beyond a short page, the moment before the first paint.
- **The news strip** covers the foot of the page (`--tkh`): a card or a list has to clear it in the theme too.
- **Text on a picture**: 4.5:1 against the darkest and lightest part behind it.
- Sideways. Reduced motion. Three flashes a second, never more (`tools/flash.py`).

- **Switching is live, with no waiting screen** ("the long loading between themed with that waiting screen in the middle it buggs and spazzes anyways"). Pictures as blob addresses, the big maps painted beforehand and kept unpacked (`createImageBitmap` in `switch.js`).
- **Starting over comes back new**: the theme's own opening, an empty book, no stones or awards announced.
- **A new place is a soft spark round the dot**, never a bolt.
- **Whoever is new in the Network arrives in the theme's own way** (Mystic: they step through a sling ring): `HUES.fresh`, for a person close to and a crew far off, and the marks on the universes' tabs. Keep it fine-lined, and time it with everyone new at once against the plain ring.
- **Eggs keep their own light.** An ink filter turns lightning black and a beam green. `window.fxInk` and `data-light` keep light out of it, `window.fxBadge` dresses the badges an egg draws itself, and in the Network anything on `#prFx` is left alone.
- **Thin lines.** An emblem is one fine line, finer the more detail it has (`lineOf`), and dark enough on gold ("the lines are too thick, so it looks messy").
- **Text fits its box at 360 wide**: buttons on the map, every notification, three tabs in a row, names in the Network's circles (another type is wider or narrower than the one they were measured for).
- **A thing with something new in it** (a book, a tab, a row) is where the app puts its own `::before` or `::after` dot, and it wiped out the book covers' own drawing: look at every page with everything new and with nothing new.
- **A box can be finished and locked, earned and hidden, empty and full**: photograph each one in every state it has.
- **Nothing left of the datapad**: the rubber stamp, rounded pills, capitals written into the data (`titleHtml`).

## From the notes on the second Mystic Arts clip
- **What's new in a log comes in the theme's own way**, never the app's scan line going down (`window.dnewInk`; Mystic Arts: `quill.js`). Same for anything else that wipes downward.
- **No scan line on a loop**, on any page (owner, 1 January 2027). `check/loops.js` finds them.
- **A notification finishes its own exit**: whatever it opened into closes again before it leaves, also the quick ones, the tapped ones and the ones another takes over from. Check with a plain reply, news, news on news, a reply on news, and a tap.
- **The first start**: the opening, the watch order screen (`.ordpick`), the empty Story page and the first message. All of it, dressed.
- **Ruled lines made with a background** (`background-size: 1px 100%`) come out as whole colored blocks in the eggs that copy the page: draw them in `sheetSkin`.
- **Turn the phone in the middle of everything that plays.**
- **A clip can lie**: something that jumps on film may be the recorder. Measure it live before changing it, and look at it live before saying it's fine.

## Keeping it quick
- Animate only small things of their own (a registered custom property that isn't inherited); no CSS filters on every heading; no canvas `blur`.
- Something drawn with long strokes: one stroke a frame, out of sight, then faded in; a tick draws only what it adds.
- Work the words out once and remember them; look once per tap, not per change.
- Measure nothing on the phone that can be written into the file.
- Dress a page before its size is measured, or it's laid out twice.
- **Slow page openings came from the style sheet, not the pictures** (Mystic Arts opened pages at half the normal speed until this was found). A rule that ends in a choice, `.x :is(a, b)`, is tried on every element there is, so `skin/flat.py` writes each choice out at build time. No `:has()` on `html` or `body`. A color variable set on a whole panel restyles everything in it: set it on the parts that use it. No bare `::selection`, `::before` or `*` under the theme's class.
- An emblem of thirty strokes on thirty boxes is a thousand elements: lines of one kind are joined into one path (`tool()` in `skin.js`).
- `themes/timing2.js` opens and scrolls every page, `themes/inv.js` says what made the page restyle, `themes/sel.js` which rules cost most.

## Before showing it
- Look at Characters from a brand new start (`themes/lockc.js HTML OUT new THEME`): nobody the reader hasn't met may show an emblem, on the page, in their box or in the Agent File. Read every line of the ID card in that state too.
- Name the title that opens it in `themes/switch.js`, dress the sealed box in the list (`.thl`) in this theme's own way, and run `themes/unlock.js`.
- Watch every egg that takes a page apart to the very end of the fall: nothing may be left hanging, down to a hairline.
`themes/wear.js OUT group,...` for pictures of every page, `themes/film.js` for the opening and the switch; no page errors; the opening, a notification, Snap and Sokovia on film.

## From making the TVA (30 December 2026)
- **What the eggs copy.** `themes/paint.js` and `themes/eggs.js` are every theme's now: call `SKINFX.add({ on, ink, fire, hot, rubble, badge, font, canvas, svgs, frame })` once at the end of the theme's script. Then `node themes/sheet.js DRAFT OUT THEME ch-1 cx-hawkeye` and compare each pair (`compare -metric MAE`): under .01 for a box, .025 for Story. Do this **before** watching eggs; one gap shows in thirty of them.
- **A new thing opens as itself.** The square is the door, the circle is the door. Never a door that turns into something else, and nothing of it seen before it opens.
- **A picture that takes time to make**: the box that's open goes first; plain ground until it's there, never the stand-in for a hidden name.
- **The pages that get forgotten**: the archive, the log's report, a field report, Paths, the ID card's back; the small windows (Stones, a question, a rating, the end card, the emblem picker, the Accords' buttons); the "new" lamps; the focus ring; everything sideways (`--dockh`, `--dockw`, and the headings that move).
- `AUDIT=1 node themes/pages.js OUT ...` lists every rounded corner, blue and foreign letter left on every page. Run it before looking by eye.
- The Network alone: `tools/net-only.sh` (4 seconds) while drawing; the full rebuild before anything goes live.
- **Clips for the owner**: the whole screen, one take, no crop, nothing repeated, a plain number if there's a choice.

## From making HYDRA and Wakanda (30 December 2026)
- **Never take the app's faint mark (`.pwm`) away.** Eggs are tapped on it and measured from it. `opacity:0`, laid over the theme's own emblem, upright and sideways.
- **Nothing drawn over something that's tapped.** A line, a ring or a band laid on with `::after` needs `pointer-events:none`, or the thing under it is dead in that one spot.
- **Open every character's box, not three of them** (`openPanel` over all of `DATA.chars`): one bad value and the whole emblem goes, without an error.
- What's written beside a picture gets a width of its own, so no quote runs under it; an egg that lights the words lights only those.
- Dress `.ratecard` (the strip under a title that's just been checked), the `NEW` tags in all four archives, and the row that's worn in the theme list.
- Paths has this theme's own look (`mapHow` in `grow.js`), never another theme's sweep, but the app's one pace: the beat belongs to `mapGrow`, and a theme never sets its own. Watch the lines that drop straight down: no flash.
- **No people, no animals, no old art in a box.** Not shapes laid on shapes ("ipaint"), and not engravings, statues or museum pieces either: a whole set of those was made for Mystic Arts and half of one for Fantastic Four, and the owner hated both ("medieval AI and away from Spellbook", "a bunch of Greek statues and dragons and alligators and raccoons"). Draw what the theme's own world would put there: a spell, a screen, a mark, a diagram (`mystic/spells/`, `ff/screens/`).
- **Every drawing has to answer "what is that?" in one word**, be in proportion, and mean every line: things that branch do it both ways, nothing crosses or spills by accident, no filler shapes, quarters and rings cut to one size, counts are right (ten rings, six stones, four Defenders). Owner: "make sense in what they're presenting, are proportional and intentional and accurate".
- Names keep clear of the bright part of the drawing at 412 and at 360 (`TWO` in `mystic/spells/pack.py` breaks a name in two).
- `wallof.js` in `all`, `part` and `new`, at 432, 360 and sideways: every box in every state. Then check a title in a box, shut it, and see that box change.
- Film Paths to the very end of its drawing, and a second past it.
- `themes/plan-tour.js` with `themes/film-plan.js` shows a whole theme in one take. Run it rough first (`EV=20`): it finds what pictures of still pages don't.

## From the morning after (30 December 2026)
- **Every box is its own design.** No shared layout with an emblem dropped in, whatever the theme (owner: "My og one had a design or box"). One object for the theme (a poster, a cloth), then 49 of them drawn one by one. Look at all of them cut out of the real app: `node themes/tiles.js DRAFT OUT THEME`.
- **Check it as claude.ai runs it.** `csp.js` is what the test app's page may do: no `fetch` (not even `data:`), no `eval`. Every tool uses it; a new one must too.
- **Get to a theme the way the owner does:** from the list, out of another theme. `node themes/switch-check.js DRAFT OUT tva hydra ...`. A page that loads already wearing it hides what a switch breaks.
- Nothing may sit on the emblem in an opened box, the Close button included: `node themes/opened.js DRAFT OUT THEME id,id`.
- Sealed, unsealing frame by frame, not yet met, 360 px and sideways in one go: `node themes/round.js DRAFT OUT THEME`. Story page speed: `themes/timing-story.js`. Egg copies: `themes/sheet.js` on the story page as well as in a box.
- A long name goes on two lines (`two: 1`, or `two: 2` for a shorter one) before it touches the picture. On a narrow box the bar gives way first.
- **The archives count as three designs**: the four covers in the Agent File, the four list pages, an opened record. Put each beside the same page in every other theme; if only the colors differ, it isn't done (owner: "Archives in wakanda is the same as tva but recolored").
- **The dock is read by someone who doesn't know the lore.** Plain words, at most one from the films if a fan would know it; bold filled icons that say what the page is at a glance (owner: "theyre kind of confusing"). Look at it at real size first.
- **A picture that stands for a page shows the thing itself** (the building, the prison, a relic in its case), never a symbol that has to be explained (owner, on a drum for reports and a shield for the Compound: "they make no sense"). Cover the words and see if you can still tell which is which.
- **A note on one part isn't a note on the whole.** "Not a fan of the icon design ... or the words" was about the icons and the words; the necklace they hung on was liked. Keep what wasn't named, and show the new one beside the old.
- **Unlock a box and watch its picture arrive with it.** A box drawn already open hides what a locked one leaves out. Take a chapter's unlock off, tap it, look at the end of the peel, in the theme (owner: "when I unlock a chaprer the art doesnt show up I have to like close the all before it shows up").
- **An opened page, top to bottom:** the name on one line, two at most, with the whole line to itself; Close in its corner; the emblem behind the words, faint, never in front of anything (owner, on Wakanda: "The emblem is too far in the foreground. Needs to be a bit more left and background. The close button isnt in the right place and rhe title gets shifted onto too many lines"). The invisible `.pwm` some hidden scenes answer to moves with it: measure both centers.
- **A design has to be known at a glance and be in proportion with itself.** One thing, whole, at one scale, drawn from a real shape where there is one. No half-seen arms of different sizes, no cartoon faces (owner: "Dark reign is ugly and badly designed. Secret empire is a bit confusing snd not proportional in its own design").
- **The Snap's return: nothing of a row before the dust brings it.** Rings, chains and marks that stick out of a row go with it (owner: "the left part becomes visible before they come back"). Walk it in the theme, on the Compound's list.
- **Two pictures can't share a name.** A theme's pictures are `--theme-name`; a new `bead` took over the progress beads' own. After adding one, look at the top of the story page too.
- **Test words in a working picture look real.** The owner sees them (owner, on a pop-up filled with a made-up line: "What is this mission report?").
- **Close an opened box and watch it land**, in the theme, on a finished chapter: the box is under the page as it folds, and nothing of S.H.I.E.L.D.'s (its "Complete" stamp) is put on it afterwards.
- **A box's picture belongs to its films.** Ask who a fan would name on seeing it: a throne is Doom's, so it's Secret Wars, not Dark Reign. And see the main picture whole at 360 px and sideways (`node themes/wallof.js DRAFT OUT THEME all 360 780`).

## From making Fantastic Four (31 December 2026)
- **An opening is the theme's own sign, done well, on a ground that belongs to it.** An airlock that opened was turned down: "I just meant the emblem itself. Like a nicely detailed, textured, Fantastic Four emblem with an in-theme background. And then the emblem unlocks and then opens the page."
- **No theme logo at the top right of Story** ("I don't really like it. So I would remove it").
- **A Close button is one outline**: never a square key inside a round ring.
- **Measure the words.** `READ=1 node themes/pages.js OUT names` lists every word on a page that's under 4.5 to 1 against what is really behind it (3 for big type). Run it over all pages. It found black on blue on two maps, initials nobody could see, and orange small print a shade too light. Letters still fading in are counted too: look before mending.
- **All the maps, not only Earth**: the page `maps` in `pages.js` shows Earth, Cosmos, Dimensions, Multiverse and the ended ones. The app colors each one by itself, so a rule for `.atl-map .atl-pin` reaches only some.
- **A record opened out of every archive**, a report's most of all (`.ms-*`: tabs, who stood where, the news): Mystic Arts still had the app's own there until the last look.
- **An egg sees more than the page it starts on.** Eggs open somebody else's box, copy the page, and use its words: `SKINFX.box`, `SKINFX.flush`. A picture on an absolute or flex pseudo-element comes along in the copy; one on a plain block `::before` doesn't.
- `:is()` weighs as much as the heaviest thing in it: one `#id` in the list and every choice beats your next rule. `flat.py` writes them out at the weight they had.
- A row of lamps, beads or ticks shows whole ones only, at every width (`container-type:inline-size`, `calc(100cqw/var(--lamps))`).
- **What an egg is held on has to be there to see.** Every card has a bar code in the theme's own material (`bars` in the kit's options, `SKINFX.code` in `paint.js`), and the light reads it while it's held, before anything opens (owner: "All of the themes need to have a barcode because that's how you know what to scan for the egg"). They're real bars: HAIL HYDRA everywhere, SHIELD in HYDRA's.
- **The Agent File's egg is the same in every theme** (31 December 2026, the owner's idea: scan, access granted, door after door after door, and a note from Deadpool): `mockup-data/doors/`. The page you're on is the first door, so whatever a theme puts over the page (a frame, a ruler, the ticker, a pop-up) is copied too: `layers()` in `engine.js` takes every fixed layer from z 61 up. New theme: put the page and its two halves side by side and compare them dot for dot; anything that differs shows as a jump at the start.
- **The app's faint mark (`.pwm`) stays in an opened box**, unseen, over the theme's picture: Doctor Strange's seal and Werewolf by Night listen for a finger on it. `display:none` kills both without a word.
- `node themes/name-lines.js HTML` lists every box whose name takes three lines or runs under Close, at 360 and 412.
- Play every hidden animation in the theme with `tools/rec.js` on its own clock, not by jumping through it: a jump makes a drag or a double tap miss.
- **Put every new box beside the same box in every other theme before showing it** (`mockup-data/boxvote/shot.js`). The same idea twice is fine; the same picture in another color gets redrawn. Asked to fix one, fix the ones with that fault and leave the rest alone.
- **Parts that come apart come apart cleanly**: no rings overlapping, no line or dot that leads nowhere.

## From the votes and HYDRA's satellite (31 December 2026)
- **A set of boxes needs a reason to exist, said in one sentence.** Mystic: spells being cast. TVA: posters of variants. Wakanda: woven cloth. Fantastic Four: something being measured on a screen. HYDRA: the satellite has found them. If the sentence isn't there, nice pictures still get turned down ("Hydra doesn't have a reason. What's the story being told with these boxes?").
- **One set, one camera.** Same height, same tilt, same side, the ring at the same spot ("Some are facing top left, some are facing bottom left. I don't really like the variety").
- **No words in a box's picture** ("Don't love the use of words").
- **A place has to be the real one. Never from memory** ("Stop drawing from memory. Always goddamn look up references."). First the film's own frames: `python3 -I refs/wiki.py DIR NAME 16 "Page title" "?file name search"` saves stills from the MCU wiki, `refs/refsheet.py` lays them out. Build from the frame people remember. Then `refs/versus.py` puts the picture beside the frames, and whatever doesn't match is fixed **before** anyone sees it. An image search gives posters and junk, and photos of the filming location show the street, not the shot.
- **A theme's edges are the theme's colors.** The default box's colored stripes don't come along.
- Look at every box at 412, 360 and sideways in one sheet (`vshotw.js`-style: closed boxes, all watched): names clear of the bright part, marks whole. A picture that's `cover` in a narrower box is cut on one side: say which side in the CSS.
- **Open boxes nobody has opened yet** (`node meet.js HTML OUT THEME`): the page opens before the name is known, and its picture comes in with the name. HYDRA, Wakanda, TVA and Fantastic Four all left it out until the box was opened a second time.
- A character's first line (`.blline`) must land on empty page sideways too, and only once.

## From the night they all went out (31 December 2026)
- **Run the hidden animations with the theme on, not just the page**: `themes/check/worn.sh` puts each egg's own test through every theme. It found a note that shut as the finger lifted, a mended timeline that left you a screen away, and a door in Mystic Arts that said "Level" beside a card that says "Circle". A test that presses on a pop-up fails too: look at the picture before mending anything.
- **Narrow (360) and sideways (915 x 412) are their own rounds**: `themes/check/rest.js`, `tvs.js`, `boxes.js`. The TVA's names ran onto the emblems, Wakanda's chapter numbers onto the pictures, and the TVA's notes sat on the red line. The upright page at 412 showed none of it.
- **Close the app and open it again after changing theme** (`rel.js`).
- **An alert or a door that quotes the card has to use the card's word** (Mystic Arts' "Circle").

## From the doors in every theme (31 December 2026, evening)
- **The barcode's doors are each theme's own**: doors, last room, what's on the table, and what Deadpool says there. So are his two messages in Comms (`DP_BY`). A new theme needs both.
- **What's on the table lies on the table.** The camera walks up, tilts over and looks straight down; nothing is brought to the camera. The third picture has to be straight down (HYDRA's wasn't, and its window showed behind the open file).
- Way out as readable as the way in: about 3 seconds.
- **A door opens away from its lock** (HYDRA's bars slid through theirs). And a thing from a set that needs explaining out of its film (Shuri's ramp read as a slide) goes; put in what everyone remembers from there.
- **Anything that opens over a page and waits calls `layerUp`, and `layerOff` when it closes.**
- **Look at the tilt over the table sideways and on a tablet too** (`doors/tools/ph.sh`): the floor picture (`under`) has to be taken from above anything it would cut through (it left black holes in Reed's lab), and what no picture sees is filled from beside it (the `v.x` flag in `engine.js`), not with a second lamp.
- A lamp you can see in a render is a white blob: light rooms with spots. A tile of a pattern has to end on a whole row, or its seam is a black line across the roof.

## Loading and the tops of pages (owner, 1 January 2027)

- S.H.I.E.L.D. loads by its original initialization scan ("I liked the original initialization scan"): outlines drawn where things stand, `> MOUNT CH-1` typed in the boxes, one bright line down each part and it's real. Turned down: a level going up ("looks like water"), one sweep down the whole page ("a sweep down not a loading"), points of light, pixels.
- The top of every page is on one grid: everything 20px in from both sides, the title's shelf and the first row under it at the same height on every page. Measure it with the phone's camera strip (`SAT=37`), at 412 and 360, and on a small phone held sideways (640x360).
