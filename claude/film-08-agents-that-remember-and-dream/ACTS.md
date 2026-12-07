# ACTS.md — Agents That Remember (and Dream) (Film 8, Claude at Work)

Coverage map. Sources: A — Code with Claude Tokyo keynote transcript
(`youtube-transcripts/claude/transcripts/N4efO8viXXo.txt`); B — memory
and dreaming talk transcript
(`youtube-transcripts/claude/transcripts/IGo225tfF2I.txt`); C — memory
stores workshop transcript
(`youtube-transcripts/claude/transcripts/geUv4CjPpxI.txt`); D —
`cwc-long-running-agents/youtube/video-ideas.md`, Candidate 2 (8/10).
All in nikbearbrown/anthropics-two, read 2026-12-07.

| Act | Beats | Covers |
|---|---|---|
| hook | BIDEA, BDEFS | Memory is what survives the ending; dreaming is what makes the memory better; the three terms (memory store, dreaming, handoff) |
| 1 — The problem | B01, B02, B03 | Sessions are isolated, nothing transfers; memory as files agents write as they work ("let it cook"); what it buys — learn task to task and agent to agent, Rakuten 97% fewer first-pass errors, WiseDocs |
| 2 — Memory in production | B04, B05, B06, B07, B08 | Scopes (read-only org-wide, read-write granular), optimistic concurrency, audit trail with attribution, standalone API; the PROGRESS.md handoff and git log as a second timeline; the limit of notes written in the moment (locally optimal, not globally optimal); dreaming as an out-of-band batch process, Harvey 6x; how a dream runs (one sub-agent per session, fact-check / enrich / deduplicate, non-destructive output store, diff with index file) |
| 3 — The payoff | B09, B10, B11 | The three composable layers (session / memory store / dreaming); outcomes — a rubric defines what good looks like, the agent iterates until it achieves it; the one line — memory, dreaming, handoff; series map, next film |
| recap | BVDT | Four lines, one per movement |
| do_today | BHTF | Attach a memory store, write notes as you work, run a dream nightly, read the diff before adopting the output store |
| outro | BOUT | Title card, @NikBearBrown, next film |

LEFT OUT (with reason):
- The keynote's harness / context / infrastructure framing in full —
  the film takes only the context half (memory, dreaming) and outcomes;
  the harness itself is Film 5's territory, not this one's.
- The 1-million context window — named in A as context, not memory;
  the film is about what survives the window, not its size.
- Model names and versions — the transcripts' "Opus 4.7" and the ASR's
  "Mythos 5 / Fable 5" are not named anywhere in the film, per the
  series rule against version numbers and the ASR caveat in SOURCES.md.
- Dreaming's token economics (~95% cache rate, minutes-to-hours runtimes,
  up to 100 sessions per dream) — C's workshop detail; the film keeps
  only the shape of a dream run, not its cost controls.
- The demo specifics (the CPU-spike / 60-second alert pattern, the event
  logistics file, retiring the old memory store) — C's workshop walkthrough
  detail; the film uses the index-file diff as the one concrete image.
- The other video-ideas candidates (evidence gating, sentinel halt,
  fresh-context evaluator, steer) — they are Film 9's guardrails, not
  this film; only Candidate 2, the PROGRESS.md handoff, belongs here.
- The Tokyo keynote's customer stories (Rakuten's two-week releases,
  Canva's mini-apps, the driver-safety dashboard) — the film uses only
  the keynote's memory / dreaming / outcomes definitions, not its demos.

Cast per film (one look): the problem and the handoff = terracotta;
memory itself (files, learning, scopes) = blue; dreaming and the payoff
(the loop closing) = green; the caveat and anything that isn't evidence
= grey. The colors never swap.
