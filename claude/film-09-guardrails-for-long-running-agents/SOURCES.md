# SOURCES.md — Guardrails for Long-Running Agents

Primary sources (all read 2026-12-08, all in repo
nikbearbrown/anthropics-two):

- **A** — Code with Claude Tokyo keynote transcript,
  `youtube-transcripts/claude/transcripts/N4efO8viXXo.txt` (31,522 bytes).
  The three ingredients (harness, context, infrastructure); "the harness
  is what gives Claude models the ability to actually do work. It
  includes tools, an environment, and the permission to act"; the
  harness's iterative ability to operate on an outcome; long-horizon
  autonomy — agents that "can run for days on a single goal and stay
  coherent"; agents that are proactive and know what to do without being
  told; outcomes as a rubric defining what good looks like, with the
  agent iterating until it achieves it. (The keynote's memory / dreaming
  / context material was Film 8's territory and is not re-used here
  beyond BIDEA's one-line bridge.)
- **D** — `cwc-long-running-agents/youtube/video-ideas.md`, Candidates 1,
  3, 4, 05, 06 — the five guardrails:
  - Candidate 1 (9/10), evidence gating: a `PreToolUse` hook denies
    writing `"passes": true` to `test-results.json` until the agent has
    opened a screenshot or console log with Read in that session; the
    gate checks only that evidence was opened first, not its content;
    the dark-mode toggle example (test suite green, agent tries
    `"passes": true`, hook denies, agent opens the screenshot showing
    the toggle working, hook allows the write).
  - Candidate 3 (8/10), build → evaluate → rebuild: the evaluator (a
    separate fresh context with no Write/Edit) checks the diff and
    evidence, returns `PASS` or a bulleted list of findings; findings
    become the builder's next session prompt; the contract file starts
    all tests `false`; the loop exits when all are `true`; the login-flow
    example (password unmasked, then no forgot-password link, then
    PASS in three iterations).
  - Candidate 4 (7/10), fresh-context evaluator: runs in a separate
    process with context that never saw the build history — no
    accumulated commit messages, no prior Reads showing "I built this";
    reads the diff cold, opens evidence, grades from a skeptical frame;
    no Write/Edit tools; returns only a verdict (`PASS` or
    `NEEDS_WORK`) plus findings; the footer-misalignment and
    dismiss-button-contrast examples.
  - Candidate 05 (8/10), kill-switch sentinel: `touch AGENT_STOP`; a
    `PreToolUse` hook checks for the sentinel file before every tool
    call and a non-zero exit blocks the call without terminating the
    process; the tool boundary — where no write has started yet — is
    the only guaranteed safe pause point; remove the file to resume, no
    restart, no lost context; the five-config-files example (operator
    stops after file 2, inspects, removes the sentinel, loop resumes
    from file 3).
  - Candidate 06 (7/10), steer injection: operator writes a directive
    to `STEER.md`; on the next tool call the hook emits its content as
    `OPERATOR STEERING:` into the agent's context and renames the file
    to `STEER.md.used`; the rename is the delivery receipt, so the
    message is never re-emitted; the `.used` file remains as a log;
    CLAUDE.md instructs the agent to treat `OPERATOR STEERING:` lines
    as higher priority than its current plan; the sidebar example
    ("Kill the sidebar, just ship the main form").
  - Candidate 2 (8/10), the PROGRESS.md handoff, was Film 8 and is not
    a source for this film.

ASR caveats (the keynote transcript is automatic speech recognition):
speaker surnames are garbled or partial ("Caitlyn Les", "Shankiro") and
are not used in the film; the keynote's model names come through as
"Claude Mythos 5" and "Claude Fable 5" and are not used in the film;
"Rakutin" is Rakuten, confirmed by the memory talk transcript; "Opus
47" / "Sonnet 46" in the memory-stores workshop transcript are Opus 4.7
/ Sonnet 4.6 — no model version is named in the film. "Cloud managed
agents" in A is the product the memory talk calls "Claude managed
agents"; the film does not name the product. No captures, no sessions,
no other pages. All visuals are Manim drawings in the Claude palette;
the sources appear only as paraphrased diagrams and the five guardrail
mechanisms quoted from D.
