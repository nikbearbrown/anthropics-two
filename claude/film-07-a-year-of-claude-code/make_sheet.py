#!/usr/bin/env python3
"""make_sheet.py — A Year of Claude Code (Film 7 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Sources: Anthropic, "Claude 3.7 Sonnet and Claude Code"
(https://www.anthropic.com/news/claude-3-7-sonnet, published 2025-02-24);
Anthropic, "Introducing Claude 4"
(https://www.anthropic.com/news/claude-4, published 2025-05-22);
Anthropic, "Enabling Claude Code to work more autonomously"
(https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously,
published 2025-09-29); Anthropic, "Anthropic acquires Bun as Claude Code
hits $1B" (https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone,
November 2025); Anthropic, "Claude Code changelog"
(https://code.claude.com/docs/en/changelog — the official CHANGELOG.md,
read 2026-12-07); Anthropic, "Best practices for Claude Code"
(https://code.claude.com/docs/en/best-practices, read 2026-12-07);
Anthropic, "How Claude remembers your project"
(https://code.claude.com/docs/en/memory, updated 2026-12-04).
Numbers are written as spoken words in the lines, per the series rule.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 16,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, we wrote the file down, so Claude would remember. But the file is only half the story. The other half is a year. One year of building with Claude Code — from a research preview in February to the tool that now runs the day. This is that year.",
        "screen": "Hook card reading 'one year of building' above a card reading 'Claude Code'.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. Research preview: a limited first release, open to a few, not to everyone. General availability: the day it opened to all. And auto memory: notes Claude saves for itself, without you writing them. Keep those three.",
        "screen": "Three term cards appear one by one: 'research preview — limited first release' / 'general availability — opened to all' / 'auto memory — saves for itself'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "It started on the twenty-fourth of February, twenty twenty-five. Anthropic announced Claude 3.7 Sonnet, and alongside it, Claude Code — their first agentic coding tool — in a limited research preview. Not a chatbot that talks about your code. An agent in your terminal, to which you could delegate substantial engineering tasks.",
        "screen": "A card reading 'February twenty twenty-five' feeds down into a card reading 'research preview'. Caption: 'first agentic coding tool'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 18,
        "act": "1",
        "voice": "Claude",
        "line": "On day one it could already do the job. Search and read code. Edit files. Write and run tests. Commit and push code to GitHub. Use command-line tools. And it kept you in the loop at every step — nothing happened behind your back.",
        "screen": "Five rows: 'search and read code' / 'edit files' / 'write and run tests' / 'commit and push code to GitHub' / 'use command-line tools'. Caption: 'kept you in the loop'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "And it was already working inside Anthropic. Their own team called it indispensable for test-driven development, for debugging complex issues, and for large-scale refactoring. In early testing, it finished tasks in a single pass that would normally take forty-five minutes of manual work. The preview was rough. The promise was already there.",
        "screen": "Three rows: 'test-driven development' / 'debugging complex issues' / 'large-scale refactoring'. Caption: 'in a single pass', with a '45+' chip.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Three months later, in May, it went generally available, alongside Claude 4. And it brought company: an extensible SDK, so you could build your own agents on the same core; Claude Code on GitHub, in beta, running background tasks through GitHub Actions; and beta extensions for VS Code and JetBrains, showing edits directly in your files.",
        "screen": "Three cards: 'SDK — build your own agents, on the same core' / 'GitHub — background tasks, in beta, GitHub Actions' / 'VS Code — edits directly in your files'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "June made it two things at once: something you could build on, and something that could enforce. The SDK arrived in June — TypeScript and Python — and at the end of the month, hooks. Hooks run something of yours at fixed points in Claude's loop: before or after a tool call, when Claude tries to stop, when a session starts. A rule Claude can't forget, because Claude isn't the one running it.",
        "screen": "Two cards: 'SDK — TypeScript, Python' vs 'hooks — before or after a tool call'. Caption: \"a rule Claude can't forget\".",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "July taught it to delegate. Custom subagents arrived on the twenty-fourth of July: specialized agents you could define yourself, running in the background and checking in only when they had to. Your main conversation stayed focused while the independent work happened in parallel — and a reviewer that never saw your conversation could read the code fresh.",
        "screen": "A card reading 'main conversation' feeds down into a card reading 'subagents'. Caption: 'checking in only when they had to'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "September rebuilt the room it worked in. A new terminal, a native VS Code extension, and checkpoints for autonomous operation — hand Claude a long task, and roll back if it went wrong. The terminal was no longer the whole story. It was a workshop.",
        "screen": "Three rows: 'a new terminal' / 'native VS Code extension' / 'checkpoints'. Caption: 'hand Claude a long task'.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "October and November spread it to every surface. Plugins arrived in October — custom commands, agents, hooks, and MCP servers from marketplaces. Skills arrived the same month — team procedures, saved as files. Claude Code came to the web in October, and to the desktop in November. The terminal agent had become a tool you could meet anywhere.",
        "screen": "Four cards: 'plugins — custom commands, from marketplaces' / 'skills — team procedures, saved as files' / 'web — in October' / 'desktop — in November'. Caption: 'a tool you could meet anywhere'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "And the year closed with memory. In February, a year after launch, Claude started saving useful context to auto memory on its own — the notes Film 6 walked through, kept without you writing them. They live in MEMORY.md, and you manage them with the memory command. The tool that began with a fresh context every session had learned to remember.",
        "screen": "A card reading 'auto memory' feeds down into a file card reading 'MEMORY.md'. Caption: 'a year after launch'.",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 26,
        "act": "3",
        "voice": "Claude",
        "line": "So what does a year of daily use actually teach? Three habits. Name the file, describe the symptom, and say what fixed looks like, up front — it saves a round of corrections. Give Claude a check to run, so pass or fail is the machine's word, not yours. And watch the first minute: escape stops Claude mid-action, so you can redirect without losing the work. The year had a number on it, too: by November, six months after general availability, Anthropic said Claude Code had reached a billion dollars in run-rate revenue.",
        "screen": "Three rows: 'name the file, describe the symptom' / 'give Claude a check to run' / 'watch the first minute'. Caption: 'a billion dollars in run-rate revenue'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "One year, in one line. Delegate, verify, remember. Ten films. Seven done. Next film: Agents That Remember (and Dream). The walking continues.",
        "screen": "Series map card: ten dots in a row, the seventh highlighted; line 'delegate, verify, remember'; caption 'Next: Agents That Remember (and Dream)'.",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. February: a research preview in the terminal. May: generally available, with an SDK and GitHub. A year of hooks, subagents, plugins, and skills. And the lesson: delegate, verify, remember.",
        "screen": "Recap card. Four lines appear one by one: 'February: a research preview' / 'May: generally available' / 'hooks, subagents, plugins and skills' / 'delegate, verify, remember'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Start your own year. Open a terminal, run claude, and give it one small real task — with a check that says pass or fail. Then write what it got wrong in CLAUDE.md. That's how the year starts.",
        "screen": "Your-turn card: 'Open a terminal.' / 'one small real task.' / 'Write what it got wrong in CLAUDE.md.'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Next film: Agents That Remember (and Dream). A Year of Claude Code. At Nik Bear Brown.",
        "screen": "Outro title card: 'A Year of Claude Code', '@NikBearBrown', and 'Next: Agents That Remember (and Dream)'.",
    },
]

if __name__ == "__main__":
    body = len([b for b in BEATS if b["act"] not in ("hook", "recap", "do_today", "outro")])
    total = sum(b["dur_s"] for b in BEATS)
    assert len(BEATS) == 16, f"expected 16 beats, got {len(BEATS)}"
    assert body == 11, f"expected 11 body beats, got {body}"
    assert all(b["voice"] == "Claude" for b in BEATS), "all beats voice Claude"
    with open("beat_sheet.json", "w") as f:
        json.dump(BEATS, f, indent=2, ensure_ascii=False)
    print(f"wrote beat_sheet.json: {len(BEATS)} beats, {body} body, {total}s planned")
