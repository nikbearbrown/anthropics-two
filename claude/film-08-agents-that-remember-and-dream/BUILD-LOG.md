# BUILD-LOG.md — Agents That Remember (and Dream) (Film 8, Claude at Work)

## 2026-12-07 — package authored
- Beat sheet: 16 beats, 11 body, 306 s planned (5m06s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Sources: A — Code with Claude Tokyo keynote transcript
  (`youtube-transcripts/claude/transcripts/N4efO8viXXo.txt`); B — memory
  and dreaming talk transcript
  (`youtube-transcripts/claude/transcripts/IGo225tfF2I.txt`); C — memory
  stores workshop transcript
  (`youtube-transcripts/claude/transcripts/geUv4CjPpxI.txt`); D —
  `cwc-long-running-agents/youtube/video-ideas.md`, Candidate 2 (8/10),
  the PROGRESS.md handoff. All in nikbearbrown/anthropics-two, read
  2026-12-07; local working copies at
  `~/workspace/claude-build/film-08-sources/`. Every factual claim is
  sourced in FACTCHECK.md; the film's labels ("memory is what survives
  the ending", "the handoff", "the whole loop", and the other framings)
  are flagged as framing, not source terms. No model names or version
  numbers are spoken anywhere (the keynote ASR's "Claude Mythos 5" /
  "Claude Fable 5" are not used; see SOURCES.md).
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set
  in every `construct()` (lesson from Muse film-01: the static gate does
  not catch a missing background — verified by grep, 14 occurrences).
- Static QC gate: 0 errors, 1 warning. The warning is the M05 "97%"
  chip (digits on screen, "ninety-seven" spoken in the narration): the
  gate's normalizer keeps "%", making "97%" a three-character token it
  cannot match to spoken words. It is documented here as the deliberate
  digits convention, same as Film 7's "45+" chip (which the gate passed
  silently only because "+" is not in the normalizer's kept set) and
  Film 6's "200" card. The M09 "6x" chip passes silently (a two-character
  token).
- No MP3/MP4 files were written at authoring time; narration and renders
  are the render stage's work (see CLAUDE-CODE-RENDER.md).
- Caught at authoring: the sed-derived `assemble_local.py` initially
  carried a stale review-cut slug
  (`claude-film-08-a-year-of-claude-code_REVIEW_1080p.mp4`) — the film-07
  template leaking through, the same class of catch as Film 7's own
  build log. Fixed by direct edit and verified by grep before the first
  assembly; the assembled cut carries the correct slug.

## 2026-12-07 — render stage (slate cut)
- TTS: 16/16 MP3s synthesized with Kokoro `am_onyx` into `audio/`
  (timings in `audio/timings.json`); all non-empty and ffprobe-readable.
  Total narration audio: 250.0 s (4m10s) vs 306 s planned — Kokoro
  speaks faster than the script estimates, as in Films 5–7. Per-beat:
  BIDEA 15.7, BDEFS 15.5, B01 14.3, B02 18.3, B03 19.4, B04 22.9,
  B05 18.1, B06 17.7, B07 18.9, B08 19.5, B09 15.9, B10 14.5, B11 8.8,
  BVDT 10.3, BHTF 11.7, BOUT 8.4.
- Scenes: 14/14 rendered first try at 1920x1080/24fps into
  `media/videos/scenes/1080p24/` (render.py passes `--fps 24`; all
  files verified h264, 1920x1080, non-empty). No scene failed on first
  render. Scene durations: M01 3.2, M02 14.2, M03 5.2, M04 8.2,
  M05 10.2, M06 12.2, M07 7.2, M08 9.2, M09 8.2, M10 9.2,
  M11 8.2, M12 8.2, M13 17.2, M14 22.2 s.
- Review cut: `claude-film-08-agents-that-remember-and-dream_REVIEW_1080p.mp4`,
  250.3 s (ffprobe), 1920x1080, h264 + AAC, 6,666,769 bytes.
- Frame checks (21 frames inspected, plus 2 zoom comparisons, 1 timeline
  probe frame, and 2 re-check frames after the fix; 1 defect found and
  fixed, see below): M01 @2.8s, M02 @13s, M03 @4.5s, M04 @7.5s, M05 @9.5s,
  M06 @11.5s, M07 @6.5s, M08 @8.5s, M09 @7.5s, M10 @8.5s, M11 @7.5s,
  M12 @7.5s, M13 @8s and @16.5s, M14 @5s, @9.0s, @13.5s, @16.1s, @20s and
  @21.9s, plus review cut @130s. Every frame's corners read
  (245, 243, 232) — the paper background, not black. All text legible,
  nothing struck through by lines/arrows, nothing clipped at the edges,
  after the one fix. Mid-animation frames confirmed complete in later
  frames: M13's dots (7 visible @8s, all 10 present @16.5s with the 8th
  highlighted), M14's recap lines (2 @5s, 4 complete @8.0s), M14's
  your-turn steps (2 @13.5s, 3 complete @16.1s) and M14's "Next:
  Guardrails for Long-Running Agents" line (mid-Write @20s, fully
  written @21.9s). The review cut @130s lands inside B06's segment with
  M08's video mid-loop ("duplication and fragmentat…" mid-Write) — the
  assembly's normal loop behaviour, not a defect (same as Film 7's
  review @130s).
- Defect found and fixed: the M14 outro title "Agents That Remember (and
  Dream)" at font 54 overflowed its 11.5-wide title plate — the opening
  "A" and the closing "m)" were clipped at the plate edges in the @20s
  and @21.9s frames. Same class of defect as Film 7's M03 card overflow.
  Fix: `title_card()` gained a `title_size` parameter and the M14 outro
  calls it at 44; M14 re-rendered (22.2 s, same duration) and the BVDT,
  BHTF, and BOUT segments plus the review cut re-assembled. Re-check
  frames @20s and @21.9s show the full title inside the plate with clear
  space on both sides. No other scenes.py changes at render.
- Investigated, not a defect: the M14 @9.0s frame is blank paper.
  Timeline probes at 6.0–8.0s show the recap plate with all four lines
  complete, and probes at 10.0–15.0s show the your-turn card — the 9.0s
  frame lands exactly on the seam where the recap fade-out ends and the
  your-turn fade-in begins. No content is missing; the recap's four
  lines are confirmed complete at 8.0s. Also checked: the M03 arrow
  looks small at @4.5s; a zoomed comparison against Film 7's M03 frame
  shows it identical — the short 0.7-unit arrow in the card gap, by
  design.
- QC gate re-run after render: 0 errors, 1 warning (the deliberate "97%"
  chip), RESULT: CLEAN.
- No MP3/MP4 was pushed or uploaded anywhere; all render artifacts
  stay local in this folder.

## Open items
- GitHub push (package: the 14 files matching the film-07 set) to
  nikbearbrown/anthropics-two, path
  `claude/film-08-agents-that-remember-and-dream/`, plus the
  `claude/README.md` index row, and Drive upload are staged for a
  main-chat turn — background turns cannot write to GitHub or Drive.
