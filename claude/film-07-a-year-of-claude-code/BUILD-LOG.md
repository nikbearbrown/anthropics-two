# BUILD-LOG.md — A Year of Claude Code (Film 7, Claude at Work)

## 2026-12-07 — package authored
- Beat sheet: 16 beats, 11 body, 310 s planned (5m10s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Sources: Anthropic, "Claude 3.7 Sonnet and Claude Code"
  (anthropic.com/news/claude-3-7-sonnet, published 2025-02-24); Anthropic,
  "Introducing Claude 4" (anthropic.com/news/claude-4, published
  2025-05-22); Anthropic, "Claude Code changelog"
  (code.claude.com/docs/en/changelog, read 2026-12-07); Anthropic,
  "Enabling Claude Code to work more autonomously"
  (anthropic.com/news/enabling-claude-code-to-work-more-autonomously,
  published 2025-09-29); Anthropic, "Best practices for Claude Code"
  (code.claude.com/docs/en/best-practices, read 2026-12-07); Anthropic,
  "How Claude remembers your project" (code.claude.com/docs/en/memory,
  updated 2026-12-04); Anthropic, "Anthropic acquires Bun as Claude Code
  hits $1B" (November 2025). The web launch date (October 20, 2025) rests
  on a third-party timeline corroborated by the changelog's October 20,
  2025 web entry; see FACTCHECK.md row 8. Every factual claim is sourced
  in FACTCHECK.md; the film's labels ("the tool that now runs the day",
  "delegate, verify, remember", and the other framings) are flagged as
  framing, not source terms. No version numbers are spoken anywhere (the
  September post's "version 2.0" is deliberately not named); model names
  appear only as historical launch facts.
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set in
  every `construct()` (lesson from Muse film-01: the static gate does not
  catch a missing background — verified by grep, 14 occurrences).
- Static QC gate: 0 errors, 0 warnings. The M05 "45+" chip (digits on
  screen, "forty-five" spoken in the narration) passes the gate silently
  — a two-character token — and is documented here as the deliberate
  digits convention, same as Film 6's "200" card.
- No MP3/MP4 files were written at authoring time; narration and renders
  are the render stage's work (see CLAUDE-CODE-RENDER.md).

## 2026-12-07 — render stage (slate cut)
- TTS: 16/16 MP3s synthesized with Kokoro `am_onyx` into `audio/`
  (timings in `audio/timings.json`); all non-empty and ffprobe-readable.
  Total narration audio: 251.1 s (4m11s) vs 310 s planned — Kokoro
  speaks faster than the script estimates, as in Films 5–6. Per-beat:
  BIDEA 14.9, BDEFS 12.5, B01 18.0, B02 12.2, B03 18.2, B04 18.3,
  B05 18.5, B06 18.6, B07 14.1, B08 19.4, B09 18.3, B10 28.6, B11 8.6,
  BVDT 12.0, BHTF 11.5, BOUT 7.5.
- Scenes: 14/14 rendered first try at 1920x1080/24fps into
  `media/videos/scenes/1080p24/` (render.py passes `--fps 24`; all
  files verified h264, 1920x1080, non-empty). No scene failed on first
  render. Scene durations: M01 4.2, M02 12.2, M03 8.2, M04 12.2,
  M05 9.2, M06 15.2, M07 5.2, M08 7.2, M09 7.2, M10 14.2, M11 6.2,
  M12 9.2, M13 17.2, M14 22.2 s.
- Review cut: `claude-film-07-a-year-of-claude-code_REVIEW_1080p.mp4`,
  251.3 s (ffprobe), 1920x1080, h264 + AAC, 6,816,244 bytes.
- Frame checks (23 frames inspected; 1 defect found and fixed, see
  below): M01 @3.5s, M02 @11s, M03 @7s, M04 @11s, M05 @8s, M06 @14s,
  M07 @4.5s, M08 @6s, M09 @6s, M10 @13s, M11 @5.5s, M12 @8s,
  M13 @8s and @16.5s, M14 @5s, @6.5s, @7.4s, @8.3s, @9.0s, @11s, @13.5s,
  @14.6s, @15.3s, @16.1s, @20s and @21.9s, plus review cut @130s. Every
  frame's corners read (246, 242, 232) — the paper background, not
  black. All text legible, nothing struck through by lines/arrows,
  nothing clipped at the edges, after the one fix. Mid-animation frames
  confirmed complete in later frames: M13's dots (7 visible @8s, all 10
  present @16.5s with the 7th highlighted), M14's recap lines (2 @5s,
  4 complete @9.0s), M14's your-turn steps (2 @13.5s, 3 complete @16.1s)
  and M14's "Next: Agents That Remember (and Dream)" line (mid-Write
  @20s, fully written @21.9s). The review cut @130s lands inside B06's
  segment with M08's video mid-loop (card + arrow tip) — the assembly's
  normal loop behaviour, not a defect.
- Defect found and fixed: M03's top card text "February twenty
  twenty-five" at font 44 overflowed its 8.4-wide card — the "F" and
  the final "five" were clipped at the card edges in the @7s frame.
  Fix: font 44 → 36 in scenes.py; M03 re-rendered (8.2 s, same
  duration) and the B01 segment re-assembled. Re-check frame @7s shows
  the full line inside the card with clear space on both sides. No
  other scene changed.
- Also caught during assembly: the first review cut was written with a
  stale slug (`claude-film-07-write-it-down-claude-md_REVIEW_1080p.mp4`)
  — a leftover from the film-06 template in assemble_local.py. Fixed
  the script and renamed the file to
  `claude-film-07-a-year-of-claude-code_REVIEW_1080p.mp4`; the cut was
  re-assembled after the M03 fix.
- QC gate re-run after render: 0 errors, 0 warnings, RESULT: CLEAN.
- No MP3/MP4 was pushed or uploaded anywhere; all render artifacts
  stay local in this folder.

## Open items
- GitHub push (package: the 14 files matching the film-06 set) to
  nikbearbrown/anthropics-two, path
  `claude/film-07-a-year-of-claude-code/`, plus the `claude/README.md`
  index row, and Drive upload are staged for a main-chat turn —
  background turns cannot write to GitHub or Drive.
