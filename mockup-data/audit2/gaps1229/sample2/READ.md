# The second accuracy sample: how to read a batch

The app is a Marvel watch tracker with story text. The owner wants to know if it is accurate. You get a random sample (`SAMPLE_NAME.json`) and say, item by item, whether what it says is true.
Work from sources, never from memory and never from the app's own notes: nobody has told you which items are right or wrong, and some may be wrong. Sources are listed under "Sources" in
`../BRIEF.md` (transcripts first, then the wikis' plot sections, Wikipedia, Marvel Database for the other universes). A comics section never proves a screen fact.

For each item check every claim in it: who, what, where, when, in which title or episode, the status or holder, the kind of connection, both card lines. Then give one verdict:
- `ok`: every claim is backed by a source you read (name it).
- `wrong`: a source contradicts a claim. Quote the source, and give the corrected sentence in the app's style (plain words, present tense, no dashes, no actor names, no "in this film", about as long as the old one).
- `unclear`: the sources don't settle it, or two disagree. Say what you looked at.
Not wrong: a detail left out, a summary that skips steps, a wording you would have chosen differently, a fact that later titles change (every text is true at its own title), a name staged so as not to spoil.
Two sources adding different details that can both be true is `ok`.
An episode number "#11" in a title counts across the whole show where the show isn't split into seasons in that title. "In season N," and "In episode N," at the start are read as part of the claim.
Before you call something wrong, look for a second source, and look at the actual scene in a transcript if there is one.

Write `OUT_NAME.json`: [{"n", "verdict", "source": "page or transcript, one line", "problem": "only for wrong and unclear", "now": "the corrected text, only for wrong"}], one entry for every item, saved as you go.
Change no other file in the repository. No commit, no build. Fetch politely (0.5 s between calls, user agent `research/1.0`, no personal details in any request).
Reply with: the counts, every `wrong` in full (old, new, quote), and every `unclear` in a line.

## Reports (`SAMPLE_reports.json`, `SAMPLE_dc*.json`)
Each is a battle or incident: `n` name, `yr`, `where`, `t` title, `cls` kind, `cause`, `out`come, `loss`es and `fall`out (each line with the title it comes from), `who` took part (T villain file, A ally file), `tm` teams, `obj`
objects. Check EVERY field, line by line, against the scene itself. The slips found so far are small ones a summary hides: how or where someone died or was caught, who was in the room, who did it, what came out when. So read
the scene in a transcript or a full plot page, not a one-line summary. In `OUT`, add `"id"` and give each wrong line on its own: `"field"` (out, cause, where, yr, who, obj, or loss/fall with the old line), `"old"`, `"now"`.

## Connections (`SAMPLE_tas1.json`, `SAMPLE_tas2.json`, `SAMPLE_spec.json`): every connection of one cartoon, in episode order
Each is one stage of a connection between two people: the kind (`tie`), the title and episode from which it holds ("#N" counts across the whole show, in the app's own order: `python3 ../kit/epno.py "Episode title"`), what
happened (`text`), and the line on each card (`a_card_says_of_b` stands on A's card and describes B). The slips found so far: someone credited with telling, fighting or being there who wasn't; a card line that counts or names
wrongly; a thing told as if together when one of them had left. Go episode by episode: read the whole transcript once, then judge every connection of that episode against it. A transcript names no speakers, so use the plot pages
too (Marvel Database, marvel-90s-cartoons, marvelanimated, spiderman wikis, Wikipedia; uncannyxmen.net has scene by scene synopses of some). In `OUT`, for each wrong line give `"field"` (text, a_card, b_card, tie, title), `"old"`, `"now"`.

## Files and map entries of one show (`SAMPLE_tasrec1.json`, `SAMPLE_tasrec2.json`, `SAMPLE_specrec.json`)
Every entry on people's files, objects and the map from one cartoon, in episode order ("In episode N," counts in the app's order). `status` is how it leaves them (Active, Deceased, At large, In custody, Missing, Allied...; objects:
In use, Lost, Destroyed, Secured), `holder` who has the object. The same slips can sit here as in the connections: where a connection was wrong, look for its twin. In `OUT`, for each wrong line give `"field"` (text, status, holder,
title for a wrong episode number), `"old"`, `"now"`.

## Whole-show reads (`SAMPLE_sm67.json`, `SAMPLE_x97a.json`, `SAMPLE_x97b.json`, `SAMPLE_sm94a.json` to `SAMPLE_sm94c.json`): files, objects, map pins and connections of one show together, in episode order
Everything above on connections and on files holds. Each item's `kind` says which it is. "In episode N," opens a file's entry with the LATEST episode it tells of. That is fine when what it tells last happens in N and the
earlier part reads as background; it is `wrong` when a reader would come away thinking something from another episode happens in N. Then give a `now` that tells what happens in N, with the earlier part as background
("who has ..."). An item can have several wrong lines: put each in `"lines": [{"field","old","now"}]`. Objects have no text of their own on when they are lost: judge status and holder only against what a source says.
The wikis answer "too many requests" when asked too fast: one call at a time, a second or more between calls, and wait when told to. Save pages you fetch in your scratchpad so none is fetched twice.
