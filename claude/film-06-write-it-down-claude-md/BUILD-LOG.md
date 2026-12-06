# BUILD-LOG.md — Write It Down: CLAUDE.md (Film 6, Claude at Work)

## 2026-12-05 — package authored
- Beat sheet: 16 beats, 11 body, 318 s planned (5m18s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Sources: Anthropic, "How Claude remembers your project"
  (code.claude.com/docs/en/memory, updated 2026-12-04); Anthropic blog,
  "Using CLAUDE.md files" (claude.com/blog/using-claude-md-files,
  published 2025-11-25); Anthropic, "Best practices for Claude Code"
  (code.claude.com/docs/en/best-practices — "Give Claude a check to
  run", read 2026-12-05). Every factual claim is sourced in
  FACTCHECK.md; the "file that remembers" label, the "second-time rule"
  framing, and the other film labels are flagged as framing, not source
  terms. The blog's outdated "part of the system prompt" wording is
  deliberately never used — the film follows the current docs' loading
  description only.
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set in
  every `construct()` (lesson from Muse film-01: the static gate does not
  catch a missing background — verified by grep, 14 occurrences).
- Static QC gate: 0 errors, 1 warning (the "200" card: digits on screen,
  "two hundred" spoken in the narration — same convention as Film 4's
  "65%" and Film 5's "90%"). No other warnings were raised.
- No MP3/MP4 files were written at authoring time; narration and renders
  are the render stage's work (see CLAUDE-CODE-RENDER.md).

## 2026-12-05 — render stage (slate cut)
- TTS: 16/16 MP3s synthesized with Kokoro `am_onyx` into `audio/`
  (timings in `audio/timings.json`); all non-empty and ffprobe-readable.
  Total narration audio: 262.0 s (4m22s) vs 318 s planned — Kokoro
  speaks faster than the script estimates, as in Film 5. Per-beat:
  BIDEA 12.8, BDEFS 14.8, B01 16.6, B02 20.5, B03 19.2, B04 19.0,
  B05 14.3, B06 19.3, B07 18.3, B08 17.5, B09 19.6, B10 21.4, B11 17.3,
  BVDT 11.1, BHTF 13.2, BOUT 7.2.
- Scenes: 14/14 rendered first try at 1920x1080/24fps into
  `media/videos/scenes/1080p24/` (render.py passes `--fps 24`; all
  files verified h264, 1920x1080, non-empty). No scene failed, no
  re-renders needed. Scene durations: M01 4.2, M02 11.2, M03 6.2,
  M04 11.2, M05 7.2, M06 14.2, M07 10.2, M08 8.2, M09 10.2, M10 8.2,
  M11 6.2, M12 17.2, M13 17.2, M14 22.2 s.
- Review cut: `claude-film-06-write-it-down-claude-md_REVIEW_1080p.mp4`,
  262.4 s (ffprobe), 1920x1080, h264 + AAC, 6,920,491 bytes.
- Frame checks (12 frames inspected, all clean — no defects, no fixes):
  M01 @2s, M05 @4s, M07 @5s, M08 @4s and @7.5s, M11 @3s, M13 @8s and
  @16.5s, M14 @11s, @20s and @21.9s, plus review cut @130s. Every
  frame's corners read (246, 242, 232) — the paper background, not
  black. All text legible, nothing struck through by lines/arrows,
  nothing clipped at the edges. M08's third caption line ("never put
  secrets in it", y=-3.1) is fully visible with clear space below it.
  Two frames caught mid-animation only, confirmed complete in later
  frames: M13's "Ten films" dots (7 visible @8s, all 10 present @16.5s
  with the 6th highlighted) and M14's "Next: A Year of Claude Code"
  line (mid-Write @20s, fully written @21.9s).
- QC gate re-run after render: 0 errors, 1 warning (the deliberate
  M08 "200" card), RESULT: CLEAN.
- No MP3/MP4 was pushed or uploaded anywhere; all render artifacts
  stay local in this folder.

## Open items
- GitHub push (package: the 14 files matching the film-05 set) and Drive
  upload are staged for a main-chat turn — background turns cannot write
  to GitHub or Drive.
