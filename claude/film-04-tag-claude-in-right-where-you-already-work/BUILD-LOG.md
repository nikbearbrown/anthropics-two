# BUILD-LOG.md — Tag Claude In: Right Where You Already Work (Film 4, Claude at Work)

## 2026-12-04 — package authored, slate cut rendered
- Beat sheet: 16 beats, 11 body, 306 s planned (5m06s). Voice "Claude"
  (Liam, in for Bear), Kokoro `am_onyx`, Teardown register.
- Source: `VojDzHaciKQ.txt` (Anthropic Claude Tag demo — Lidia, Claude Code
  team: the shipping team, Nadia tags Claude, the PR lands, the permission
  model). Film 3 used the scheduling demo; this film is the Tag demo
  exclusively.
- Scenes: 14 Manim classes M01–M14, Claude palette, paper background set in
  every `construct()` (lesson from Muse film-01: the static gate does not
  catch a missing background — verified on rendered frames).
- Static QC gate: 0 errors, 11 warnings (all on-screen labels, series
  titles, and short phrases by design — e.g. "65%", "Claude at Work",
  "Next: The Verification Loop").
- Rendered: 16 MP3s (Kokoro am_onyx), 14 scenes at 1920×1080/24fps,
  assembled into a review cut. Frames spot-checked early/middle/late.
- Slate cut rendered: 16 MP3s + review-cut MP4 (210 s actual).
  Drive upload staged for delivery to the shared folder (MP3s + review-cut
  MP4). No media committed to the repo.

## Render fix (2026-12-04)
- First render run failed all 14 scenes: `render.py` called manim with
  `-qm -r 1920,1080`, which defaults to 30 fps, so the files landed in
  `media/videos/scenes/1080p30/` while the script looked for them in
  `1080p24/`. Fixed by adding `--fps 24` to the manim command in
  `render.py` (with a comment explaining why); re-rendered clean —
  all 14 scenes at 1080p24. The 1080p30 outputs were deleted.

## Open items
- Actual narration runtime 210 s vs 306 s planned (Kokoro speaks faster
  than script estimates); reported truthfully above.
- PACING: scene videos loop inside longer beats by design of the assembler.
- GitHub push (package: the 14 files matching the film-03 set) and Drive
  upload are staged for a main-chat turn — background turns cannot write
  to GitHub or Drive.
