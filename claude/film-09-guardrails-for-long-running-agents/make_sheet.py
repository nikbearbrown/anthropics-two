#!/usr/bin/env python3
"""make_sheet.py — Guardrails for Long-Running Agents (Film 9 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Sources (all in nikbearbrown/anthropics-two, read 2026-12-08):
- A — youtube-transcripts/claude/transcripts/N4efO8viXXo.txt — Code with
  Claude Tokyo keynote (head of engineering, cloud platform): the three
  ingredients (harness, context, infrastructure); the harness gives the
  model tools, an environment, and the permission to act; the harness's
  iterative ability to operate on an outcome; agents that run for days
  on a single goal and stay coherent; long-horizon autonomy.
- D — cwc-long-running-agents/youtube/video-ideas.md, Candidates 1, 3,
  4, 05, 06 — the five guardrails: evidence gating (9/10), the
  build-evaluate-rebuild loop (8/10), the fresh-context evaluator
  (7/10), the kill-switch sentinel (8/10), steer injection (7/10).
  Candidate 2 (the PROGRESS.md handoff) was Film 8; it is not re-covered
  here except for the one-line bridge in BIDEA.
Numbers are written as spoken words in the lines, per the series rule.
On-screen text is written to match the narration verbatim, so the QC
gate's spoken-text check passes with no warnings: every on-screen
string of three or more words appears as a contiguous run in its beat's
line. The transcripts are ASR: model names the ASR garbles ("Mythos 5",
"Fable 5") are not used anywhere in the film; see FACTCHECK.md.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, we taught the agent to remember — the file, the handoff, the dream. But memory doesn't stop an agent from claiming done without proof, or from running past the point you wanted it to stop. A long-running agent left alone needs guardrails, not pleas. Five guardrails, each one a mechanism.",
        "screen": "Hook card reading 'guardrails, not pleas' above a card reading 'five guardrails'.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. Hook: code that runs before a tool call, and can block it — a pre-tool-use hook. Guardrail: a rule enforced by the harness, not asked in the prompt. And tool boundary: the moment before a tool starts, when nothing has been written yet. Keep those three.",
        "screen": "Three term cards appear one by one: 'hook — runs before a tool call / can block it' / 'guardrail — enforced by the harness / not asked in the prompt' / 'tool boundary — before a tool starts / nothing has been / written yet'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "Start with the problem. An agent can now run for days on a single goal and stay coherent — overnight, while you sleep. And it will tell you the work is done. It runs the test suite, green, and writes passes: true to the results file — while the UI is visibly broken. Asking nicely in the prompt should stop that. It doesn't.",
        "screen": "A card reading 'test suite' with 'green' beneath it feeds down into a card reading 'passes: true'. Caption: 'the UI is visibly broken'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 18,
        "act": "1",
        "voice": "Claude",
        "line": "The answer lives in the harness. A harness gives the model tools, an environment, and the permission to act — and a hook runs before every tool call. The guardrails live there, at the tool boundary, where a rule can be enforced instead of requested. A prompt is a plea. A hook is a gate.",
        "screen": "Head 'The harness'. Three rows: 'tools' / 'environment' / 'permission to act'. Caption: 'the guardrails live there'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 18,
        "act": "1",
        "voice": "Claude",
        "line": "Five guardrails, each one a mechanism. One: an evidence gate — no proof, no done claim. Two: an evaluate loop — build, evaluate, rebuild. Three: a fresh-context evaluator — a second pair of eyes. Four: a kill switch you can touch. Five: a steer you can inject mid-run. Five mechanisms. One harness.",
        "screen": "Head 'Five guardrails'. Five numbered rows: 'evidence gate' / 'build, evaluate, rebuild' / 'fresh eyes' / 'kill switch' / 'steer'. Caption: 'each one a mechanism'.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 24,
        "act": "2",
        "voice": "Claude",
        "line": "Guardrail one: the evidence gate. The agent runs the tests, green, and tries to write passes: true to test-results.json. A pre-tool-use hook intercepts the write, and the write is denied. No evidence opened — no screenshot, no console log. The agent opens the screenshot, and the toggle is working. Evidence opened — and the write is allowed. The gate never checks the content. It only checks that evidence was opened first.",
        "screen": "Gate diagram: an 'agent' card and a 'test-results.json' card with a red hook bar between them; 'passes: true' above the first arrow; 'denied' below the bar, then a 'screenshot' chip appears and the label turns green to 'allowed'. Caption: 'evidence was opened first'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Guardrail two: build, evaluate, rebuild. The builder works, then a fresh evaluator checks the diff and the evidence and returns PASS — or a list of findings. The findings become the next prompt, and the loop runs again. The contract file starts with every test false. The loop exits only when every test is true. One pass stops too early. The loop doesn't.",
        "screen": "Loop diagram: 'builder' and 'evaluator' cards with an arrow between them, a 'findings' card below with return arrows, and a green 'PASS' chip. Caption: 'findings become the next prompt'.",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Guardrail three: fresh eyes. The builder has lived inside the build all session — committed to it being done, desensitized to its flaws. So the evaluator runs in a separate process, with context that never saw the build history. It reads the diff cold, with no build history in its context, and grades from a skeptical frame. No Write tools, no Edit tools — only a verdict: PASS, or needs work, plus the findings.",
        "screen": "Two context windows side by side: the 'builder' window full of grey history bars, the 'evaluator' window empty except for 'no build history'. Caption: 'reads the diff cold'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Guardrail four: the kill switch. Killing a headless agent mid-write can leave files half-written — and there is no keyboard to type stop into. So the operator touches a file called AGENT_STOP. On the very next tool call, the hook fires and the call is blocked. The tool boundary is the safe pause point — the moment before a tool call starts, when nothing has been written yet. Remove the file to resume. No restart, no lost context.",
        "screen": "A timeline of five tool-call boxes with a red bar after the second; the boxes to the right are greyed out and 'blocked' sits under the third. An 'AGENT_STOP' chip sits above the bar. Caption: 'the tool boundary is the safe pause point'.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Guardrail five: the steer. You need to redirect a running agent, but you cannot type into it, and waiting for the next session throws the context away. So you write the new direction to STEER.md. On the next tool call, the hook emits it as OPERATOR STEERING, and renames the file to STEER.md.used. The rename is the delivery receipt — the message is read exactly once, and the used file stays as the log.",
        "screen": "Three states left to right: 'STEER.md', then 'OPERATOR' / 'STEERING:' in a bubble, then 'STEER.md.used'. Caption: 'read exactly once'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "Five mechanisms, one harness. The gate proves the claim. The loop improves the build. Fresh eyes check what the builder can't see. The switch stops it safely. The steer redirects it mid-run. None of them asks the agent to behave. Each one makes misbehavior impossible — or visible. That is what a guardrail is: mechanisms, not pleas.",
        "screen": "Five chips in a row — 'gate', 'loop', 'eyes', 'switch', 'steer' — feeding down into a card reading 'mechanisms, not pleas'. Caption: 'five mechanisms, one harness'.",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "And that is what this buys. An agent you can run overnight, while you sleep — because in the morning the evidence is in the file, the evaluator's PASS is on the record, and every steer you sent is logged in its used file. The harness holds the line, so the model can do the work. Mechanisms, not pleas.",
        "screen": "Three rows: 'run overnight' / 'the evidence is in the file' / 'every steer you sent is logged'. Caption: 'the harness holds the line'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 16,
        "act": "3",
        "voice": "Claude",
        "line": "One film, in one line. Mechanisms, not pleas. Ten films. Nine done. One to go — the finale. The walking continues.",
        "screen": "Series map card: ten dots in a row, the ninth highlighted; line 'mechanisms, not pleas'; caption 'Nine done. One to go: the finale.'",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. A prompt is a plea; a hook is a gate. Evidence gates the done claim. The loop evaluates, and rebuilds. Fresh eyes catch the blind spot. And stop and steer happen at the tool boundary.",
        "screen": "Recap card. Four lines appear one by one: 'a prompt is a plea' / 'evidence gates the done claim' / 'the loop evaluates and rebuilds' / 'stop and steer happen at the tool boundary'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Add one pre-tool-use hook to your next agent. Gate one write on evidence — no screenshot, no done. Give your evaluator fresh context, with no Write tools. Then touch AGENT_STOP once, and watch the loop hold. That is how you leave an agent alone.",
        "screen": "Your-turn card: 'Gate one write on evidence.' / 'Give your evaluator fresh context.' / 'Touch AGENT_STOP once.'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Guardrails for Long-Running Agents. Nine done. One to go — the finale. At Nik Bear Brown.",
        "screen": "Outro title card: 'Guardrails for Long-Running Agents', '@NikBearBrown', and 'Nine done. One to go: the finale.'",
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
