# Making a theme: the checklist

The owner, 29 December 2026: "Remember all these bugs and notes when we build the other themes so it can go quicker". Everything they found in Mystic Arts, and everything found while fixing it. Go down it before showing the next one.

## What a theme is
- **Not a coat of paint** ("It should be a new theme"), **and not another app** ("the structure of the app probably should stay the same"). The same pages, rows, tabs and gestures; every *material* is redrawn: page, box, dock, map, network, letters, icons, type, notifications, opening.
- **A place or a thing from the films**, not a colour. Look up references first, then show it from the real app.
- **Not too busy.** Nothing vanishes: everything leaves the way it came.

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
- **The Atlas must hold still** ("atlas os spazzy because of all the building and drawn elements"): nothing repainted in the middle of a gesture; what's drawn is fixed to the map and dealt once; an ordinary place is one simple mark, and only a few special places are drawn; time a pinch and a pan and look for a frame over 50 ms.
- **The title and the Infinity Stones' line** at the top of Story: other type is taller ("The Infinity stone color line and mcu title at the top of story was off"). Check at 360, 390 and 432 wide.
- **Hardcoded colours**: search the theme's screenshots for `#0A0E17` and its neighbours; the page behind a closing box, the strip under the dock, the space beyond a short page, the moment before the first paint.
- **The news strip** covers the foot of the page (`--tkh`): a card or a list has to clear it in the theme too.
- **Text on a picture**: 4.5:1 against the darkest and lightest part behind it.
- Sideways. Reduced motion. Three flashes a second, never more (`tools/flash.py`).

## Before showing it
`themes/wear.js OUT group,...` for pictures of every page, `themes/film.js` for the opening and the switch; no page errors; the opening, a notification, Snap and Sokovia on film.
