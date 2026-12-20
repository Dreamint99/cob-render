# Cold Case Board — how to make one film (Case Unsealed, English, 20–25 min)

Read first: `src/usdoc/style.md` (house style + premium checklist — all of it applies), `src/usdoc/films/hanssen.py` (a finished
film in the same block format), `src/coldcase/cb_lib.py` (the helpers you write the film with), `src/coldcase/films/cb-test.py`
(a tiny board example). The visual engine is `src/coldcase/Board.tsx` layered over `src/usdoc/Engine.tsx`.
**Do not edit** `src/usdoc/*`, `src/coldcase/Board.tsx`, `src/coldcase/cb_lib.py`, `scripts/*` — if you need an engine feature,
say so in your report. Work only on your own film id (`cb-<x>`) and its files.

## The look: the detective's evidence wall
Cork board in a dark room under a desk lamp; photos and index cards pinned up as the case builds; red string links suspects,
places and clues; stamps (RULED OUT / PRIME SUSPECT / CHARGED / CONFIRMED / MATCH) slam onto cards; a CLUES nn/NN counter
fills as the case is cracked (`Board(of=N)`, `B.clue("label")`). Plus evidence-bag close-ups (`EV`), suspect files (`SUS`),
the full-screen clue tally (`CLUES`), and on-board charts (`B.chart` — time between crimes, distances, counts, odds) and the
paper timeline strip (`B.strip`). Usdoc shots stay available and should carry ~50% of the film: real photos (`P`, Ken Burns),
documents with highlighter (`PDF`/`DOC`), maps (`M`, geo "usa" or "world"; pins), stats (`S`), quotes (`Q`, real quotes only),
typed date cards (`T`), timelines (`TL`).
- **One wall per film** that grows from the cold open to the arrest. Plan its layout on paper (3600×2000 board px): e.g.
  victims/incidents along the top, the timeline strip along the bottom, suspects on the left, evidence on the right,
  the eventual culprit in the centre. Board shots move the camera between areas (`cam=[[x,y,z],[x,y,z]]`, z 0.53 = whole
  wall, 0.8–1.0 = an area, 1.3–1.7 = one card). Use `B.look(id, z)`. Keep 2–4 new items per board shot; never a static wall.
- Remove or stamp suspects as they are ruled out; the culprit's card goes up only when the investigators found him.
- `focus=[ids]` dims the rest of the wall for a beat on one link.

## Story
- 0:00–0:15 the strongest moment of the case as a hook (a concrete scene + one question). No greeting.
- Then the rest of the cold open, then `opener("CASE FILE 0N · PLACE · YEARS", "<one-line case tagline>")` (COLD CASE BOARD
  card) immediately followed by `title(...)` — both done by ~1:30.
