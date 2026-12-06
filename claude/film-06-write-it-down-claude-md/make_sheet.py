#!/usr/bin/env python3
"""make_sheet.py — Write It Down: CLAUDE.md (Film 6 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Sources: Anthropic, "How Claude remembers your project"
(https://code.claude.com/docs/en/memory, updated 2026-12-04); Anthropic
blog, "Using CLAUDE.md files: Customizing Claude Code for your codebase"
(https://claude.com/blog/using-claude-md-files, published 2025-11-25);
Anthropic, "Best practices for Claude Code"
(https://code.claude.com/docs/en/best-practices — "Give Claude a check to
run", read 2026-12-05). Numbers are written as spoken words in the lines,
per the series rule.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 16,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, Claude wrote the code, and then the code got checked — pass or fail. But every session starts fresh. So where does what Claude learned live? Write it down. In CLAUDE.md, the file that remembers.",
        "screen": "Hook card reading 'the file that remembers' above a file card reading 'CLAUDE.md'.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 20,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. CLAUDE.md: plain-text instructions Claude reads at the start of every session. Auto memory: notes Claude learns from your corrections, without you writing them. And a path-scoped rule: instructions that load only for matching files. Keep those three.",
        "screen": "Three term cards appear one by one: 'CLAUDE.md — plain text' / 'auto memory — learns from corrections' / 'path-scoped rule — load only for matching files'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "Here's the problem. Each Claude Code session begins with a fresh context window. Nothing carries over — unless you wrote it down. CLAUDE.md files give Claude persistent instructions for a project, your workflow, or your whole organization. You write them in plain text. Claude reads them at the start of every session.",
        "screen": "A session card reading 'fresh context' feeds down into a file card reading 'CLAUDE.md'. Caption: 'Claude reads them at the start of every session'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 22,
        "act": "1",
        "voice": "Claude",
        "line": "So when do you add to it? Treat CLAUDE.md as the place you write down what you'd otherwise re-explain. Add to it when Claude makes the same mistake a second time. When a code review catches something Claude should have known. When you type the same correction you typed last session. And when a new teammate would need the same context to be productive. Catch yourself repeating an instruction, and press the hash key — it lands in the file.",
        "screen": "Four rows: 'same mistake a second time' / 'review catches something' / 'same correction, last session' / 'new teammate, same context'. Caption: 'press the hash key'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 22,
        "act": "1",
        "voice": "Claude",
        "line": "What goes in it? Keep it to facts Claude should hold in every session: build commands, conventions, project layout, and always-do rules. If an entry is a multi-step procedure, or only matters for one part of the codebase, move it to a skill or a path-scoped rule instead. And if you're starting from nothing, the init command reads your project and writes you a starter file.",
        "screen": "Four rows: 'build commands' / 'conventions' / 'project layout' / 'always-do rules'. Caption: 'move it to a skill', with a '/init' chip.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Where does the file live? Three places. The project file, CLAUDE.md, in your repo, shared with the team through source control. Your user file, in your home folder, for your personal preferences in every project. And CLAUDE.local.md, personal to this project and kept out of source control. They load broadest first, so a project instruction lands after a user instruction.",
        "screen": "Three cards: 'project — CLAUDE.md — shared with the team' / 'user — home folder — every project' / 'local — CLAUDE.local.md — kept out of source control'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "And Claude finds them all. It loads CLAUDE.md from your working directory and every directory above it, and concatenates them into context — nothing overrides. It even finds the ones in subdirectories — each one loads when Claude works in that subdirectory.",
        "screen": "Two stacked file bars, 'working directory' and 'directories above', joined by a plus; beside them a card reading 'subdirectory — loads when Claude works'. Caption: 'nothing overrides'.",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "How big? Target around two hundred lines per file. Longer files consume more context and reduce adherence — Claude follows less of what you wrote. Imports help you organize a long file, but they don't reduce its context cost, because imported files load together with the file that imports them. Keep it concise and human-readable — and never put secrets in it.",
        "screen": "A big '200' card reading 'lines per file'. Below it: 'reduce adherence', 'keep it concise', 'never put secrets in it'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Concrete beats vague, every time. Write use two-space indentation, not format code properly. Write run npm test before committing, not test your changes. Write API handlers live in the src api handlers folder, not keep files organized. If Claude can read the line and know exactly what to do, it's concrete enough.",
        "screen": "Three rows, concrete on the left, vague greyed on the right: 'two-space indentation' vs 'format code properly' / 'run npm test' vs 'test your changes' / 'src/api/handlers' vs 'keep files organized'. Caption: 'concrete beats vague'.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "And keep it consistent. If two instructions contradict each other — do it this way, do it that way — Claude may pick one arbitrarily. So review your CLAUDE.md files, the nested ones in subdirectories, and your path-scoped rules, and remove anything outdated or conflicting. A file that argues with itself teaches Claude nothing.",
        "screen": "Two cards facing off: 'do it this way' vs 'do it that way'. Captions: 'Claude may pick one arbitrarily' and 'review your CLAUDE.md files'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 22,
        "act": "3",
        "voice": "Claude",
        "line": "One caveat, and it's the big one. Claude treats CLAUDE.md as context. It isn't enforced configuration. To block an action no matter what Claude decides, use a PreToolUse hook instead. And no matter how strongly you word a line, whether Claude follows it on a given turn is still Claude's call. The more specific and concise your instructions, the more consistently Claude follows them.",
        "screen": "Two cards: 'context — isn't enforced' vs 'PreToolUse hook — to block an action'. Caption: \"still Claude's call\".",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 22,
        "act": "3",
        "voice": "Claude",
        "line": "There's a second memory, and it writes itself. Auto memory learns from your corrections without manual effort. It keeps four kinds of notes: user notes, your role and working preferences; feedback, the corrections you give Claude; project notes, the ongoing work and decisions; and reference notes, where to find information outside the project. They live on this machine only — and the first part of MEMORY.md loads at the start of every session.",
        "screen": "Four note cards: 'user — role and working preferences' / 'feedback — your corrections' / 'project — work and decisions' / 'reference — where to find information'. Captions: 'on this machine only' and 'MEMORY.md loads at the start'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 24,
        "act": "3",
        "voice": "Claude",
        "line": "Before you write anything down, two questions. Could Claude find this by reading the code? And would it actually go and look? If both are yes, leave it out. And if your repo already has a check, the single most useful line in your CLAUDE.md is the command that runs it. Ten films. Six done. Next film: A Year of Claude Code. The walking continues.",
        "screen": "Series map card: ten dots in a row, the sixth highlighted; line 'the command that runs it'; caption 'Next: A Year of Claude Code'.",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. Every session starts fresh — CLAUDE.md carries what matters across. Write it concrete, keep it short, keep it consistent. And remember: it's context, not enforcement. Write it down.",
        "screen": "Recap card. Four lines appear one by one: 'every session starts fresh' / 'write it concrete' / 'keep it short, keep it consistent' / 'context, not enforcement'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Open CLAUDE.md in your repo — or run the init command and let it draft one. Add the single most useful line: the command that runs your check. Then delete one line Claude could find by reading the code. That's the file, working.",
        "screen": "Your-turn card: 'Open CLAUDE.md.' / 'the command that runs your check.' / 'Delete one line Claude could find.'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Next film: A Year of Claude Code. Write It Down: CLAUDE.md. At Nik Bear Brown.",
        "screen": "Outro title card: 'Write It Down: CLAUDE.md', '@NikBearBrown', and 'Next: A Year of Claude Code'.",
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
