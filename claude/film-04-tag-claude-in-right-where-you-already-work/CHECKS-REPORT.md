# CHECKS-REPORT.md — Tag Claude In: Right Where You Already Work

## Static QC gate (post-authoring)
- 16 beats (11 body), 14 scene classes: 0 errors, 11 warnings.
- Warnings are all on-screen text by design (labels, series titles, the
  "65%" card, "Next: The Verification Loop", "Pick one team channel. Add
  Claude.") — no unexplained on-screen text.
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`) AND verified on extracted
  frames from the rendered scenes (corners read 246,242,232 — paper,
  modulo video compression).
- 57 on-screen Text() strings checked against the narration.

## Render verification
- 16/16 MP3s synthesized (Kokoro am_onyx), non-empty, playable.
- 14/14 scenes rendered at 1920×1080/24fps after the `--fps 24` fix
  (see BUILD-LOG.md).
- Review cut assembled: narration + visuals, beat by beat — 210 s,
  1920×1080 h264 + AAC, 6.3 MB.
- Frames extracted and visually inspected (M01 early, M07 middle, M14
  late): paper background correct, text legible, hook card and channel
  cards render as designed, no broken scenes.

## Fact check
- Every named claim checked against the Claude Tag demo transcript
  (`VojDzHaciKQ.txt`); see FACTCHECK.md. The 65% figure is a verbatim
  transcript quote attributed to Anthropic's own demo. The two JUDGMENT
  rows (the "tag it where the work lives" rule of thumb, the next-film
  pointer) are flagged as the film's framing, not transcript claims.
