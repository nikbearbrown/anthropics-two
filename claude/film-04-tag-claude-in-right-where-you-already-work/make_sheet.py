#!/usr/bin/env python3
"""make_sheet.py — Tag Claude In: Right Where You Already Work (Film 4 of the Claude at Work series).

Generates beat_sheet.json; asserts beat counts and totals.
16 beats, 11 body beats, voice always "Claude" (Liam, in for Bear).
Source: youtube-transcripts/claude/transcripts/VojDzHaciKQ.txt (Anthropic
Claude Tag demo — Lidia, Claude Code team). Numbers are written as spoken
words in the lines, per the series rule.
"""
import json

BEATS = [
    {
        "id": "BIDEA",
        "scene": "M01",
        "dur_s": 14,
        "act": "hook",
        "voice": "Claude",
        "line": "Hallo. This is Liam, in for Bear. Last film, the task ran itself while you were away. This one, Claude moves into your team channel. You don't open Claude — you tag Claude in, right where you already work.",
        "screen": "Hook card reading 'tag Claude in'. An @Claude mention chip lands in a channel thread; the thread keeps moving.",
    },
    {
        "id": "BDEFS",
        "scene": "M02",
        "dur_s": 18,
        "act": "hook",
        "voice": "Claude",
        "line": "Three terms. A tag: you mention Claude in a channel, and it joins that conversation. Scope: what a channel can see — per team, per channel. A boundary: the line around what Claude cannot see, even when you ask. Keep those three.",
        "screen": "Three term cards appear one by one: 'tag — mention Claude, it joins the thread' / 'scope — what a channel can see' / 'boundary — what it cannot see, even when asked'.",
    },
    {
        "id": "B01",
        "scene": "M03",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "Here's the demo's setup. A team, about a week out from shipping a product. Drew hears from a sales rep that one feature — scheduled exports — is the thing their biggest deals are waiting on. Drew doesn't own it. So he asks the person who does.",
        "screen": "Team card: 'a week out from shipping'. A message row: 'Drew — sales says scheduled exports is what the big deals are waiting on'. Caption: 'he doesn't own it'.",
    },
    {
        "id": "B02",
        "scene": "M04",
        "dur_s": 22,
        "act": "1",
        "voice": "Claude",
        "line": "Notice that this is all multiplayer. Nadia tags Claude in, and Claude keeps up with the group thread, reacting to product decisions made in real time. It opens the pull request. It lands the change. Nobody pasted anything into a side chat.",
        "screen": "Channel thread: Nadia's '@Claude' tag, then Claude's rows appear — 'keeps up with the thread' / 'opens the PR' / 'lands the change'. Caption: 'multiplayer'.",
    },
    {
        "id": "B03",
        "scene": "M05",
        "dur_s": 20,
        "act": "1",
        "voice": "Claude",
        "line": "And the cool part is that Claude knows what the feature is, and where in the codebase to go. It's scoped to each channel, and to the context each team has. Over time, it builds memory as the work happens — memory that belongs to that channel's work.",
        "screen": "Two cards: 'knows the feature' and 'knows where in the codebase'. A memory bar grows under the channel. Caption: 'scoped to each channel'.",
    },
    {
        "id": "B04",
        "scene": "M06",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Claude knows here that what the engineering team just pushed affects launch marketing. So the marketing thread hears about it without a handoff meeting, without a status doc, without anyone chasing anyone. Claude keeps the team moving — no cross-team lag.",
        "screen": "Two channel cards — engineering and launch marketing — with an arrow between them labeled 'the push affects marketing'. Caption: 'no cross-team lag'.",
    },
    {
        "id": "B05",
        "scene": "M07",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Also notice that Priya didn't open Drive. Claude made the edit itself. It has its own accounts, and its own permissions. That's the whole point of tagging it in: it doesn't borrow yours. It works as itself, inside the channel, with what that channel is allowed to touch.",
        "screen": "Drive card greyed out, labeled 'Priya didn't open Drive'. A Claude account card beside it: 'its own account — its own permissions'. Caption: 'it works as itself'.",
    },
    {
        "id": "B06",
        "scene": "M08",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Claude has access to the systems it needs, on a per-team, per-channel basis. In the legal channel, Claude can see contract information. In the engineering channel, it edits the codebase. Same Claude. Different rooms. Different keys.",
        "screen": "Two room cards side by side: 'legal channel — contract information' and 'engineering channel — edits the codebase'. Caption: 'same Claude, different rooms'.",
    },
    {
        "id": "B07",
        "scene": "M09",
        "dur_s": 22,
        "act": "2",
        "voice": "Claude",
        "line": "Now the line. If you tag Claude in a legal channel and ask it to edit the codebase, it won't. Not because it's being polite, but because it literally cannot see it. The boundary isn't a rule Claude follows. It's a room Claude was never given the key to.",
        "screen": "A legal-channel card with a '@Claude — edit the codebase' tag; a locked door between it and a code card. Big caption: 'it literally cannot see it'.",
    },
    {
        "id": "B08",
        "scene": "M10",
        "dur_s": 20,
        "act": "2",
        "voice": "Claude",
        "line": "Memory respects the same boundaries. What Claude learned in a private channel, or in a DM, stays there. It doesn't leak into the team channel, and it doesn't follow you into the next room. The memory is scoped exactly like the access.",
        "screen": "Three memory chips: 'private channel' and 'DM' stay locked in their rooms; 'team channel' memory stays in its room. Caption: 'memory respects the boundaries'.",
    },
    {
        "id": "B09",
        "scene": "M11",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "Here's the number that says this isn't a demo trick. Across Anthropic, Claude Tag opens sixty-five percent of the product pull requests. Sixty-five percent. This is just how they work now — tag Claude in, and it does the work where the work already lives.",
        "screen": "A big '65%' card: 'of Anthropic's product pull requests' — 'Claude Tag opens'. Caption: 'this is just how they work now'.",
    },
    {
        "id": "B10",
        "scene": "M12",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "So what's the rule of thumb? Tag it where the work lives. If the conversation, the files, and the people are in a channel, that's where Claude belongs. If it's a private chat, keep it private — the boundary is the feature. Don't fight it. Use it.",
        "screen": "Two columns: 'tag it — the work lives in a channel' with a green check vs 'keep it private — the boundary is the feature' with a lock. Caption: 'tag where the work lives'.",
    },
    {
        "id": "B11",
        "scene": "M13",
        "dur_s": 20,
        "act": "3",
        "voice": "Claude",
        "line": "And this series walks the map in order. Next film: The Verification Loop — we set up a code, test, and review loop so Claude Code's output is checked, not trusted. Then a year of Claude Code, all the way to the AI-native company. Ten films. Four done. The walking continues.",
        "screen": "Series map card: ten dots in a row, the fourth highlighted; caption 'Next: The Verification Loop'.",
    },
    {
        "id": "BVDT",
        "scene": "M14",
        "dur_s": 16,
        "act": "recap",
        "voice": "Claude",
        "line": "Let's recap. Tag Claude into a channel and it works where the work lives — it keeps up with the thread, opens the pull request, and lands the change. Its access is per team, per channel, and its memory respects the same lines. Sixty-five percent of Anthropic's product pull requests start that way.",
        "screen": "Recap card. Four lines appear one by one: 'tag Claude in — it works where the work lives' / 'per-team, per-channel access' / 'memory respects the same boundaries' / 'sixty-five percent of product PRs'.",
    },
    {
        "id": "BHTF",
        "scene": "M14",
        "dur_s": 18,
        "act": "do_today",
        "voice": "Claude",
        "line": "Your turn. Pick one team channel where the work already happens — a channel with a real thread, real files, real people. Add Claude to it, and tag it in on one small job. Then check: did it see what that channel is allowed to see, and nothing else? That's the boundary, working.",
        "screen": "Your-turn card: 'Pick one team channel. Add Claude. Tag it in on one small job.' Below it: 'Did it see what the channel is allowed to see?'",
    },
    {
        "id": "BOUT",
        "scene": "M14",
        "dur_s": 14,
        "act": "outro",
        "voice": "Claude",
        "line": "Claude, in for Bear. Thanks for watching. Next film: The Verification Loop — check, don't trust. Tag Claude In. At Nik Bear Brown.",
        "screen": "Outro title card: 'Tag Claude In', '@NikBearBrown', and 'Next: The Verification Loop'.",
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
