# CHECKS-REPORT.md — The Verification Loop: Check, Don't Trust

## Static QC gate (post-authoring)
- 16 beats (11 body), 14 scene classes: 0 errors, 1 warning.
- The one warning is on-screen text by design: the "90%" card (digits on
  screen, "ninety percent" spoken in the narration — the series
  convention, same as Film 4's "65%" card).
- Three further warnings were raised during authoring and fixed before
  the final gate run, by rewording narration or on-screen text so the
  spoken line contains the on-screen words: the "PASS" card (added
  "Pass or fail." to the BIDEA line), the "the claim" card (added "not
  the claim" to the B05 line), and the M10 "never saw your reasoning"
  gloss (reworded to "isn't swayed by the reasoning", which is what the
  B08 narration says).
- Paper background: set in every `construct()` (14 occurrences of
  `self.camera.background_color = PAPER`) AND verified on extracted
  frames from the rendered scenes (corners read 246,242,232 — paper,
  modulo video compression).
- 46 on-screen Text() strings checked against the narration.

## Render verification
- 16/16 MP3s synthesized (Kokoro am_onyx), non-empty, playable;
  timings.json totals 207.9 s.
- 14/14 scenes rendered at 1920×1080/24fps (render.py passes --fps 24,
  per the Film 4 lesson).
- Review cut assembled: narration + visuals, beat by beat — 208 s,
  1920×1080 h264 + AAC, 5.8 MB.
- Frames extracted and visually inspected (M01 early, M05/M07/M08
  middle, M11/M13/M14 late, plus the final review cut at the B06 ladder
  beat): paper background correct, text legible, hook card, loop
  diagram, ladder, 90% card, series map and outro title card render as
  designed. Two frame defects were found and fixed by re-rendering the
  affected scenes (M08 rung lines striking through labels; M05 return
  arrow striking through the caption) — see BUILD-LOG.md. Final frames
  re-checked clean.

## Fact check
- Every named claim checked against Anthropic's own material (the Claude
  Code best-practices docs and the Claude Code team's verification post);
  see FACTCHECK.md. The 90% figure is the team's own "~90%", attributed
  to "Anthropic's own team" in the narration. The two JUDGMENT rows (the
  series map / next-film pointer, the your-turn exercise) are flagged as
  the film's framing, not source claims.
