# SOURCES.md — The Verification Loop: Check, Don't Trust

Primary sources (both read 2026-12-05):

- Anthropic, "Best practices for Claude Code",
  https://code.claude.com/docs/en/best-practices — the "Give Claude a
  check to run" section (the loop, the five checks, the CLAUDE.md test
  command, the evidence rule), the Stop hook passage (exit code 2,
  eight blocked stops), and the `/code-review` passage (fresh subagent,
  review against your spec). Direct quotes are attributed to "the docs"
  in the narration; see FACTCHECK.md for the per-claim verdicts.
- Addy Osmani, "How the Claude Code team thinks about verification",
  https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/,
  published 2026-11-16 — the Claude Code team's own practice: ~90% of
  its code written and reviewed by Claude, the verify skill, end-to-end /
  property / differential tests, and the one-or-two vs dozens-or-hundreds
  delegation claim. Attributed to "Anthropic's own team" in the
  narration.

No captures, no sessions, no other pages. All visuals are Manim drawings
in the Claude palette; the docs appear only as paraphrased loop diagrams
and the 90% figure quoted from the team's post.
