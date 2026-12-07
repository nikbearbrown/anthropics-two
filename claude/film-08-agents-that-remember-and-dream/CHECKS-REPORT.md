# CHECKS-REPORT.md — Agents That Remember (and Dream)

## Static QC gate (post-authoring, re-run post-render)
- 16 beats (11 body), 14 scene classes: 0 errors, 1 warning.
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`, verified by grep).
- 30 on-screen Text() strings checked against the narration.
- The one warning is the M05 "97%" chip (digits on screen,
  "ninety-seven" spoken in the narration — the series convention, same
  as Film 7's "45+" chip and Film 6's "200" card). The gate's normalizer
  keeps "%", making "97%" a three-character token it cannot match to
  spoken words; it is documented as deliberate in BUILD-LOG.md and
  FACTCHECK.md. The M09 "6x" chip passes silently (a two-character
  token).

## Render verification (2026-12-07)
- TTS: 16/16 MP3s in `audio/`, Kokoro `am_onyx`, all non-empty and
  ffprobe-readable; `audio/timings.json` total 250.0 s (per-beat:
  BIDEA 15.7, BDEFS 15.5, B01 14.3, B02 18.3, B03 19.4, B04 22.9,
  B05 18.1, B06 17.7, B07 18.9, B08 19.5, B09 15.9, B10 14.5, B11 8.8,
  BVDT 10.3, BHTF 11.7, BOUT 8.4) vs 306 s planned.
- Scene renders: 14/14 first try at 1920x1080/24fps
  (`media/videos/scenes/1080p24/`), all h264, 1920x1080, non-empty.
  No failures on first render; one targeted re-render (M14, see below).
- Review cut: `claude-film-08-agents-that-remember-and-dream_REVIEW_1080p.mp4`
  — 250.3 s, 1920x1080, h264 + AAC, 6,666,769 bytes (ffprobe).
- Frames inspected (21, all clean after the one fix, plus 2 zoom
  comparisons, 1 timeline probe frame, and 2 re-check frames): M01 @2.8s,
  M02 @13s, M03 @4.5s, M04 @7.5s, M05 @9.5s, M06 @11.5s, M07 @6.5s,
  M08 @8.5s, M09 @7.5s, M10 @8.5s, M11 @7.5s, M12 @7.5s, M13 @8s and
  @16.5s, M14 @5s, @9.0s, @13.5s, @16.1s, @20s and @21.9s, plus review
  cut @130s. Every frame's corners read (245, 243, 232) — paper
  background, not black. All text legible, nothing struck through by
  lines/arrows, nothing clipped at the edges. Mid-animation frames
  confirmed complete in later frames: M13's dots (7 @8s, all 10 @16.5s,
  8th highlighted), M14's recap (2 lines @5s, 4 complete @8.0s), M14's
  your-turn steps (2 @13.5s, 3 complete @16.1s) and M14's "Next:" line
  (mid-Write @20s, complete @21.9s).
- Defects found and fixed: one. The M14 outro title "Agents That
  Remember (and Dream)" at font 54 overflowed its 11.5-wide plate
  (clipped "A" and "m)"); fixed by adding a `title_size` parameter to
  `title_card()` and calling the outro at 44, re-rendering M14, and
  re-assembling the BVDT, BHTF, and BOUT segments and the review cut.
  Re-check frames @20s and @21.9s show the full title inside the plate.
  The M14 @9.0s blank frame was investigated and is the recap
  fade-out / your-turn fade-in seam, not a defect. No other scenes.py
  changes at render.
- QC gate re-run after render: 0 errors, 1 warning (deliberate "97%"
  chip), RESULT: CLEAN.
- Nothing pushed to GitHub or uploaded to Drive at render; both are
  staged for a main-chat turn.

## Fact check
- Every named claim checked against the repo's own transcripts (the Code
  with Claude Tokyo keynote, the memory and dreaming talk, the memory
  stores workshop, and the PROGRESS.md handoff candidate in
  `cwc-long-running-agents/youtube/video-ideas.md`); see FACTCHECK.md.
  The transcripts are ASR: speaker surnames and the keynote's model
  names ("Mythos 5" / "Fable 5") are garbled and are not used anywhere
  in the film; "Rakutin" is Rakuten per the second transcript;
  "Opus 47" / "Sonnet 46" are Opus 4.7 / Sonnet 4.6, and no model
  version is named. The 97% (Rakuten) and six-times (Harvey) figures
  are the memory talk's own numbers, spoken as words. No version
  numbers are spoken; no prices, plan names, or "latest" claims
  anywhere. The two JUDGMENT rows (the series map / next-film pointer,
  the your-turn exercise) and the film's thesis line are flagged as the
  film's framing, not source claims.
