# BUILD-LOG.md — Guardrails for Long-Running Agents (Film 9, Claude at Work)

## 2026-12-08 — package authored
- Beat sheet: 16 beats, 11 body, 308 s planned (5m08s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Sources: A — Code with Claude Tokyo keynote transcript
  (`youtube-transcripts/claude/transcripts/N4efO8viXXo.txt`), the harness
  half only (tools / environment / permission to act; long-horizon
  autonomy); D — `cwc-long-running-agents/youtube/video-ideas.md`,
  Candidates 1 (9/10), 3 (8/10), 4 (7/10), 05 (8/10), 06 (7/10), the
  five guardrails. All in nikbearbrown/anthropics-two, read 2026-12-08;
  local working copies at `~/workspace/claude-build/film-08-sources/`.
  Every factual claim is sourced in FACTCHECK.md; the film's labels
  ("guardrails, not pleas", "each one a mechanism", "the harness holds
  the line", and the other framings) are flagged as framing, not source
  terms. No model names or version numbers are spoken anywhere (the
  keynote ASR's "Claude Mythos 5" / "Claude Fable 5" are not used; see
  SOURCES.md). No Film 10 topic is named anywhere — the finale topic is
  Bear's open call, still undecided; the outro says only "Nine done.
  One to go — the finale."
- Series map: ten dots, the ninth highlighted — the same ten-dot map as
  Film 8 (eighth lit), advanced one. The brief's "nine dots" phrasing
  was read as "the ninth dot": nine dots would contradict the narration
  ("Ten films. Nine done. One to go") and the series' ten-film frame.
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set
  in every `construct()` (lesson from Muse film-01: the static gate does
  not catch a missing background — verified by grep, 14 occurrences).
- Static QC gate: 0 errors, 0 warnings. The beat lines were drafted so
  every on-screen string appears verbatim in its beat's narration — the
  only on-screen digit is the "9" on the ninth series-map dot, which
  the gate passes silently (a one-character token, same as Film 8's
  "8").
- Caught at authoring: the sed-derived `assemble_local.py` initially
  carried a stale review-cut slug
  (`claude-film-09-agents-that-remember-and-dream_REVIEW_1080p.mp4`) —
  the film-08 template leaking through, the same class of catch as Film
  8's own build log. Fixed by direct edit and verified by grep before
  the first assembly; the assembled cut carries the correct slug.

## 2026-12-08 — render stage (slate cut)
- TTS: 16/16 MP3s synthesized with Kokoro `am_onyx` into `audio/`
  (timings in `audio/timings.json`); all non-empty and ffprobe-readable.
  Total narration audio: 256.0 s (4m16s) vs 308 s planned — Kokoro
  speaks faster than the script estimates, as in Films 5–8. Per-beat:
  BIDEA 17.5, BDEFS 13.8, B01 16.9, B02 15.0, B03 16.4, B04 21.4,
  B05 18.8, B06 21.2, B07 21.3, B08 20.8, B09 17.5, B10 15.4, B11 7.2,
  BVDT 11.1, BHTF 14.1, BOUT 7.6.
- Scenes: 14/14 rendered first try at 1920x1080/24fps into
  `media/videos/scenes/1080p24/` (render.py passes `--fps 24`; all
  files verified h264, 1920x1080, non-empty). No scene failed on first
  render. Scene durations: M01 4.2, M02 16.2, M03 6.2, M04 8.2,
  M05 10.2, M06 12.2, M07 10.2, M08 10.2, M09 10.2, M10 8.2,
  M11 11.2, M12 8.2, M13 17.2, M14 22.2 s.
- Review cut: `claude-film-09-guardrails-for-long-running-agents_REVIEW_1080p.mp4`,
  256.3 s (ffprobe), 1920x1080, h264 + AAC, 6,706,922 bytes.
- Frame checks (21 frames inspected, plus 2 re-check frames after the
  fixes, plus 3 review-cut probe frames; 2 defects found and fixed, see
  below): M01 @3.8s, M02 @15.5s, M03 @5.8s, M04 @7.8s, M05 @9.8s,
  M06 @6.0s and @11.8s, M07 @9.8s, M08 @9.8s, M09 @9.8s, M10 @7.8s,
  M11 @10.8s, M12 @7.8s, M13 @8s and @16.5s, M14 @5s, @9.0s, @13.5s,
  @16.1s, @20s and @21.9s, plus review cut @130s and @252s. Every
  frame's corners read (246, 242, 232) — the paper background, not
  black. All text legible, nothing struck through by lines/arrows,
  nothing clipped at the edges, after the two fixes. Mid-animation
  frames confirmed complete in later frames: M13's dots (7 visible @8s,
  all 10 present @16.5s with the 9th highlighted), M14's recap lines (2
  @5s, 4 complete in the BHTF segment @8s), M14's your-turn steps (2
  @13.5s, 3 complete @16.1s) and M14's "Nine done. One to go: the
  finale" line (mid-Write @20s, fully written @21.9s). The review cut
  @130s lands inside B06's segment with M08's video mid-loop (the
  assembly's normal loop behaviour, not a defect — same as Film 8's
  review @130s).
- Defects found and fixed (2):
  1. M06: the check mark in the "screenshot" chip poked past the chip's
     left edge — the check's left arm crossed the chip border. Fix:
     moved the check from x=-1.35 to x=-1.2 and the "screenshot" text
     from x=-0.1 to x=0.05, so the whole mark sits inside the chip.
     M06 re-rendered (12.2 s, same duration); re-check frame confirms
     the check fully inside the chip.
  2. M10: the first arrow (STEER.md → OPERATOR bubble) rendered as a
     near-invisible dash — a 0.6-unit arrow is too short for a shaft
     plus head. Same class as Film 8's M03 small arrow, but that one
     still read as an arrow; this one did not. Fix: narrowed all three
     cards (left 3.6→3.4, bubble 3.4→3.0, right 3.8→3.6) and shortened
     the "STEER.md.used" text to font 24, so both arrows are ~1.0 and
     ~0.9 units long. M10 re-rendered (8.2 s, same duration); re-check
     frame confirms both arrows read as arrows. Lesson recorded in
     scenes.py: a 0.6-unit arrow renders as a stub.
- Investigated, not a defect: the M14 @9.0s frame is blank paper.
  Same as Film 8's M14 @9.0s — the frame lands exactly on the seam
  where the recap fade-out ends and the your-turn fade-in begins. The
  recap's four lines are confirmed complete in the BHTF segment @8s.
  Also the M03 arrow looks small at @5.8s; it is the same short
  0.7-unit arrow in the card gap as Film 8's M03, by design, and it
  reads as an arrow.
- Known slate-cut limitation (shared with Film 8, not a defect in this
  film): the local assembly loops each scene's whole video per beat, so
  the BVDT, BHTF, and BOUT segments each restart M14 from 0 — the
  BHTF and BOUT segments show the recap again instead of the your-turn
  card and the outro. Verified against Film 8's own segments: Film 8's
  BHTF segment likewise shows its recap plate at @8s. The Mac
  `./art run` assembly is the real one; the slate cut is for review.
- QC gate re-run after render: 0 errors, 0 warnings, RESULT: CLEAN.
- No MP3/MP4 was pushed or uploaded anywhere; all render artifacts
  stay local in this folder.

## Open items
- GitHub push (package: the 14 files matching the film-08 set) to
  nikbearbrown/anthropics-two, path
  `claude/film-09-guardrails-for-long-running-agents/`, plus the
  `claude/README.md` index row, and Drive upload are staged for a
  main-chat turn — background turns cannot write to GitHub or Drive.
