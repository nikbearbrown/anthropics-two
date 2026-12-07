# FACTCHECK.md — A Year of Claude Code

Every named claim checked against Anthropic's own material, read
2026-12-07:
- **A** — Anthropic, "Claude 3.7 Sonnet and Claude Code",
  https://www.anthropic.com/news/claude-3-7-sonnet — published 2025-02-24.
- **B** — Anthropic, "Introducing Claude 4",
  https://www.anthropic.com/news/claude-4 — published 2025-05-22.
- **C** — Anthropic, "Claude Code changelog",
  https://code.claude.com/docs/en/changelog — the official CHANGELOG.md,
  read 2026-12-07.
- **D** — Anthropic, "Enabling Claude Code to work more autonomously",
  https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously
  — published 2025-09-29.
- **E** — Anthropic, "Best practices for Claude Code",
  https://code.claude.com/docs/en/best-practices — current as read
  2026-12-07.
- **F** — Anthropic, "How Claude remembers your project",
  https://code.claude.com/docs/en/memory — updated 2026-12-04.
- **G** — Anthropic, "Anthropic acquires Bun as Claude Code hits $1B",
  https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone
  — November 2025.
- **H** — Third-party timeline, "Claude Code | AI Wiki",
  https://aiwiki.ai/wiki/claude_code — used only for the web launch date,
  corroborated by C's October 20, 2025 web entry.

