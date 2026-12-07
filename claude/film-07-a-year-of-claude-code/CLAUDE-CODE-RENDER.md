# CLAUDE-CODE-RENDER.md — A Year of Claude Code (Film 7)

Render instructions for Bear's Mac. Persona: Liam, in for Bear.
Narration: Kokoro TTS, voice `am_onyx`. Register: Teardown.

## 0. Get the files
Pull the repo and move into the film folder:

```
cd /Users/bear/Documents/CoWork/bear-textbooks/books/nikbearbrown-anthropics/claude/film-07-a-year-of-claude-code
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
./art run --reel claude-film-07-a-year-of-claude-code --beats <film-dir>/beat_sheet.json --scenes <film-dir>/scenes.py --audio <film-dir>/audio/
```

Spot-check: the M01 hook card above the Claude Code card; the M02 three term
cards (check the middle card, 'general availability', fits its card); the
M03 date card feeding down into the research-preview card with the arrow in
the clear gap; the M04 five capability rows; the M05 three use rows with the
'45+' chip clear of the caption; the M06 three arrival cards; the M07 SDK
card vs hooks card; the M08 main-conversation card feeding down into the
subagents card; the M09 three rebuild rows; the M10 four surface cards; the
M11 auto-memory card feeding down into the MEMORY.md card; the M12 three
habit rows with the billion-dollar caption; the M13 series map with the
seventh dot lit; the M14 recap → your-turn → outro phases transition
cleanly.

## 3. Final 4K master

```
./art final --reel claude-film-07-a-year-of-claude-code
```

Verify: 3840×2160, runtime ≈ 310 s (5m10s, the sum of the audio), silent tail
present.

## 4. Publish
Only on Bear's explicit instruction. Never otherwise.

## Film facts
- Beats: 16 (11 body) · Runtime: 310 s (5m10s) · Scenes: 14
- QC: 14 clean · 0 warnings · 0 errors (static gate, verified)
- No MP3/MP4 files are committed to the repo. Narration and renders live on
  this Mac only.
