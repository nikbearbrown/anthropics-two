# CLAUDE-CODE-RENDER.md — Tag Claude In: Right Where You Already Work (Film 4)

Render instructions for Bear's Mac. Persona: Liam, in for Bear.
Narration: Kokoro TTS, voice `am_onyx`. Register: Teardown.

## 0. Get the files
Pull the repo and move into the film folder:

```
cd /Users/bear/Documents/CoWork/bear-textbooks/books/nikbearbrown-anthropics/claude/film-04-tag-claude-in-right-where-you-already-work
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
./art run --reel claude-film-04-tag-claude-in-right-where-you-already-work --beats <film-dir>/beat_sheet.json --scenes <film-dir>/scenes.py --audio <film-dir>/audio/
```

Spot-check: the M01 @Claude chip landing in the thread; the M04 channel
thread with Nadia's tag and Claude's rows; the M07 greyed Drive card beside
the Claude account card; the M09 locked door between the legal card and the
code card; the M11 big 65% card; the M13 series map with the fourth dot lit;
the M14 recap → your-turn → outro phases transition cleanly.

## 3. Final 4K master

```
./art final --reel claude-film-04-tag-claude-in-right-where-you-already-work
```

Verify: 3840×2160, runtime ≈ 306 s (5m06s, the sum of the audio), silent tail
present.

## 4. Publish
Only on Bear's explicit instruction. Never otherwise.

## Film facts
- Beats: 16 (11 body) · Runtime: 306 s (5m06s) · Scenes: 14
- QC: 14 clean · 0 warnings · 0 errors (static gate, verified)
- No MP3/MP4 files are committed to the repo. Narration and renders live on
  this Mac only.
