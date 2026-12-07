#!/usr/bin/env python3
"""make_sheet.py — Agents That Remember (and Dream) (Film 8 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Sources (all in nikbearbrown/anthropics-two, read 2026-12-07):
- A — youtube-transcripts/claude/transcripts/N4efO8viXXo.txt — Code with
  Claude Tokyo keynote (head of engineering, cloud platform): harness /
  context / infrastructure; outcomes as a rubric the agent iterates
  against; memory as agents writing findings to a file system; dreaming
  as looking back over past sessions to update memory and skills.
- B — youtube-transcripts/claude/transcripts/IGo225tfF2I.txt — memory and
  dreaming talk (API knowledge team): memory and dreaming launch; Rakuten
  97% fewer first-pass errors; WiseDocs; memory modelled as files
  ("let it cook"); read-only / read-write scopes; optimistic concurrency;
  version control, attribution, standalone API; dreaming as an out-of-band
  batch process; Harvey six-times completion rates on a legal benchmark.
- C — youtube-transcripts/claude/transcripts/geUv4CjPpxI.txt — memory
  stores workshop: sessions are isolated; memory store as a persistent
  filesystem-like store; dreaming as an async multi-agent harness that
  fact-checks, enriches and deduplicates into a new output store;
  the three composable layers (session / memory store / dreaming).
- D — cwc-long-running-agents/youtube/video-ideas.md, Candidate 2 (8/10)
  — the PROGRESS.md handoff: Done, In Progress, Next, Notes; git log as
  a second timeline; session 2 wakes cold and resumes.
Numbers are written as spoken words in the lines, per the series rule.
Transcripts are ASR: model names the ASR garbles ("Mythos 5", "Fable 5")
are not used anywhere in the film; see FACTCHECK.md.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 16,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, we wrote the file down, so Claude would remember. But a file only helps if the next session reads it — and every session ends. Memory is what survives the ending. And dreaming is what makes the memory better. This is how agents remember — and dream.",
        "screen": "Hook card reading 'agents remember' above a card reading 'and dream'.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. Memory store: a persistent file store that agents read and write across sessions. Dreaming: a background job that looks back over past sessions and improves the memory. And handoff: the file the next session reads first, so it picks up where the last one stopped. Keep those three.",
        "screen": "Three term cards appear one by one: 'memory store — read and write / across sessions' / 'dreaming — looks back / improves the memory' / 'handoff — reads first / picks up where the last one stopped'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "Start with the problem. A session is one conversation thread, and it is isolated. The agent does not remember information from the past, and it does not transfer information to future sessions. Session two starts cold, with nothing from session one.",
        "screen": "A card reading 'session one' feeds down into a card reading 'session two'. Caption: 'starts cold'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 18,
        "act": "1",
        "voice": "Claude",
        "line": "Memory fixes that, and the fix is files. As agents work, they write their findings to a file system, and they write their learnings to a file system. Later runs look back into those files and do a better job the next time around. Claude is already good at reading, updating, and organizing files — so the design gets out of Claude's way and lets it cook.",
        "screen": "Three rows: 'write their findings' / 'write their learnings' / 'look back into those files'. Caption: 'lets it cook'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "What does that buy? Agents learn from task to task, and from agent to agent. Rakuten saw a ninety-seven percent decrease in first-pass errors in agents deployed in production. WiseDocs reduced common issues using cross-session memory in their document verification pipeline. The through line: memory lets teams focus on the product, not the infrastructure.",
        "screen": "Three rows: 'learn from task to task' / 'learn from agent to agent' / 'focus on the product'. Caption: 'first-pass errors', with a '97%' chip.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Memory has to work across agents, not just inside one. So there are scopes: organization-wide memory that is read-only, and more granular stores the same agents can read and write. Write conflicts are handled with optimistic concurrency control, so one agent cannot clobber another's changes. And every change leaves an audit trail — version control, with attribution showing which agent wrote which part — all managed through a standalone API.",
        "screen": "Three cards: 'read-only — organization-wide memory' / 'read-write — granular stores, same agents' / 'audit trail — version control, attribution'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Here is the handoff that survives a context window. PROGRESS.md — four sections: Done, In Progress, Next, Notes. Session one works twenty turns on form validation, writes the file, and commits to git. Session two wakes up cold, reads the file, and resumes where session one stopped. The git log becomes a second timeline.",
        "screen": "A card reading 'PROGRESS.md' with the four sections inside, feeding down into a card reading 'session two'. Caption: 'resumes where session one stopped'.",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "But notes written in the moment have a limit. Each agent updates memory in the way that is best for its own task — locally optimal, not globally optimal. The same mistakes repeat, the same inefficiency repeats, and the memory fills with duplication and fragmentation. No single agent can see the pattern across sessions.",
        "screen": "Three rows: 'same mistakes repeat' / 'same inefficiency repeats' / 'duplication and fragmentation'. Caption: 'locally optimal, not globally optimal'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "That is what dreaming is for. Dreaming is a batch process that runs out of band from sessions, completely decoupled, and available in research preview. It looks for patterns in mistakes across agents and sessions, and it automatically organizes and curates their memory. Harvey saw a six-times increase in completion rates for their legal benchmark with dreaming.",
        "screen": "Three rows: 'batch process' / 'out of band' / 'completely decoupled'. Caption: 'six-times increase', with a '6x' chip.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Here is how a dream runs. An orchestrator spins up one sub-agent per session, so the dream is exhaustive by design. Each sub-agent does three things: fact-check, enrich, deduplicate. And the dream writes to a new output memory store — the input store is never touched. The console shows the diff, including a new index file with slugs that point to the memory files.",
        "screen": "Three rows: 'one sub-agent per session' / 'fact-check, enrich, deduplicate' / 'new output memory store'. Caption: 'the input store is never touched'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "Three layers, composable. A session is one conversation thread, typically ephemeral. A memory store augments it, and connects sessions together. And dreaming organizes, enriches, and improves the store over time — checking for staleness, so memory stays manageable as sessions scale.",
        "screen": "Three stacked layer bars with arrows between them: 'session — ephemeral' / 'memory store — between sessions' / 'dreaming — improves the store'.",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 22,
        "act": "3",
        "voice": "Claude",
        "line": "And outcomes close the loop. An outcome is a rubric that defines what good looks like, and the agent iterates until it does its work incredibly well. Memory remembers what happened. Dreaming improves what was remembered. The rubric decides what good is. That is the whole loop.",
        "screen": "Three rows: 'memory remembers' / 'dreaming improves' / 'rubric decides'. Caption: 'what good looks like'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "One film, in one line. Memory, dreaming, handoff. Ten films. Eight done. Next film: Guardrails for Long-Running Agents. The walking continues.",
        "screen": "Series map card: ten dots in a row, the eighth highlighted; line 'memory, dreaming, handoff'; caption 'Next: Guardrails for Long-Running Agents'.",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. Sessions are isolated — nothing transfers. Memory is files the next session reads. Dreaming looks back and improves the memory. And the handoff is what survives.",
        "screen": "Recap card. Four lines appear one by one: 'sessions are isolated' / 'memory is files' / 'dreaming looks back' / 'the handoff is what survives'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Attach a memory store to your next session. Write notes as you work, and run a dream nightly, or at the end of a session. Then read the diff before you adopt the output store. That is how the handoff survives.",
        "screen": "Your-turn card: 'Attach a memory store.' / 'Write notes as you work.' / 'Run a dream nightly.'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Next film: Guardrails for Long-Running Agents. Agents That Remember (and Dream). At Nik Bear Brown.",
        "screen": "Outro title card: 'Agents That Remember (and Dream)', '@NikBearBrown', and 'Next: Guardrails for Long-Running Agents'.",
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
