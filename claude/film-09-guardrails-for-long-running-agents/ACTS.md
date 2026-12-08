# ACTS.md — Guardrails for Long-Running Agents (Film 9, Claude at Work)

Coverage map. Sources: A — Code with Claude Tokyo keynote transcript
(`youtube-transcripts/claude/transcripts/N4efO8viXXo.txt`); D —
`cwc-long-running-agents/youtube/video-ideas.md`, Candidates 1, 3, 4,
05, 06. All in nikbearbrown/anthropics-two, read 2026-12-08; local
working copies at `~/workspace/claude-build/film-08-sources/`.

| Act | Beats | Covers |
|---|---|---|
| hook | BIDEA, BDEFS | A long-running agent left alone needs guardrails, not pleas — five guardrails, each a mechanism; the three terms (hook, guardrail, tool boundary) |
| 1 — The problem | B01, B02, B03 | Agents run for days on a single goal and stay coherent; the done claim without proof (tests green, UI visibly broken); asking nicely in the prompt doesn't stop it; the harness — tools, environment, permission to act — is where a hook runs before every tool call; the five guardrails at a glance |
| 2 — The five guardrails | B04, B05, B06, B07, B08 | Evidence gate (PreToolUse hook denies writing `"passes": true` until a screenshot or console log was opened); build → evaluate → rebuild loop (findings become the next prompt, exit when all tests are true); fresh-context evaluator (separate process, no build history, reads the diff cold, no Write/Edit tools); kill-switch sentinel (`AGENT_STOP`, the tool boundary as the safe pause point); steer injection (`STEER.md` → `OPERATOR STEERING:` → `STEER.md.used`, the rename as delivery receipt) |
| 3 — The payoff | B09, B10, B11 | Five mechanisms, one harness — each guardrail's job in one line; what it buys (run overnight, proof in the morning, every steer logged); the one line — mechanisms, not pleas; series map, ninth dot lit, no Film 10 topic named (the finale is Bear's open call) |
| recap | BVDT | Four lines, one per movement |
| do_today | BHTF | Add one PreToolUse hook, gate one write on evidence, give the evaluator fresh context, touch AGENT_STOP once and watch the loop hold |
| outro | BOUT | Title card, @NikBearBrown, "Nine done. One to go — the finale." |

LEFT OUT (with reason):
- Film 8's memory / dreaming / PROGRESS.md content — not re-covered
  here; only BIDEA's one-line bridge ("the file, the handoff, the
  dream") points back at it.
- The keynote's context half (memory, dreaming, the 1-million context
  window) and its infrastructure half — Film 8 took the context half;
  this film takes only the harness half, and only the hook / tool-call
  part of it.
- The keynote's customer stories (Rakuten's two-week releases, Canva's
  mini-apps, the driver-safety dashboard, the Shankiro racing demo) —
  the film uses only the keynote's harness definition and its
  long-horizon-autonomy claim.
- Model names and versions — the transcripts' "Opus 4.7" and the ASR's
  "Mythos 5 / Fable 5" are not named anywhere in the film, per the
  series rule against version numbers and the ASR caveat in SOURCES.md.
- Candidate 1's exclusions (JSON schema design, multi-test
  granularity, extending the hook per test) and Candidate 3's
  exclusions (/goal vs. wrapper-script trade-offs, budget limits and
  exit strategies) — the film keeps only the mechanism of each
  guardrail, not its configuration surface.
- Candidate 05's exclusions (SIGTERM / graceful shutdown, checkpoint-
  restart) and Candidate 06's exclusions (queuing multiple steers,
  STEER.md content schema, steer vs kill-switch priority) — the film
  keeps only the sentinel and the rename protocol.
- A Film 10 topic — the finale topic is Bear's open call, still
  undecided; the outro names no next film.

Cast per film (one look): the problem and the harness = terracotta;
the evidence gate and the evaluator = blue; the loop closing and the
payoff = green; the kill switch and anything that blocks = terracotta-
red; the caveat and anything that isn't evidence = grey. The colors
never swap.
