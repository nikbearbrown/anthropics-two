# CLAUDE-CODE-RENDER.md — Agents That Remember (and Dream) (Film 8)

Render instructions for Bear's Mac. Persona: Liam, in for Bear.
Narration: Kokoro TTS, voice `am_onyx`. Register: Teardown.

## 0. Get the files
Pull the repo and move into the film folder:

```
cd /Users/bear/Documents/CoWork/bear-textbooks/books/nikbearbrown-anthropics/claude/film-08-agents-that-remember-and-dream
```

(Adjust the local path to wherever you pulled nikbearbrown/anthropics.)

## 1. Narration (Kokoro, am_onyx)
For each of the 16 beats in `beat_sheet.json`, synthesize the beat's `line`
field exactly as written → one MP3 per beat:

```
audio/BIDEA.mp3  audio/BDEFS.mp3
audio/B01.mp3  audio/B02.mp3  audio/B03.mp3  audio/B04.mp3  audio/B05.mp3
audio/B06.mp3  audio/B07.mp3  audio/B08.mp3  audio/B09.mp3  audio/B10.mp3
audio/B11.mp3
audio/BVDT.mp3  audio/BHTF.mp3  audio/BOUT.mp3
```

Notes: numbers are already written as spoken words — do not convert them back
to digits. Liam persona, Teardown register, read straight. Verify 16 files,
all non-empty.

## 2. Review cut
From the brutalist.art toolkit directory:

```
./art run --reel claude-film-08-agents-that-remember-and-dream --beats <film-dir>/beat_sheet.json --scenes <film-dir>/scenes.py --audio <film-dir>/audio/
```

Spot-check: the M01 hook card above the 'and dream' card; the M02 three term
cards (check the handoff card's three gloss lines fit); the M03 session-one
card feeding down into the session-two card with the arrow in the clear gap;
the M04 three write/read rows; the M05 three learning rows with the '97%'
chip clear of the caption; the M06 three scope cards; the M07 PROGRESS.md
card (four sections inside) feeding down into the session-two card; the M08
three failure rows with the long 'locally optimal' caption; the M09 three
property rows with the '6x' chip; the M10 three mechanism rows with the
'input store is never touched' caption; the M11 three layer bars with arrows
in the gaps; the M12 three loop rows; the M13 series map with the eighth dot
lit; the M14 recap → your-turn → outro phases transition cleanly.

## 3. Final 4K master

```
./art final --reel claude-film-08-agents-that-remember-and-dream
```

Verify: 3840×2160, runtime ≈ 250 s (4m10s, the sum of the audio), silent tail
present.

## 4. Publish
Only on Bear's explicit instruction. Never otherwise.

## Film facts
- Beats: 16 (11 body) · Runtime: 250 s (4m10s) actual, 306 s planned · Scenes: 14
- QC: 14 clean · 1 warning · 0 errors (static gate, verified — the warning
  is the deliberate "97%" chip, see FACTCHECK.md row 5)
- No MP3/MP4 files are committed to the repo. Narration and renders live on
  this Mac only.
