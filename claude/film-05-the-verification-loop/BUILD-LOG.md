# BUILD-LOG.md — The Verification Loop: Check, Don't Trust (Film 5, Claude at Work)

## 2026-12-05 — package authored, slate cut rendered
- Beat sheet: 16 beats, 11 body, 310 s planned (5m10s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Sources: Anthropic, "Best practices for Claude Code"
  (code.claude.com/docs/en/best-practices — "Give Claude a check to run",
  read 2026-12-05), and Addy Osmani, "How the Claude Code team thinks
  about verification" (claude.dev, published 2026-11-16). Every factual
  claim is sourced in FACTCHECK.md; the "trust-then-verify gap" label
  and the "four rungs" ladder are the film's framing of the docs' own
  concepts, flagged as such.
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set in
  every `construct()` (lesson from Muse film-01: the static gate does not
  catch a missing background — verified on rendered frames).
- Static QC gate: 0 errors, 1 warning (the "90%" card: digits on screen,
  "ninety percent" in narration — same convention as Film 4's "65%").
  Three more warnings were found and fixed during authoring by rewording
  narration and on-screen text until the gate passed (see CHECKS-REPORT).
- Rendered: 16 MP3s (Kokoro am_onyx), 14 scenes at 1920×1080/24fps,
  assembled into a review cut. Frames spot-checked early/middle/late.
- Slate cut rendered: 16 MP3s + review-cut MP4 (208 s actual).
  Drive upload staged for delivery to the shared folder (MP3s + review-cut
  MP4). No media committed to the repo.

## Frame-QC fixes (2026-12-05)
- M08 (the ladder): the rung lines struck through the rung labels in the
  first render — the line and the text shared the same y. Fixed by
  moving each label above its rung and its gloss below it; re-rendered
  and re-checked on frame: no text crossed.
- M05 (the loop): the return arrow's first arc (TAU/3) dipped through
  the caption "Claude closes the loop itself". Fixed with a shallower
  arc (TAU/4, shorter chord) that clears the caption; re-rendered and
  re-checked on frame.
- M09's return arrow was checked on frame and clears its caption as
  drawn — no change.

## Open items
- Actual narration runtime 208 s vs 310 s planned (Kokoro speaks faster
  than script estimates); reported truthfully above.
- PACING: scene videos loop inside longer beats by design of the assembler.
- GitHub push (package: the 14 files matching the film-04 set) and Drive
  upload are staged for a main-chat turn — background turns cannot write
  to GitHub or Drive.
