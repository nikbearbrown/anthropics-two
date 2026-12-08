# CHECKS-REPORT.md — Guardrails for Long-Running Agents

## Static QC gate (post-authoring, re-run post-render)
- 16 beats (11 body), 14 scene classes: 0 errors, 0 warnings.
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`, verified by grep).
- 50 on-screen Text() strings checked against the narration — all pass,
  because every on-screen string was drafted to appear verbatim in its
  beat's line. The only on-screen digit is the "9" on the ninth
  series-map dot, which the gate passes silently (a one-character
  token, same as Film 8's "8").
- No model names or version numbers in `beat_sheet.json` or
  `scenes.py` (verified by grep; the only "Mythos 5" / "Fable 5"
  mentions are in `make_sheet.py`'s docstring, stating they are not
  used, and in FACTCHECK.md / SOURCES.md as the ASR caveat).

## Render verification (2026-12-08)
- TTS: 16/16 MP3s in `audio/`, Kokoro `am_onyx`, all non-empty and
  ffprobe-readable; `audio/timings.json` total 256.0 s (per-beat:
  BIDEA 17.5, BDEFS 13.8, B01 16.9, B02 15.0, B03 16.4, B04 21.4,
  B05 18.8, B06 21.2, B07 21.3, B08 20.8, B09 17.5, B10 15.4, B11 7.2,
  BVDT 11.1, BHTF 14.1, BOUT 7.6) vs 308 s planned.
- Scene renders: 14/14 first try at 1920x1080/24fps
  (`media/videos/scenes/1080p24/`), all h264, 1920x1080, non-empty.
  No failures on first render; two targeted re-renders (M06, M10, see
  below).
- Review cut: `claude-film-09-guardrails-for-long-running-agents_REVIEW_1080p.mp4`
  — 256.3 s, 1920x1080, h264 + AAC, 6,706,922 bytes (ffprobe).
- Frames inspected (21, all clean after the two fixes, plus 2 re-check
  frames and 3 review-cut probe frames): M01 @3.8s, M02 @15.5s,
  M03 @5.8s, M04 @7.8s, M05 @9.8s, M06 @6.0s and @11.8s, M07 @9.8s,
  M08 @9.8s, M09 @9.8s, M10 @7.8s, M11 @10.8s, M12 @7.8s, M13 @8s and
  @16.5s, M14 @5s, @9.0s, @13.5s, @16.1s, @20s and @21.9s, plus review
  cut @130s and @252s. Every frame's corners read (246, 242, 232) —
  paper background, not black. All text legible, nothing struck through
  by lines/arrows, nothing clipped at the edges. Mid-animation frames
  confirmed complete in later frames: M13's dots (7 @8s, all 10 @16.5s,
  9th highlighted), M14's recap (2 lines @5s, 4 complete in the BHTF
  segment @8s), M14's your-turn steps (2 @13.5s, 3 complete @16.1s)
  and M14's "Nine done. One to go: the finale" line (mid-Write @20s,
  complete @21.9s).
- Defects found and fixed: two. (1) The M06 "screenshot" chip's check
  mark poked past the chip's left edge; moved the check and text right
  so the mark sits fully inside the chip; M06 re-rendered, re-check
  frame confirms. (2) The M10 first arrow (STEER.md → OPERATOR bubble)
  rendered as a near-invisible dash at 0.6 units long; narrowed all
  three cards so both arrows are ~1.0 and ~0.9 units; M10 re-rendered,
  re-check frame confirms both arrows read as arrows. The M14 @9.0s
  blank frame was investigated and is the recap fade-out / your-turn
  fade-in seam, not a defect (same as Film 8's M14 @9.0s). The M03
  arrow is small by design, as in Film 8.
- Known slate-cut limitation (shared with Film 8): the local assembly
  loops each scene's whole video per beat, so the BVDT, BHTF, and BOUT
  segments each restart M14 from 0 — BHTF and BOUT show the recap
  again instead of the your-turn card and outro. Verified against Film
  8's own BHTF segment, which shows its recap plate at @8s. The Mac
  `./art run` assembly is the real one.
- QC gate re-run after render: 0 errors, 0 warnings, RESULT: CLEAN.
- Nothing pushed to GitHub or uploaded to Drive at render; both are
  staged for a main-chat turn.

## Fact check
- Every named claim checked against the repo's own sources (the Code
  with Claude Tokyo keynote transcript and Candidates 1, 3, 4, 05, 06
  in `cwc-long-running-agents/youtube/video-ideas.md`); see FACTCHECK.md.
  The keynote transcript is ASR: speaker surnames and the keynote's
  model names ("Mythos 5" / "Fable 5") are garbled and are not used
  anywhere in the film; no model version is named. No adoption figures
  are quoted in this film. The three JUDGMENT rows (the film's thesis,
  the five-mechanisms summary, the series map / no-Film-10-topic
  outro, and the your-turn exercise) and the film's labels are flagged
  as the film's framing, not source claims.
