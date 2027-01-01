# Looks and checks on the live form, worn, with fingers

All of them want `ROOT=<the live form>` (what goes to main: `split.py`'s output with the page's data taken out) and write into the folder they're run from.

- `lib.js`: `boot(theme, { W, H, dpr, upto, tl, calm, not, extra })` opens the app wearing a theme with so much watched; `p.tp`, `p.hold`, `p.drag` are real fingers; `p.quiet()` keeps pop-ups and the news away (so no headlines arrive either).
- `rest.js THEME [A|B|C|E]`: switching from the list and back, every page at 360 x 780, every page sideways, the pill's quick taps.
- `spill.js WIDTH THEMES`: words that run past the box they're in.
- `tvs.js THEME`, `boxes.js`: the story and characters pages sideways; every box cut out, sideways. Names and numbers have to be clear of the pictures there too.
- `rel.js old-new ...`: change theme, close the app, open it again: right opening, right page, only that theme's files.
- `al.js THEMES`: Loki S1 ticked for real, and what the alert says in each theme.
- `pth.js THEMES`: how long Paths takes to draw. They all take the same.
- `LIVE=... worn.sh OUTDIR PAR THEMES < lines`: the egg tests (`ct80 sokovia`, `ct81 moon groot`) with each theme on (`tests/worn.js` puts it on). A line each in `OUTDIR/ALL`.
- `upg.js OLD NEW`: the live version on a phone with everything watched, then the new build in its place: ticks kept, themes unlocked, one put on, kept after closing and with no signal.
- `under.js ROOT THEMES`: anything to read or tap that the phone's camera covers, on every page, box, record and profile (`shield` for no theme).
- `loops.js ROOT THEMES`: everything that keeps moving on its own, on every page. No scan line may run on a loop in any theme; one shows as `MOVES` or `TRAVELS`.
- `start.js ROOT theme [rate]`: the app's own start on a slow phone: how far it moves from one frame to the next, and what holds it up.
- `tops.js ROOT OUTDIR theme [log]`: a picture of the top of every page a theme opens (env `IDS`, `BW`, `BH`, `CLIP`, `PART=0/2`).
- `heights.js ROOT theme [ids]`: where each top's name, button, quote, bar and first row stand.
- `sheets.js ROOT theme [id]`: what a phone has to make as a box opens and shuts (a sheet made as it starts to shut is blank for a moment), and whether the page behind jumps.
- `every.js ROOT theme [from to]`: every character and chapter page, one after another: untick and retick a title, close it, and the titles must stay where they are until it's gone. When the owner names a fault on one page, this is how to check it on all of them.
- `first.js ROOT theme [from to]`: every character opened for the first time with all of its titles watched: the line waits for the page, the list for the line, and each row comes in once and never goes back.
- `ticks.js ROOT theme shows|all|line [from to]`: every show (or every title) in every box, or on the timeline page, checked and unchecked as a whole: nothing may leap, and on the timeline the one you tapped stays under your finger.
- `late.js` and `sheets.js` take `ALL=1` (everything watched) and `TICK=700` (untick and retick, that many ms before shutting).
- `late.js ROOT theme [id]`: what's drawn while a box is already moving. Only the cut should be.
- `tick.js ROOT theme [id] [times slower]`: four ticks and unticks in an open box at a phone's speed: how far a row moves in one frame, how many rows are made again, how long the tap takes, the slowest frames.
- `side.js ROOT theme` (`W=360`, `EV=` every how many records): which index page or record can be pushed sideways, and what sticks out.
- `dkd.js ROOT OUT theme ...`: how many pixels of the dock change while a box opens, before its page reaches it. It should be 0.
- `words.js ROOT theme ...`: where S.H.I.E.L.D.'s word for a secret is still read in another theme (pages, picker, messages, Network, aria), and whether a row of the Log wraps or prints over itself at 412 and 360.
