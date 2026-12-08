# CLAUDE-CODE-RENDER.md — Guardrails for Long-Running Agents (Film 9)

Render instructions for Bear's Mac. Persona: Liam, in for Bear.
Narration: Kokoro TTS, voice `am_onyx`. Register: Teardown.

## 0. Get the files
Pull the repo and move into the film folder:

```
cd /Users/bear/Documents/CoWork/bear-textbooks/books/nikbearbrown-anthropics/claude/film-09-guardrails-for-long-running-agents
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
./art run --reel claude-film-09-guardrails-for-long-running-agents --beats <film-dir>/beat_sheet.json --scenes <film-dir>/scenes.py --audio <film-dir>/audio/
```

Spot-check: the M01 hook card above the 'five guardrails' card; the M02 three term
cards (check the guardrail card's 'not asked in the prompt' gloss fits); the M03
test-suite card feeding down into the 'passes: true' card with the arrow in the
clear gap; the M04 'The harness' head with the three ingredient rows; the M05
'Five guardrails' head with the five numbered rows; the M06 gate diagram (agent
card, hook bar, 'passes: true' label, 'denied' flipping to 'allowed' once the
'screenshot' chip appears, caption 'evidence was opened first'); the M07 loop
diagram (builder → evaluator → findings → builder, green PASS chip); the M08 two
context windows (builder's full of grey history bars, evaluator's blank except
'no build history'); the M09 tool-call timeline with the red bar after the second
box and the 'AGENT_STOP' chip above it; the M10 three-state steer (STEER.md →
OPERATOR STEERING → STEER.md.used) with both arrows reading as arrows; the M11
five chips feeding down into the 'mechanisms, not pleas' card; the M12 three payoff
rows; the M13 series map with the ninth dot lit; the M14 recap → your-turn → outro
phases transition cleanly, and the outro title fits its plate.

## 3. Final 4K master

```
./art final --reel claude-film-09-guardrails-for-long-running-agents
```

Verify: 3840×2160, runtime ≈ 256 s (4m16s, the sum of the audio), silent tail
present.

## 4. Publish
Only on Bear's explicit instruction. Never otherwise.

## Film facts
- Beats: 16 (11 body) · Runtime: 256 s (4m16s) actual, 308 s planned · Scenes: 14
- QC: 14 clean · 0 warnings · 0 errors (static gate, verified — the only
  on-screen digit is the "9" on the ninth series-map dot, which the gate
  passes silently as a one-character token; see FACTCHECK.md)
- No MP3/MP4 files are committed to the repo. Narration and renders live on
  this Mac only.
