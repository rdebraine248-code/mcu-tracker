# Filling the gaps, 29 December 2026

The owner asked for everything the completeness check found missing to be added ("Sure go for it also check the other things not just
sacred timeline too right beyond, spiderverse, xmen, pruned etc"). You write one batch. Facts must be 100% right: the owner has been
angry about unchecked story facts. Work from sources, never from memory. Leave out any detail you can't source.

## Read first
- People: `/home/user/mcu-tracker/mockup-data/unfiled/DRAFT2.md` (the format and the writing rules). The Collection:
  `/home/user/mcu-tracker/mockup-data/COLL_FORMAT.md`. This brief wins where they differ.
- Rules on who gets a file (the owner's): in a SHOW the name must be said or shown on screen (credits don't count), with lines and a
  real part. In a FILM a credited name is enough, with lines and a real part (a description like "Jack's Father" is not a name).
  One-episode show guests are out unless that episode turns on them or they're the family, spouse or boss of someone with a file.
  A version of someone the app names elsewhere goes by that name (no name test). A corpse, a photo, footage, a mention or a silent
  glimpse isn't an appearance (someone silent who is part of what happens is). A group file that covers them is no reason to drop
  them. A place is never a group. Real people as themselves are out. Official extended cuts count, deleted scenes don't.

## Look up what the app has (run from this folder's `kit/`)
`python3 app.py who "TITLE"` (everyone filed in a title), `show ID` (a full file: copy its conventions), `find "regex"` (names),
`item "regex"` (Collection), `titles "regex"` (the exact title strings). ALWAYS run `find` before writing anyone: some have a file already.

## Sources
- Wikis: `https://SITE.fandom.com/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&titles=A|B&redirects=1&format=json`,
  user agent `research/1.0`, 0.5 s between calls, one call at a time. SITE: `marvelcinematicuniverse`, `marvel` (Marvel Database:
  episode and film pages with cast, items, vehicles, places; e.g. "X-Men: The Animated Series Season 4 1", "Blade II (film)"),
  `marvel-movies`, `marvelanimated`, `blade`, `spider-noir`, `x-men`, `spiderman`. A helper with `pages([titles], site)` and
  `cat(category, site)`: `/tmp/claude-0/s/012384828940/scratchpad/acc/api.py`. If a site answers 429, wait a minute.
- Wikipedia raw: `https://en.wikipedia.org/w/index.php?title=PAGE&action=raw` (1 s between calls).
- Already on disk in `/tmp/claude-0/s/012384828940/scratchpad/acc/`: `mdall.json` ({title: {page: Marvel Database wikitext}} for every
  title of the other universes), `wk_blade.json`, `wk_spider-noir.json`, `wk_marvelanimated.json` ({page: wikitext}), `bw.txt`
  (Wikipedia, Blade: The Series), `wp_Spider-Noir.txt`, `wp_List_of_Spider-Man_(1967_TV_series)_episodes.txt`, `wiki/` (MCU wiki
  title pages), and `tr/` (full transcripts: `x-men-1992`, `x-men-97-2024`, `the-spectacular-spider-man-2008`, `spider-noir-2026`).
- `python3 ctx.py SHOW/SxE/NAME[/WIDTH]` (in that folder) prints the lines around a name, e.g. `ctx.py x-men-1992/4x1/Nimrod/500`.
- More transcripts: springfieldspringfield.co.uk (see DRAFT2.md); `tr.py SLUG:s01e01` in that folder saves one.
- The wikis' own text can be thin or wrong: when a transcript exists, it wins. Never use a comics section for a screen fact.

## Output differences from DRAFT2.md
- Write to `kit/out/NAME.json` (NAME is in your task). In `ties`, `a` and `b` are IDS (yours or the app's), not names. Group files
  have no Network bubble, so no ties to them. Every new person needs at least one tie, normally 2 to 5: the people they share real
  scenes with. Raft files need `cl`, `op` and `opp`, with `opp` as [[id, title], ...].
- `ep` numbers count across the whole show when the title string has no "S1" in it. X-Men: The Animated Series is numbered in the
  app's own order, NOT the transcripts' order: use `python3 kit/epno.py "Episode title"` to get the number for any cartoon.
- Pieces that belong on a file the app ALREADY has go in `"steps"`: [{"tg":"A|T|C","id":"...","add":[sentence, title, status(, holder)],
  "after":[the text and title of the existing step it follows, or null to go first],"ep":N or null,"why":"source"}].
- Judge every name on your list. Not worth a file → `dropped` [{"page","why"}] with the reason in one line.
- Add `"src"` to each file and item: one line saying where each fact came from (which page, which episode).
- Validate: `python3 kit/validate.py kit/out/NAME.json` must end with 0 problems. Then read every sentence once more against its
  source and fix what isn't there. Don't touch any other file in the repository, don't commit, don't run the build.

Reply with: the counts, the drops you weren't sure about, and anything you couldn't source.
