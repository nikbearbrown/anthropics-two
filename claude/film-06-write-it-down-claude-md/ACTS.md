# ACTS.md — Write It Down: CLAUDE.md (Film 6, Claude at Work)

Coverage map. Sources: Anthropic, "How Claude remembers your project"
(code.claude.com/docs/en/memory, updated 2026-12-04); Anthropic blog,
"Using CLAUDE.md files: Customizing Claude Code for your codebase"
(claude.com/blog/using-claude-md-files, published 2025-11-25);
Anthropic, "Best practices for Claude Code"
(code.claude.com/docs/en/best-practices — "Give Claude a check to run").

| Act | Beats | Covers |
|---|---|---|
| hook | BIDEA, BDEFS | The file that remembers; the three terms (CLAUDE.md, auto memory, path-scoped rule) |
| 1 — The problem | B01, B02, B03 | Every session starts fresh; the second-time rule and the hash key; what belongs in the file (and what moves out to a skill or a path-scoped rule); the `/init` starter |
| 2 — The machinery | B04, B05, B06, B07, B08 | The three scopes (project, user, local) and load order; discovery up the tree and into subdirectories, concatenated not overriding; the ~200-line target, imports, concision, no secrets; concrete beats vague; consistency — contradictions get picked arbitrarily |
| 3 — The payoff | B09, B10, B11 | The caveat: context, not enforcement — the PreToolUse hook, still Claude's call; auto memory's four note types, machine-local; the two-question test and the single most useful line (the check command); series map, next film |
| recap | BVDT | Four lines, one per movement |
| do_today | BHTF | Open CLAUDE.md, add the check command, delete one line Claude could find in the code |
| outro | BOUT | Title card, @NikBearBrown, next film |

LEFT OUT (with reason):
- The full scopes table (all load-order rows, including `.claude/rules/`
  and nested-file ordering detail) — B04 names the three scopes the docs
  list first; the table's finer rows belong to the docs, not the film.
- Auto memory's exact load cap (the first 200 lines or 25KB of
  `MEMORY.md`) — the film says "the first part of MEMORY.md loads",
  per the series rule against exact byte/character caps.
- The blog's "part of the system prompt" wording — outdated; the current
  docs say CLAUDE.md is delivered as a user message after the system
  prompt. The film uses only the docs' loading description and never
  repeats the blog's wording (see FACTCHECK.md).
- Import syntax (`@path/to/file`) and the `CLAUDE.local.md` gitignore
  mechanics in detail — named as concepts (imports don't reduce cost;
  local file kept out of source control), not taught as syntax.
- Skills in depth — named once as where multi-step procedures belong
  (B03); writing a skill is its own film, not this one.
- Model and version numbers, effort levels, permission modes — the docs
  mention them elsewhere; the film makes no claims about them.
- Pricing, plan limits, or availability — no source gives any; the film
  makes no claims beyond the docs and the blog post.

Cast per film (one look): the file itself = terracotta; the team and the
user scopes = blue; the payoff (the check command, the two-question
test) = green; the caveat and anything that isn't evidence = grey. The
colors never swap.
