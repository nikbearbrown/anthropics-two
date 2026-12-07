# CHECKS-REPORT.md — A Year of Claude Code

## Static QC gate (post-authoring)
- 16 beats (11 body), 14 scene classes: 0 errors, 0 warnings.
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`, verified by grep).
- 37 on-screen Text() strings checked against the narration.
- The M05 "45+" chip is the only on-screen digits in the film
  ("forty-five" spoken in the narration — the series convention, same as
  Film 6's "200" card). The gate passes it silently (a two-character
  token); it is documented as deliberate in BUILD-LOG.md and FACTCHECK.md.

## Render verification (2026-12-07)
- TTS: 16/16 MP3s in `audio/`, Kokoro `am_onyx`, all non-empty and
  ffprobe-readable; `audio/timings.json` total 251.1 s (per-beat:
  BIDEA 14.9, BDEFS 12.5, B01 18.0, B02 12.2, B03 18.2, B04 18.3,
  B05 18.5, B06 18.6, B07 14.1, B08 19.4, B09 18.3, B10 28.6, B11 8.6,
  BVDT 12.0, BHTF 11.5, BOUT 7.5) vs 310 s planned.
- Scene renders: 14/14 first try at 1920x1080/24fps
  (`media/videos/scenes/1080p24/`), all h264, 1920x1080, non-empty.
  No failures on first render; one targeted re-render (M03, see below).
- Review cut: `claude-film-07-a-year-of-claude-code_REVIEW_1080p.mp4`
  — 251.3 s, 1920x1080, h264 + AAC, 6,816,244 bytes (ffprobe).
- Frames inspected (23, all clean after the one fix): M01 @3.5s, M02 @11s,
  M03 @7s, M04 @11s, M05 @8s, M06 @14s, M07 @4.5s, M08 @6s, M09 @6s,
  M10 @13s, M11 @5.5s, M12 @8s, M13 @8s and @16.5s, M14 @5s, @6.5s,
  @7.4s, @8.3s, @9.0s, @11s, @13.5s, @14.6s, @15.3s, @16.1s, @20s and
  @21.9s, plus review cut @130s. Every frame's corners read
  (246, 242, 232) — paper background, not black. All text legible,
  nothing struck through by lines/arrows, nothing clipped at the edges.
  Mid-animation frames confirmed complete in later frames: M13's dots
  (7 @8s, all 10 @16.5s, 7th highlighted), M14's recap (2 lines @5s, 4
  complete @9.0s), M14's your-turn steps (2 @13.5s, 3 complete @16.1s)
  and M14's "Next:" line (mid-Write @20s, complete @21.9s).
- Defects found and fixed: one. M03's "February twenty twenty-five"
  at font 44 overflowed its card (clipped "F" and "five"); fixed by
  dropping the font to 36, re-rendering M03, and re-assembling the B01
  segment and the review cut. The stale review-cut slug from the
  film-06 template was also corrected in assemble_local.py. No other
  scenes.py changes at render.
- QC gate re-run after render: 0 errors, 0 warnings, RESULT: CLEAN.
- Nothing pushed to GitHub or uploaded to Drive at render; both are
  staged for a main-chat turn.

## Fact check
- Every named claim checked against Anthropic's own material (the
  Claude 3.7 Sonnet launch post, the Claude 4 post, the official Claude
  Code changelog, the September 2025 autonomy post, the best-practices
  docs, the memory docs, and the November 2025 $1B milestone post); see
  FACTCHECK.md. The web launch date (October 20, 2025) is the one claim
  resting partly on a third-party timeline, corroborated by the
  changelog's October 20, 2025 web entry. The 45+ figure is the launch
  post's own "45+ minutes", spoken as "forty-five minutes". No version
  numbers are spoken; no prices, plan names, or "latest" claims
  anywhere. The two JUDGMENT rows (the series map / next-film pointer,
  the your-turn exercise) are flagged as the film's framing, not source
  claims.
