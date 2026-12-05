#!/usr/bin/env python3
"""make_sheet.py — The Verification Loop: Check, Don't Trust (Film 5 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Sources: Anthropic, "Best practices for Claude Code"
(https://code.claude.com/docs/en/best-practices — "Give Claude a check to
run", read 2026-12-05), and Addy Osmani, "How the Claude Code team thinks
about verification" (https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/,
published 2026-11-16). Numbers are written as spoken words in the lines,
per the series rule.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 14,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, we tagged Claude into the channel, and it did the work where the work lives. This one is the loop that makes that safe. Claude writes the code — and then the code gets checked. Not trusted. Pass or fail. Checked.",
        "screen": "Hook card reading 'check, don't trust'. A code card feeds into a check card; the check card stamps PASS.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. A check: something that comes back pass or fail. The loop: change, run the check, read the output, fix, run again. The evidence: the command it ran and its output — not the claim that it worked. Keep those three.",
        "screen": "Three term cards appear one by one: 'check — comes back pass or fail' / 'the loop — change, run, read, fix, run again' / 'the evidence — the command and its output'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "Here's the problem, in the docs' own words. Claude stops when the work looks done. If it has nothing to run that tells it whether the work actually is done, looks done is all it has to go on. The code looks finished. It might not be.",
        "screen": "A code card stamped 'looks done' with a question mark beside it. Caption: 'Claude stops when the work looks done'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "And without a check, you become the test suite. Every mistake sits there until you happen to notice it. That's the trust-then-verify gap: you trusted the output first, and the verifying never happened.",
        "screen": "A card reading 'you become the test suite' with a row of hidden mistakes under it. Caption: 'every mistake sits there'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "So give it something that comes back pass or fail, and Claude closes the loop itself. It makes the change, runs the check, and if something broke it reads the output and fixes it before running the check again. Change, run, read, fix, run again.",
        "screen": "A loop of five nodes with arrows: 'change' → 'run' → 'read' → 'fix' → 'run'. Caption: 'Claude closes the loop itself'.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "What counts as a check? A test file. A build's exit code. A linter. A script that diffs the output against a fixture. A screenshot next to the mockup. And if your repo already has one, the single most useful line in your CLAUDE.md is the command that runs it.",
        "screen": "Five check rows: 'test file' / 'exit code' / 'linter' / 'a script that diffs' / 'screenshot'. Caption: 'the command that runs it'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Whichever check you use, ask for evidence, not the claim. The command it ran and its output, or the screenshot. All tests pass on its own tells you very little — and reading the output is faster than rerunning the check yourself.",
        "screen": "Two cards side by side: 'the claim — all tests pass' (greyed) vs 'the evidence — the command and its output'. Caption: 'ask for evidence'.",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "How strict should the check be? Four rungs. In the prompt, Claude decides: run the tests and keep going until they pass. A goal: a separate model checks after every turn. A Stop hook: the harness enforces it. And code review: a fresh subagent that never saw your reasoning.",
        "screen": "A ladder with four rungs: 'prompt — Claude decides' / 'goal — a separate model checks' / 'Stop hook — the harness enforces' / 'code review — a fresh subagent'. Caption: 'four rungs'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "The Stop hook is the rung where the model stops deciding. When Claude tries to end its turn, the hook runs your script — and if the script exits with code two, Claude goes back to work with the errors in hand. Eight blocked stops in a row and Claude Code overrides it, so the loop can end.",
        "screen": "A 'Stop hook' card with a big '2' chip and an 'exit code' label; an arrow loops back to the code card. Caption: 'eight blocked stops in a row'.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "And the reviewer should be someone who didn't write the code. Code review reads the diff in a fresh subagent — it isn't swayed by the reasoning that produced the code. Point it at your spec, not a bug hunt. And the check can never judge itself: the rules it reads come from the base branch, never from the pull request's changes.",
        "screen": "Two cards: 'fresh subagent — isn't swayed by the reasoning' and 'the rules — come from the base branch'. Caption: 'never from the pull request's changes'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "This isn't theory — it's how Anthropic's own team works. On the Claude Code team, the vast majority of the code — about ninety percent — is written and reviewed by Claude. Their verify skill starts the app and drives it end to end, and that is how they test nearly all changes.",
        "screen": "A big '90%' card: 'of the Claude Code team's code' — 'written and reviewed by Claude'. Caption: 'verify skill — end to end'.",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 22,
        "act": "3",
        "voice": "Claude",
        "line": "Three tests are worth investing in. End-to-end first: a real user flow, hard to fool — either the whole feature works or it doesn't. Property tests: a rule that must always hold, tried against thousands of inputs. Differential tests: the old system and the new one, same inputs — any difference is a bug.",
        "screen": "Three test cards: 'end-to-end — hard to fool' / 'property — thousands of inputs' / 'differential — same inputs'. Caption: 'three tests worth investing in'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "And the loop decides how much you can hand off. Without it, you can run one or two Claudes at a time, because you're checking everything yourself. With it, dozens or hundreds in parallel. Ten films. Five done. Next film: A Year of Claude Code. The walking continues.",
        "screen": "Series map card: ten dots in a row, the fifth highlighted; caption 'Next: A Year of Claude Code'.",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. Looks done is not done — a check comes back pass or fail. Ask for evidence, not the claim. And the loop decides how much you can hand off. Check, don't trust.",
        "screen": "Recap card. Four lines appear one by one: 'looks done is not done' / 'a check comes back pass or fail' / 'evidence, not the claim' / 'the loop decides how much you can hand off'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Pick one repo where Claude works. Put the test command in CLAUDE.md — the command that runs the check. Then ask Claude to run it and show you the output. If it fails, it fixes and runs again. That's the loop, working.",
        "screen": "Your-turn card: 'Pick one repo. Put the test command in CLAUDE.md.' Below it: 'Ask Claude to run it — and show you the output.'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Next film: A Year of Claude Code. The Verification Loop. At Nik Bear Brown.",
        "screen": "Outro title card: 'The Verification Loop', '@NikBearBrown', and 'Next: A Year of Claude Code'.",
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