- 5 chapters (`card("Chapter One", "...")`), each ending on a turn. A re-hook line at least every 2–3 minutes ("But the
  clue that would end it had been sitting in the file since 1974.").
- The arc is **how it was cracked**: the investigators, the dead ends, the mistakes, the clue that broke it, the arrest, the
  proof. End on the image the film opened with, one reflective line, the `end([...])` sources card, then `brand()`.
- ~3,000–3,400 words of narration (≈ 21–24 min with holds and cards). ~110 shots (2 per VO block is normal; vary it).
- Plain spoken English, short sentences, numbers as spoken, attribute anything disputed. **No invented quotes, no invented
  newspaper headlines.** Every fact is in `<id>.facts.md` with a source URL.
- Victims with dignity: name them as the public record does, never show bodies, crime-scene photos of victims, or gore; no
  graphic description of violence beyond what the story needs. Do not show victims' photos unless public domain AND widely
  published by their families or police; prefer index cards with name/age/date.
- Living people: only the convicted perpetrator and officials in their public role. Never name a living private person who
  was suspected and cleared (call them "a man", "an innocent suspect").

## Media (free only)
- Wikimedia Commons with checked licence (PD, CC0, CC BY, CC BY-SA), FBI Vault / FBI.gov, NARA, DOJ/court exhibits,
  state archives with public-domain status. `python work/usdoc/tools/commons.py search "<query>" 20` to find,
  then a manifest `work/coldcase/<id>/manifest.txt` with lines `name|File:Exact title.jpg|width(optional)` and
  `python work/usdoc/tools/fetch.py work/coldcase/<id>/manifest.txt` → `work/usdoc/raw/<name>.*` + licence in raw/meta.json.
  Names must start with your prefix (e.g. `bundy_...`). PDFs work too: `PDF("name@3", kb, hl=[HL([x0,y0,x1,y1], at, d)])`.
- Footage: optional, Commons/Internet Archive public domain only, always `label=REP` if it is not the event itself.
- Record every file's licence + author in `src/coldcase/films/<id>.sources.md` and credit it on screen (`credit=`).
- Music: Kevin MacLeod tracks only (`mu_*` in `work/coldcase/audio`, CC BY 3.0) — e.g. mu_drone_d, mu_gathering_darkness,
  mu_lightless_dawn, mu_interloper, mu_echoes_of_time, mu_dark_walk, mu_long_note_two/three/four, mu_darkest_child,
  mu_ossuary_air, mu_ossuary_turn, mu_phantom_from_space, mu_dark_fog, mu_heartbreaking, mu_unseen_horrors,
  mu_static_motion, mu_satiate_strings, mu_darkness_speaks. Cue format as in hanssen.py (`MUSIC`, `SFX`); vary the tracks per
  chapter, drop the music before reveals. SFX names: pin, string, stampslam, typewriter, bag, folder, page, tick, whoosh,
  boom_hit, boom1_far, subhum, riser, swell, static, tapehiss, rain, wind, night.
- Extra maps: country/state outlines come from `public/usdoc/<id>/geo/{world,usa}.json` (copied automatically). For a
  regional map make `work/coldcase/<id>/geo/<name>.json` the way `work/usdoc/tools/geo.cjs` does (world-atlas 10m).

## Build and QC
```
python src/coldcase/films/<id>.py
python scripts/coldcase_make.py <id> --check      # fish.audio Deep Story VO (cached), props.json, chapters.txt
node scripts/coldcase_stills.mjs <id> work/coldcase/stills/<id> shots      # one still per shot (0.5 scale)
magick montage work/coldcase/stills/<id>/*.jpg -tile 6x -geometry 480x270+3+3 -background black work/coldcase/stills/<id>-sheet.jpg
```
Look at every contact sheet yourself (Read the jpg) and fix: unreadable text, items off the wall or overlapping, empty frames,
wrong crops, repeated pictures back to back, a board shot with nothing new. Rebuild until clean. `--check` flags VO blocks
whose transcription doesn't match — re-word and rebuild those. Do NOT cloud-render or upload; the lead session does that.

## Deliverables (report them when done)
1. `src/coldcase/films/<id>.py` (+ generated `src/usdoc/films/<id>.json`), `<id>.facts.md`, `<id>.sources.md`
2. `public/usdoc/<id>/props.json` built WITH voice, `work/usdoc/<id>/chapters.txt`, a clean stills contact sheet
3. `output/Docs/<slug>.txt` in the exact format of `output/Docs/the-mole-hanssen.txt`: TITLE (+ alternatives), DESCRIPTION
   (hook paragraph, what the film covers, the Case Unsealed line, CHAPTERS with times from chapters.txt, SOURCES with URLs,
   photo/music/narration credits "Narration: synthetic voice."), HASHTAGS, TAGS (≤ 480 chars), THUMBNAIL IDEA,
   SHORTS: 1–3 candidate segments (30–59 s, start–end times in the finished film = block start times from props.json,
   hook text ≤ 8 words, what it ends on).
4. Thumbnail `output/Docs/thumb-<slug>.jpg` 1280x720 in the Courier/NORJAK style, built with the functions in
   `work/caseunsealed/thumbs_cb.py` (import them; write your own `work/coldcase/<id>/thumb.py`): background photo, the
   perpetrator's public-domain face cut out with rembg (`rembg i -m u2net_human_seg in.jpg work/caseunsealed/cut/<name>.png`)
   on the right with red glow, 2–3-word white headline, red box with yellow sub-line, red stamp, seal. Look at it.
