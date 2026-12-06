# SOURCES.md — Write It Down: CLAUDE.md

Primary sources (all read 2026-12-05):

- **A** — Anthropic, "How Claude remembers your project",
  https://code.claude.com/docs/en/memory — updated 2026-12-04. The
  memory docs: fresh context each session; the CLAUDE.md definition;
  the second-time rule; what belongs in the file; the three scopes and
  load order; discovery up the tree and into subdirectories; the
  ~200-line target and imports; concrete-beats-vague examples; the
  consistency rule; the context-not-enforcement caveat; auto memory's
  four note types and machine-local storage.
- **B** — Anthropic blog, "Using CLAUDE.md files: Customizing Claude
  Code for your codebase",
  https://claude.com/blog/using-claude-md-files — published 2025-11-25,
  no individual byline. The hash key (`#`) for accumulating
  instructions and the `/init` command; what the file can document;
  keep it concise and human-readable; resist the comprehensive file;
  no sensitive information. NOTE: the blog's "part of the system
  prompt" wording is outdated — the current docs (A) say CLAUDE.md is
  delivered as a user message after the system prompt. The film uses
  only the docs' loading description and never repeats the blog's
  wording; see FACTCHECK.md.
- **C** — Anthropic, "Best practices for Claude Code",
  https://code.claude.com/docs/en/best-practices — current as read
  2026-12-05. The "Give Claude a check to run" section: every line
  takes a little attention on every task; the two-question test; the
  single most useful line (the check command); "still Claude's call".

No captures, no sessions, no other pages. All visuals are Manim drawings
in the Claude palette; the docs appear only as paraphrased diagrams and
the 200 figure quoted from the memory docs.
