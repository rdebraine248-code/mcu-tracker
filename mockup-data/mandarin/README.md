# The Mandarin egg, waiting for its picture

`player.patch` is the new egg: one still picture, shown first as a worn tape, then a hard cut to the very same picture in daylight with a clapperboard snapping shut in front of it, then it burns away to the news. Nobody speaks after the cut (owner, 1 January 2027).

It isn't in the app yet, because it needs a picture from the owner. A still from the film was tried and taken out: it isn't ours to publish.

1. `python3 mockup-data/mandarin/make.py PICTURE.jpg` makes `tape.webp` and `light.webp` here. Set the masks in it for the picture.
2. `git apply mockup-data/mandarin/player.patch`, and set where he sits in the frame (`px`, `py` and `s` in `hijack`).
3. Rebuild, split, and film it: `bash tools/clip.sh mandarin 900 3500 6000 9800`.
4. Tests: `ct78`'s route has to serve `mand-*.webp` too.
