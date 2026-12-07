# SOURCES.md — Agents That Remember (and Dream)

Primary sources (all read 2026-12-07, all in repo
nikbearbrown/anthropics-two):

- **A** — Code with Claude Tokyo keynote transcript,
  `youtube-transcripts/claude/transcripts/N4efO8viXXo.txt` (31,522 bytes).
  The keynote's three ingredients (harness, context, infrastructure);
  the harness's iterative ability to operate on an outcome; the 1-million
  context window; memory as agents choosing, as they work, to write
  findings and learnings to a file system for future runs to look back
  on; outcomes as a rubric defining what good looks like, with the agent
  iterating until it achieves it; dreaming as looking back over all past
  sessions to update memory and skills; the dream button kicking off a
  session for a new agent to look back on the old agents' sessions.
- **B** — Memory and dreaming talk transcript,
  `youtube-transcripts/claude/transcripts/IGo225tfF2I.txt` (15,839 bytes).
  "We recently released two features that I'm most excited about. Memory
  and dreaming." The timeline (2024 MCP; 2025 Claude Code and Agent SDK;
  later 2025 skills); memory letting agents learn task to task and agent
  to agent; Rakuten's 97% decrease in first-pass errors; WiseDocs'
  reduced common issues in document verification; memory modelled as a
  file system ("let it cook"); read-only and read-write scopes;
  optimistic concurrency control; version control, diffing, attribution;
  the standalone API with CRUD operations; the three memory-architecture
  components (storage, structure, Claude-driven processing); dreaming as
  a batch process, out of band, decoupled, in research preview; Harvey's
  six-times increase in completion rates on a legal benchmark; dreaming
  kicked off ad hoc, nightly, hourly, or by events such as the end of a
  session; the CPU-spike / 60-second alert demo pattern; "sharing memory
  that's constantly improving across agents raises the floor for every
  agent. And dreaming raises it even further."
- **C** — Memory stores workshop transcript,
  `youtube-transcripts/claude/transcripts/geUv4CjPpxI.txt` (25,386 bytes).
  Sessions are isolated — no information transfers between them. A memory
  store as a persistent filesystem-like store attached as a resource to
  sessions, readable and writable across sessions, with a read-only
  access option. A dream as an asynchronous job: a multi-agent harness
  (one sub-agent per input session, orchestrated, exhaustive by design)
  that fact-checks, enriches, and deduplicates into a new output memory
  store — non-destructive, the input store untouched, the console showing
  the diff, including a created index file with slugs. The three
  composable layers: session (one conversation thread, typically
  ephemeral), memory store (connects information between sessions),
  dreaming (organizes, enriches, improves the store over time, checks
  staleness). Dream jobs take minutes to hours; about a 95% cache rate
  is expected on dream sessions.
- **D** — `cwc-long-running-agents/youtube/video-ideas.md`, Candidate 2
  (8/10): agent-maintained handoff through PROGRESS.md and structured
  commits. Session 1 works 20 turns on form validation, writes
  PROGRESS.md (Done, In Progress, Next, Notes) and commits to git;
  Session 2 wakes up cold, reads the file, and resumes exactly where
  Session 1 stopped; git log becomes a second timeline.

ASR caveats (all three transcripts are automatic speech recognition):
speaker surnames are garbled or partial ("Caitlyn Les", "Shankiro") and
are not used in the film; the keynote's model names come through as
"Claude Mythos 5" and "Claude Fable 5" and are not used in the film;
"Rakutin" in A is Rakuten, confirmed by B; "Opus 47" / "Sonnet 46" in C
are Opus 4.7 / Sonnet 4.6, confirmed by B's "Opus 4.7" — no model
version is named in the film. "Cloud managed agents" in A and C is the
product B calls "Claude managed agents"; the film does not name the
product. No captures, no sessions, no other pages. All visuals are
Manim drawings in the Claude palette; the transcripts appear only as
paraphrased diagrams and the 97% / 6x figures quoted from B.
