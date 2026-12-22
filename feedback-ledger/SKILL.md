---
name: feedback-ledger
description: Record every verdict the owner gives on a reel, Short, long video, promo film, design or shipped change, and check new work against the pieces the owner loved before showing it. Use before showing the owner any reel, video, render, visual or finished feature, and before telling them something is ready, live, fixed or can be tried; right after the owner reacts to one ("slop", "no heart", "love this", "perfect", "still broken", "merge it"); when posting a video; when asked "what works on our channel", "what did the owner like", "why do my reels fail"; and when reading YouTube Studio numbers.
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

## Before you say it's ready

Again and again in December 2026 an agent said "ready" about a state the owner never sees: pictures checked in light mode
while their site showed dark, a feature that existed only in a work copy, tests in an unsaved file while theirs was
saved, a link that had not published yet. They try it within minutes, and it is broken.

1. **Open it where they will open it,** the way they will: the same app, theme, device, saved file and settings, with
   real data (within `laptop-safe`'s limits, and never taking over their screen). Editor previews, stand-ins and "the
   file is there" don't count. If you can't, say which part is untested.
2. **Wait for the publish or cache to land,** then load the public version fresh and look at it.
3. **Look at the whole change once in motion:** the first second of loading, every step of an animation, with its sound.
   A fix must not add anything they didn't ask for.
4. **If it isn't yet where they can try it, say that first,** with the one step that gets it there.
5. **Hand over only the next command,** one you have run yourself. Never put a stop, delete or undo command in its own
   copy block under the start command: blocks get run in order, and that once deleted a paid machine that had just
   become ready. Mention it in a sentence, for later.
6. **When they are waiting on a fix,** give them the first version that is clearly better and checked, say what is still
   open, then keep improving. Don't hold it back for a full polish pass.

## Right after the owner reacts

Append one line to `reels/ledger.jsonl` (videos, reels, visuals) or `builds/ledger.jsonl` (features, fixes, PRs),
or update the line of a piece already there (same `id`): their words verbatim and short, `rounds_to_yes` so far,
`accepted`, and one line of `cause` (your honest read of why it worked or failed). One JSON object per line.
Then check and commit:

```
python3 ~/.agents/skills/feedback-ledger/check-ledger.py && git -C ~/.agents/si/learning add -A && git -C ~/.agents/si/learning commit -qm "<id>: <verdict>"
```

- Fix every line the check names before you commit. It covers what the score script needs: `accepted` is `"yes"`,
  `"no"` or `"pending"` (nuance goes in `accepted_note`), `rounds_to_yes` stays `null` until a yes, `source` names the
  conversation and date, and builds have a `bugs_after_merge` list. These rules stood here as text and were still
  broken in the lines of 2026-12-19 and 12-20, so now a script checks them.
- A bug the owner finds after a merge goes in that build's `bugs_after_merge`. These are the most valuable lines.
- When you post a video, add its YouTube `video_id` to its line, so the daily numbers join it.
- When you read YouTube Studio, put the Shorts "stayed to watch" % in `numbers` with the date. The API doesn't
  give that number; the daily job (`youtube_stats.py pull`) only gives views, engaged views and % watched.

## Rules

- Record failures as carefully as wins: a "no" with a cause teaches more than a "yes".
- Don't paraphrase the owner's words into something milder.
- The ledger is private. Skills get the general rule only, never the owner's quotes, names or numbers.