Direct quotes below are the sources' wording. Numbers in the narration are
spoken as words ("forty-five", "a billion", "seven"); digits appear only on
screen, where the film says them aloud as words (same convention as Film 6's
"200" card and Film 4's "65%"). The "45+" chip in M05 is the only on-screen
digits in this film; the gate passes it silently (a two-character token),
and it is documented here as deliberate.

| # | Beat | Claim | Verdict | Source | Fix |
|---|---|---|---|---|---|
| 1 | B01 | February 24, 2025: Anthropic announced Claude 3.7 Sonnet and, alongside it, Claude Code — their first agentic coding tool — in a limited research preview; you could delegate substantial engineering tasks to Claude directly from the terminal | PASS | A, verbatim: "we're also introducing a command line tool for agentic coding, Claude Code. Claude Code is available as a limited research preview, and enables developers to delegate substantial engineering tasks to Claude directly from their terminal." / "introducing Claude Code—our first agentic coding tool—in a limited research preview." | "Not a chatbot that talks about your code" is the film's contrast, flagged as framing. "An agent in your terminal" paraphrases the launch post's "delegate substantial engineering tasks to Claude directly from their terminal". |
| 2 | B02 | On day one it could search and read code, edit files, write and run tests, commit and push code to GitHub, and use command-line tools — keeping you in the loop at every step | PASS | A, verbatim: "Claude Code is an active collaborator that can search and read code, edit files, write and run tests, commit and push code to GitHub, and use command line tools—keeping you in the loop at every step." | "Nothing happened behind your back" is the film's gloss of "keeping you in the loop", flagged as framing. |
| 3 | B03 | Inside Anthropic it was already indispensable for test-driven development, debugging complex issues, and large-scale refactoring; in early testing it completed tasks in a single pass that would normally take 45+ minutes of manual work | PASS | A, verbatim: "Claude Code is an early product but has already become indispensable for our team, especially for test-driven development, debugging complex issues, and large-scale refactoring. In early testing, Claude Code completed tasks in a single pass that would normally take 45+ minutes of manual work" | "The preview was rough. The promise was already there" is the film's framing; "rough" is the launch post's own "early product". The on-screen "45+" chip renders the post's "45+" figure; the narration says "forty-five minutes". |
| 4 | B04 | May 22, 2025: generally available alongside Claude 4; an extensible SDK to build your own agents on the same core agent; Claude Code on GitHub in beta, running background tasks via GitHub Actions; beta extensions for VS Code and JetBrains showing edits directly in files | PASS | B, verbatim: "Claude Code is now generally available… Claude Code now supports background tasks via GitHub Actions and native integrations with VS Code and JetBrains, displaying edits directly in your files for seamless pair programming." / "we're releasing an extensible Claude Code SDK, so you can build your own agents and applications using the same core agent as Claude Code. We're also releasing an example of what's possible with the SDK: Claude Code on GitHub, now in beta." | "Three months later" is arithmetic on the two published dates (Feb 24 → May 22). "And it brought company" is the film's framing. |
| 5 | B05 | June 2025: the SDK arrived (TypeScript and Python) and hooks were released at the end of the month; hooks run something of yours at fixed points in Claude's loop — before or after a tool call, when Claude tries to stop, when a session starts | PASS | C, June 16, 2025: "Released TypeScript SDK… Released Python SDK"; June 30, 2025: "Released hooks." E, verbatim: "Hooks run something of yours at fixed points in Claude's loop: before or after a tool call, when Claude tries to stop, when a session starts, and so on." | "Something you could build on, and something that could enforce" is the film's framing. "A rule Claude can't forget, because Claude isn't the one running it" paraphrases E's enforcement section ("Claude Code (the harness) applies itself… the outcome doesn't depend on what the model remembers or decides"). |
| 6 | B06 | July 24, 2025: custom subagents arrived — specialized agents you define yourself, running in the background, checking in only when they have to; the main conversation stays focused while independent work happens in parallel; a reviewer that never saw the conversation reads the code fresh | PASS | C, July 24, 2025: "You can now create custom subagents for specialized tasks! Run /agents to get started". E, verbatim: "To keep your main conversation focused while independent work happens in parallel, Claude delegates to subagents and checks in only when it has to." / "Getting a reviewer that hasn't seen how the code was written". | "July taught it to delegate" is the film's framing. "Specialized agents you could define yourself" paraphrases the changelog's "custom subagents for specialized tasks". |
| 7 | B07 | September 29, 2025: a new terminal, a native VS Code extension, and checkpoints for autonomous operation — hand Claude a long task and roll back if it went wrong | PASS | D, verbatim: "We're introducing several upgrades to Claude Code: a native VS Code extension, version 2.0 of our terminal interface, and checkpoints for autonomous operation." / "we're releasing a checkpointing feature to help delegate tasks to Claude Code with confidence while maintaining control." C, September 29, 2025: "New native VS Code extension"; "/rewind a conversation to undo code changes". | "September rebuilt the room it worked in" and "It was a workshop" are the film's framing. The film does not name the version number (the post's "version 2.0"), per the series rule against version numbers. "Roll back" paraphrases the post's checkpointing and the changelog's "/rewind". |
| 8 | B08 | October–November 2025: plugins (October 9), skills (October 16), Claude Code on the web (October), Claude Code for Desktop (November 24) | PASS | C, October 9, 2025: "Plugin System Released: Extend Claude Code with custom commands, agents, hooks, and MCP servers from marketplaces"; October 16, 2025: "Added support for Claude Skills"; October 20, 2025: "Claude Code Web: Support for Web -> CLI teleport"; November 24, 2025: "Introducing Claude Code for Desktop". H records the web launch itself on October 20, 2025, in research preview. | "Spread it to every surface" and "a tool you could meet anywhere" are the film's framing. The web date rests on H for the launch itself and on C for the web existing by October 20, 2025; both agree on the month. |
| 9 | B09 | February 26, 2026 — a year after launch — Claude started saving useful context to auto memory on its own; the notes live in MEMORY.md and you manage them with the memory command | PASS | C, February 26, 2026: "Claude automatically saves useful context to auto-memory. Manage with /memory". F, verbatim: "Auto memory lets Claude learn from your corrections without manual effort." | "A year after launch" is arithmetic (Feb 24, 2025 → Feb 26, 2026). "The notes Film 6 walked through" is the series callback to Film 6's B10 (the four note types, from F). "The tool that began with a fresh context every session had learned to remember" is the film's framing of F's fresh-context sentence. |
| 10 | B10 | Three habits: name the file, describe the symptom, say what "fixed" looks like up front; give Claude a check to run so pass or fail is the machine's word; watch the first minute — escape stops Claude mid-action | PASS | E, verbatim: "If you name the file, describe the symptom, and say what 'fixed' looks like up front, you usually save yourself a round of corrections later." / "If you give it something that comes back pass or fail, Claude can close that loop itself." / "No amount of configuration replaces watching the first minute… `Esc` stops Claude mid-action and keeps everything up to that point, so you can redirect without losing work." | "So pass or fail is the machine's word, not yours" is the film's gloss of the check-to-run passage, flagged as framing. "Three habits" is the film's grouping of three separate best-practices sections. |
| 11 | B10 | By November 2025, six months after general availability, Anthropic said Claude Code had reached a billion dollars in run-rate revenue | PASS | G, verbatim: "In November, Claude Code achieved a significant milestone: just six months after becoming available to the public, it reached $1 billion in run-rate revenue." | "The year had a number on it" is the film's framing. The figure is Anthropic's own, not an analyst estimate; no other adoption figure is used anywhere in the film. |
| 12 | B11 | Series map; next film is Agents That Remember (and Dream) | JUDGMENT | Series continuity from the slate; "Agents That Remember (and Dream)" is the next stop named in the series scout list. | Kept; flagged here. |
| 13 | BHTF | Your turn: start your own year — one small real task with a check, then write what it got wrong in CLAUDE.md | JUDGMENT | The film's exercise, built from E's specific-prompt and check-to-run advice and Film 6's CLAUDE.md exercise. Not stated as an exercise in any source. | Kept; flagged here as the film's framing. |

Strip-the-datable: no prices, no plan names, no "latest" claims. Model
names appear only as historical launch facts (Claude 3.7 Sonnet alongside
the preview, Claude 4 alongside general availability); no version numbers
are spoken anywhere (the September post's "version 2.0" is deliberately
not named). All capability claims are docs- or changelog-sourced and
attributed in SOURCES.md. The only adoption figure is Anthropic's own
$1B run-rate milestone (row 11). The film's labels — "the tool that now
runs the day" (BIDEA), "the promise was already there" (B03), "and it
brought company" (B04), "July taught it to delegate" (B06), "it was a
workshop" (B07), "a tool you could meet anywhere" (B08), "the year had a
number on it" (B10), and "delegate, verify, remember" (B11) — are the
film's framing of the sources' own concepts, not Anthropic's terms.
