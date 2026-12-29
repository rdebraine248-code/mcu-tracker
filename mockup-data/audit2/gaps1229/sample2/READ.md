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

## The logs (`SAMPLE_logsa.json`, `SAMPLE_logsb.json`, `SAMPLE_logsc.json`): every paragraph of the story logs, the ones of one title together
Each is what one title adds to a running story (`logs`: whose story it is told in; `title`: the film or show it retells). It reads as a short plot summary, so check it sentence by sentence against the title's own plot: who
does it, in what order, what causes what, who is there, who dies and how, how it ends. The slips the sample found: the wrong person doing a thing (the Hulk filming what Rick Jones films), a name someone is given told as one
he takes, a threat he never makes ("holds the world hostage"), a teacher too many. In `OUT`, for each wrong line give `"field": "text"`, `"old"` (only the words that change, exactly as they stand, enough of them to be found
once) and `"now"`; several wrong lines go in `"lines"`. A paragraph that leaves things out is `ok`.
Sources: MCU wiki film and episode pages (plot section), Wikipedia's plot, transcripts on disk (`/tmp/claude-0/s/012384828940/scratchpad/acc/tr/`), Marvel Database for the other universes.

## One question on the live-action shows (`SAMPLE_epa.json`, `SAMPLE_epb.json`): does all of it happen in that episode?
"In episode N," opens an entry with the latest episode it tells of. These are the entries that may join two episodes under that one number. For each, find which episode each part of the text happens in (`ep` is N; the count runs
across the whole show where the title isn't split into seasons: `python3 ../kit/epno.py "EPISODE TITLE"` gives an episode's number in the app). `ok`: it all happens in N, or what is earlier already reads as background. `wrong`: a
reader would think something from another episode happens in N. Then:
- `"field": "text"`, `"old"`: the whole text, `"now"`: the same story, opening with N and what happens in N, the earlier part as background ("Jen, who joined the coven to unbind her magic, learns ..."), nothing of the story lost.
- Where the earlier part is a story step of its own that `entry_before` doesn't tell, and there is no room for it as background, add `"earlier": {"ep": M, "text": "what happens in M", "status": "how it leaves them"}`: it becomes an entry of its own.
- When the number is wrong altogether, the `now` carries the right one. If you notice a wrong fact on the way, correct it in the same `now` and say so in `problem`.
"Years later," or "later" inside one episode (a flashback, a jump in the same episode) is `ok`.
`SAMPLE_epc.json` to `SAMPLE_epf.json` ask the same of every other live-action entry that tells more than one event. In the first 60 of `epb` 37 were wrong, so expect many. The commonest shape: "In episode 10, Reyes hides her part ..., but is shot dead" where only
the last event is in 10. The pattern of a good `now`: "In episode 10, Reyes, who has hidden her part ..., admits it to Matt and is shot dead." Read the show's episodes in order and settle all entries of one show together.

## The same question on connections (SAMPLE_netep.json)
100 connections of live-action shows, drawn at random from the 2902 that tell more than one thing. A stage stands under its episode ("Daredevil S2#10" is the tenth of that season); `stage_before` and `stage_after` are the same pair's neighbours. For each part of the text: is it told or shown in that episode? **ok** if all is, or if the
earlier part is plainly background ("Raina recruited him", "used to date"). **wrong** if an event of another episode is told as if it happened in this one, or a fact is wrong; then `field` "text" (or "title" if only the number is wrong), `old`, `now`. Season numbers count inside the season.

## All the other live-action connections (SAMPLE_nea.json, neb, nec ...)
The sample of 100 had 20 with the slip, so all are read. The question and the verdicts are those of the section above; whole seasons stand together, in episode order, so settle one episode after the other.
- `wrong` only when a source puts an event in another episode, or contradicts a fact. A `now` keeps everything the old text tells, unless it is false: what happens in the title's episode is told as happening, what is earlier as background ("Frank, who beat Marlena's crew at Lola's Roadhouse, is now jailed with her"). What happens only in a LATER episode than the
  title says: either the title moves there (`field` "title", the `now` is the same title with the right number, checked with `epno.py`) and the rest becomes background, or it goes into `stage_after` when that already stands under the later one (say so in `problem`). Two lines for one item go in `"lines": [{"field","old","now"}]`.
- Read `stage_before` and `stage_after`: what they already tell need not be told twice, but nothing of the story may get lost.
- The two card lines (`a_card_says_of_b` stands on A's card and describes B) hold for the whole stage: `wrong` only when false, or when they tell of something the pair hasn't reached yet.
- `OUT_epa.json` to `OUT_epf.json` hold findings on people's files from the same shows ("Other episode: ... is in S1#3"). Use them as leads to where a thing happens; look it up yourself before you rely on it.
- `old` for a text is the whole text, word for word. `now`: plain words, present tense, one to three sentences, no dashes, no actor names, never "season", "episode" or "finale", and names as they stand in the old text. Don't start every one the same way ("X, who once ..."): vary it, and keep it easy to read.

