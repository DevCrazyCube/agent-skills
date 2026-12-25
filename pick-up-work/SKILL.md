---
name: pick-up-work
description: Continue work another agent or an earlier session started — when Claude's usage ran out and Codex or Gemini takes over, a session crashed or was lost, the owner asks "what was Claude doing", "keep going with his work", "where were we", "did the background agents stop?", or a friend's agent left work half done. Reconstructs the state from git, memories, the brain archive and live sessions before touching anything.
---

# Picking up someone else's work

The owner often switches agents mid-task (Claude usage gone → Codex; a lost session; a friend's repo). The new agent must
know exactly where things stand before acting. Claude transcripts were wiped daily until 2026-12-10, so never promise
a `--resume`; rebuild the state from what survives.

## 1. Find what was happening (read-only)

- **Live sessions:** `si status`, then `si transcript <id> 20` or `si peek <id> 60` for the one doing it.
  Session titles are stale first prompts: read the tail before trusting a title.
- **The brain archive** (every agent's conversations, memories and prompts):
  - `python3 ~/.agents/si/brain/brain.py sync` (refresh), then
  - `~/.agents/si/brain/conversations/INDEX.md`: newest first; open the session for that project and date.
  - `python3 ~/.agents/si/brain/brain.py search <words>`: what the owner asked, in their words.
  - `~/.agents/si/brain/prompts/claude-history.jsonl`: every prompt typed, even when the transcript is gone.
- **The project:** its memory (`~/.claude/projects/<the project's path, with / as ->/memory/MEMORY.md`), its CLAUDE.md/AGENTS.md,
  `git status`, `git log --all --oneline -15`, `git worktree list`, open PRs (`gh pr list`), and the repo's
  CHANGELOG / CHANGE_HISTORY / PROGRESS / CHECKLIST files.
- Check whether the work was pushed from somewhere else: StudySync's agents have pushed from /tmp clones, so a stale
  local main can look "uncommitted" while origin has it.

## 2. Report before continuing

Tell the owner, in a few lines: what was being built, the last verified state (commit, test result, deploy), what was
**not** done or not tested, and what you'll do next. Distinguish "committed and verified" from "the agent said so".
Audit the earlier agent's work critically; list defects you find instead of silently resuming.

## 3. Continue

- Work on the same branch/worktree unless it is broken; never redo work that's committed and verified.
- Follow the project's rules (its memory beats your habits). A friend's repo (the owner's memory says which):
  only do what the owner asked, and write its docs and commits in the language the repo already uses.
- **"Keep going, take the next one" stays in force until the owner ends it,** also after a crash, a summary or a new
  session. When the last background job finishes, start the next item from the queue in the same turn. If you can't
  (memory, disk, money, a choice that is theirs), make that the first line: "nothing is running now, because ...".
  In one evening (2026-12-24) a session let its hunts run out twice while it wrote up results, and both times the owner
  had to find out by asking.
- Leave a trail for the next agent: commit messages, the project's progress file, and a memory note if you learned
  something durable.
