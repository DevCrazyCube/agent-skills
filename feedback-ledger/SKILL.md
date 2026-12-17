---
name: feedback-ledger
description: Record every verdict the owner gives on a reel, Short, long video, promo film, design or shipped change, and check new work against the pieces the owner loved before showing it. Use before showing the owner any reel, video, render, visual or finished feature; right after the owner reacts to one ("slop", "no heart", "love this", "perfect", "still broken", "merge it"); when posting a video; when asked "what works on our channel", "what did the owner like", "why do my reels fail"; and when reading YouTube Studio numbers.
---

# Feedback ledger

Agents don't learn between sessions. What makes the next reel or build better is a record of what the owner
said about the last ones, joined with real numbers. That record lives in a private, local folder:
`~/.agents/si/learning/` (format in its `README.md`; never published, never pushed). The nightly curator turns
repeated lessons into skill rules, and reports a weekly score: how many pieces were accepted on first show, how
many rounds until "yes", how the videos performed.

If the folder doesn't exist on this machine, skip this skill.

## Before making a reel, Short or video

Read `reels/TESTS.md`. If a test is marked RUNNING for this channel, build your piece in the arm it assigns, run
the check it names before posting, and put the test and arm in the ledger line. Never change an assignment
after the fact.

## Before showing the owner a reel, video or visual

1. Read `reels/LESSONS.md` and the `WHY.md` of the 2–3 gold pieces (`reels/gold/*/`) closest to what you made.
2. Compare your piece against them on the points each WHY.md names (hook in the first second, pacing, camera,
   sound, joke structure, finish). Use `film-ear-eye` for numbers and `art-director-round` for stills; give the
   critic the gold WHY.md as the bar.
3. Fix what falls short before the owner sees it. A piece that only passes the checklist but is weaker than the
   gold isn't ready.

## Right after the owner reacts

Append one line to `reels/ledger.jsonl` (videos, reels, visuals) or `builds/ledger.jsonl` (features, fixes, PRs),
or update the line of a piece already there (same `id`): their words verbatim and short, `rounds_to_yes` so far,
`accepted`, and one line of `cause` (your honest read of why it worked or failed). One JSON object per line;
check it parses: `python3 -c "import json,sys;[json.loads(l) for l in open(sys.argv[1])]" <file>`.
Then `git -C ~/.agents/si/learning add -A && git -C ~/.agents/si/learning commit -qm "<id>: <verdict>"`.

- Use the README's field names and values exactly; the score script reads them. `accepted` is the string `"yes"`,
  `"no"` or `"pending"`, never `true`, `false` or `null`. `rounds_to_yes` stays `null` until the owner says yes
  (a 0 pulls the median down). Every line has a `source` (session or conversation file, and the date) and, in the
  builds ledger, a `bugs_after_merge` list, empty at first. Lines written with booleans or without a source had
  to be repaired on two nights running (the lines of 2026-12-13 and of 12-14).
- A bug the owner finds after a merge goes in that build's `bugs_after_merge`. These are the most valuable lines.
- When you post a video, add its YouTube `video_id` to its line, so the daily numbers join it.
- When you read YouTube Studio, put the Shorts "stayed to watch" % in `numbers` with the date. The API doesn't
  give that number; the daily job (`youtube_stats.py pull`) only gives views, engaged views and % watched.

## Rules

- Record failures as carefully as wins: a "no" with a cause teaches more than a "yes".
- Don't paraphrase the owner's words into something milder.
- The ledger is private. Skills get the general rule only, never the owner's quotes, names or numbers.
