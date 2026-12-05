# ACTS.md — The Verification Loop: Check, Don't Trust (Film 5, Claude at Work)

Coverage map. Sources: Anthropic, "Best practices for Claude Code"
(code.claude.com/docs/en/best-practices — "Give Claude a check to run");
Addy Osmani, "How the Claude Code team thinks about verification"
(claude.dev, 2026-11-16).

| Act | Beats | Covers |
|---|---|---|
| hook | BIDEA, BDEFS | The loop that makes tagging Claude in safe; the three terms (check, loop, evidence) |
| 1 — The problem | B01, B02, B03 | Claude stops when the work looks done; without a check you become the test suite; the loop — change, run, read, fix, run again |
| 2 — The machinery | B04, B05, B06, B07, B08 | Five things that count as a check; the CLAUDE.md test command; evidence, not the claim; the four-rung ladder (prompt, goal, Stop hook, code review); the Stop hook and exit code 2; the fresh-subagent reviewer and the base-branch rules |
| 3 — The payoff | B09, B10, B11 | The Claude Code team's own practice (~90%, the verify skill); the three tests worth investing in (end-to-end, property, differential); the loop decides how much you can hand off; series map, next film |
| recap | BVDT | Four lines, one per movement |
| do_today | BHTF | Put the test command in CLAUDE.md and ask Claude to run it and show the output |
| outro | BOUT | Title card, @NikBearBrown, next film |

LEFT OUT (with reason):
- The `/verify` bundled skill in detail — named once as the team's verify
  skill (B09); the mechanics of writing one belong to a Claude Code
  tutorial, not this film.
- The commit gate (observe/enforce modes, blocked-twice rule) and the
  three-rounds rule for failing tests — real team practice from the same
  post, but a second enforcement story would crowd the ladder in Act 2.
- Flaky-test handling (don't skip, don't retry, delete and write down
  why) — same reason; it is a test-hygiene rule, not part of the loop.
- Model and version numbers, effort levels, permission modes — the docs
  mention them elsewhere; the film makes no claims about them.
- Pricing, plan limits, or availability — neither source gives any; the
  film makes no claims beyond the docs and the team post.
- The research plugin, contract review, or any plugin claims — the
  slate's FACTCHECK carry-overs apply: never "11 official plugins", no
  fixed prices, no "Mac and Windows only"; research plugin is
  `bio-research`; contract review is screening, never legal advice. None
  of these appear in this film.

Cast per film (one look): the check and the loop = terracotta; the
evidence and the reviewer = blue; pass verdicts and the payoff = green;
the claim that isn't evidence = grey. The colors never swap.
