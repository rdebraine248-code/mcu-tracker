# The Mandarin's broadcast: how its pictures are made

Rendered from scratch in Blender (Cycles) from an open human model; no film still or photo is in it. The film's frames were only looked at, for the light, the coat, the beard, the glasses, the rings and the set.

`WORK` (an environment variable) is a folder that holds:
- `md/npm/mh/package`: the npm package `makehuman-data` (the body, its shapes, its skin). Its licence covers the data; only rendered pictures go in the app.
- `md/npm2`: the fonts `@fontsource/unifrakturmaguntia` (the wall) and `@fontsource/permanent-marker` (the slate).
- `bl`: `pip install --target bl bpy`; `py`: numpy, opencv, pillow, scipy.
- `mand`: these files, and what they write.

1. `python3 paint.py`: the painted wall, the camouflage, the rug, the can, the slate. (`t_camo_d`, `t_slate_d`, `t_stick_d` are the same pictures darker: camouflage at 55% color and about its own brightness, the slate at .50, the sticks at .55.)
2. `python3 frames.py OUT 900 900 10 .8 k/n`: both shots at 12 a second, part k of n (`close` 0-46 he speaks and the slate comes up, `set` 0-36 behind the scenes). About 90 s a picture on one thread. What he does when is `close_at` and `set_at`.
3. `python3 art.py OUT ../art 22`: the broadcast's look and the camcorder's, saved small.
4. `mark.py` took the Ten Rings' sign off the film's own card (which ring goes over which, the writing, the swords); the result is in `../show.js`.

`man.py` is him (face, beard, glasses, coat, rings), `rig.py` the poses, `seat.py` him in the chair, `studio.py` the set, `shots.py` the two cameras and their lights.
Grain, lines, dark corners and the tearing signal are added live by `../show.js`; `../film.js` films the egg in the app.
