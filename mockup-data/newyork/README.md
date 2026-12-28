> **Turned down by the owner on 28 December 2026** (it doesn't fit a S.H.I.E.L.D. datapad or help with the watch list). Kept only as a record.

# New York (draft, 28 December 2026)

A playable draft of a possible new page. Not in the app: `index.html` doesn't use anything here. Waiting for the owner's word.

- **What it is:** Midtown Manhattan from the city's own building data, and the hero you pick decides what your finger does. Spider-Man swings: finger down shoots a web, lifting it lets go, moving it sideways turns. Doctor Strange folds the city: pull up and it rises over you, pull in from the left or right edge and that side stands up, keep pulling past overhead and it breaks into mirrors. It plays itself until the first touch.
- **Build:** `cd src && python3 build.py` writes `ny.html` (one file, no libraries). It takes the emblems from the app's `index.html`.
- **Source:** `src/city.js` (buildings, landmarks, the tower), `src/gl.js` (shaders), `src/main.js` (drawing), `src/play.js` (the two heroes, the self-playing, touch).
- **The data:** `city.b64`, 7,154 buildings, packed by `pack.py` from NYC Open Data's Building Footprints (dataset `5zhs-2jue` on data.cityofnewyork.us; fields the_geom, height_roof, ground_elevation, construction_year, feature_code, bin; longitude -74.012 to -73.955, latitude 40.740 to 40.771 in six strips saved as `s0.json` to `s5.json`, not kept here).
- **Avengers Tower** stands where the MetLife Building is, with the mesh from the Battle of New York egg.
- **Checks:** `node touch.js` (real touches on both heroes), `node path.js` (two minutes of swinging), `node sw.js` (the flight from one hero to the other stays out of buildings), `node snap.js out.jpg 412 915 "3,8" s|d` (pictures), `node rec.js s|d from to firstFrame` (frames for a clip; make a `clip` folder first).
- **Not known yet:** how fast it runs on the owner's phone. It draws smaller by itself when frames run slow.
