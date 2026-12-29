# Second check of a batch (independent: try to disprove every claim)

Another writer drafted a batch for the owner's Marvel datapad. Nothing in the draft is evidence, its `src` lines included: look each
fact up yourself. The owner has been angry about unchecked story facts, so a wrong one that gets past you is the worst outcome, and a
right one changed for taste is the second worst. Read `BRIEF.md` first (who gets a file, sources, formats, tools): its rules bind you
too, and so do the writing rules in `../../unfiled/DRAFT2.md` and, for objects, `../../COLL_FORMAT.md`.

Input: `kit/out/NAME.json`. Output: `final/NAME.json`, the CORRECTED batch in the same shape, plus
`"changes": [{"id","where","was","now","why","source"}]` for everything you changed.

## For every person
1. Named on screen (shows), or credited (films)? Real part, lines? Not already in the app (`python3 kit/app.py find "regex"`)?
2. Every title they're on screen in has a step (a glimpse, a photo or replayed footage doesn't count), and no step for one they're not in.
3. Each step: true in every word, right order, right title string, right status at its end, right episode number in `ep` (the LAST event's
   episode; `python3 kit/epno.py "Episode title"`), and nothing that spoils a later title or episode.
4. `tm` really their group, staged where it starts; A or T the right index; Raft `cl`, `op`, `opp` make sense.
5. Each tie: true, right kind, right title and episode, `whoA`/`whoB` the right way round (whoA = how B is described on A's card, whoB = how A
   is described on B's card), neither person's card spoiled. An important tie missing? Add it.
## For every object
Every title it's on screen in, true in every word, right holder and status after each step, right category, not already in the app
(`python3 kit/app.py item "regex"`), and named the way the title or its props name it.
## Then
- Every `dropped` entry marked unsure: decide it by the owner's rules. If they belong, write the file and ties in full.
- `steps` (entries for files the app already has): the same tests, and that the entry isn't there already in other words.
- Validate: `python3 kit/validate.py final/NAME.json` must end with 0 problems.
Don't touch any other file, don't commit, don't build. Work fast: fetch several pages in one call, batch your lookups, keep commands under a minute.

Reply with: how many claims you checked, what you changed that was factually wrong (one line each), who you added or dropped, and what stays uncertain.
