# CHECKS-REPORT.md — Write It Down: CLAUDE.md

## Static QC gate (post-authoring)
- 16 beats (11 body), 14 scene classes: 0 errors, 1 warning.
- The one warning is on-screen text by design: the "200" card (digits on
  screen, "two hundred" spoken in the narration — the series
  convention, same as Film 4's "65%" card and Film 5's "90%" card).
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`, verified by grep).
- 45 on-screen Text() strings checked against the narration.

## Render verification (2026-12-05)
- TTS: 16/16 MP3s in `audio/`, Kokoro `am_onyx`, all non-empty and
  ffprobe-readable; `audio/timings.json` total 262.0 s (per-beat:
  BIDEA 12.8, BDEFS 14.8, B01 16.6, B02 20.5, B03 19.2, B04 19.0,
  B05 14.3, B06 19.3, B07 18.3, B08 17.5, B09 19.6, B10 21.4, B11 17.3,
  BVDT 11.1, BHTF 13.2, BOUT 7.2) vs 318 s planned.
- Scene renders: 14/14 first try at 1920x1080/24fps
  (`media/videos/scenes/1080p24/`), all h264, 1920x1080, non-empty.
  No failures, no re-renders.
- Review cut: `claude-film-06-write-it-down-claude-md_REVIEW_1080p.mp4`
  — 262.4 s, 1920x1080, h264 + AAC, 6,920,491 bytes (ffprobe).
- Frames inspected (12, all clean): M01 @2s, M05 @4s, M07 @5s,
  M08 @4s and @7.5s, M11 @3s, M13 @8s and @16.5s, M14 @11s, @20s and
  @21.9s, review cut @130s. Every frame's corners read (246, 242, 232)
  — paper background, not black. All text legible, nothing struck
  through by lines/arrows, nothing clipped at the edges. M08's third
  caption line ("never put secrets in it", y=-3.1) is fully visible
  with clear space below it. Two mid-animation frames confirmed
  complete in later frames: M13's dots (7 @8s, all 10 @16.5s, 6th
  highlighted) and M14's "Next: A Year of Claude Code" (mid-Write
  @20s, complete @21.9s).
- Defects found and fixed: none. No scenes.py changes at render.
- QC gate re-run after render: 0 errors, 1 warning (the deliberate
  M08 "200" card), RESULT: CLEAN.
- Nothing pushed to GitHub or uploaded to Drive at render; both are
  staged for a main-chat turn.

## Fact check
- Every named claim checked against Anthropic's own material (the memory
  docs, the CLAUDE.md blog post, and the Claude Code best-practices
  docs); see FACTCHECK.md. The 200-line figure is the memory docs' own
  "target under 200 lines", spoken as "around two hundred lines". The
  blog-vs-docs wording conflict is flagged in FACTCHECK.md row 15 and
  the blog's outdated wording appears nowhere in the narration. The two
  JUDGMENT rows (the series map / next-film pointer, the your-turn
  exercise) are flagged as the film's framing, not source claims.
