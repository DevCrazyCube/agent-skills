---
name: skill-keeper
description: How every agent on this machine creates, improves and retires skills in ~/.agents/skills. Use when you finish a task that taught a repeatable procedure, when the owner corrects how something should be done, when a skill gave wrong or outdated advice, or when asked to make, fix or review a skill.
---

# Keeping skills

Skills are the shared craft of every agent here (Claude Code, Codex, Gemini). They live in
`~/.agents/skills/<name>/SKILL.md`. Codex and Gemini read that folder directly; Claude reads
`~/.claude/skills`, where the SI sync links every skill hourly (`python3 ~/.agents/si/skills.py link` does it now).
The folder is a git repo: every change is a commit, so nothing good is ever lost.

## When to act

- **Update** a skill the moment it was wrong, stale or missing a step you needed. Fix it in the same task.
- **Create** a skill when a procedure was needed twice, took real digging, or the owner corrected how to do it.
  One correction from the owner is enough reason.
- **Don't** make a skill for a one-off fact (that's memory) or a rule every agent always needs (that's `~/.agents/AGENTS.md`).
- **Retire** a skill that's been replaced: `git mv` it to `~/.agents/skills-archive/`. Never just delete.

## Where

- Useful in more than one project → `~/.agents/skills/<name>/`.
- Only for one repo → that repo's `.claude/skills/<name>/` (and keep it in git there).
- Never edit vendor skills (aws-*, supabase*, chainstack, find-skills, amazon-bedrock, launch-with-aws,
  signing-in-to-aws). Their installer overwrites them. Put corrections in an owner skill that references them.

## The bar

- `name`: lowercase-hyphen, same as the folder. `description`: what it does AND when to use it, with the words
  someone would actually say ("render on a GPU", "laptop froze"). The description is what decides whether an agent loads it.
- Body: short and imperative. Lead with the steps, then the gotchas. Every rule earns its place with a real reason
  (what broke, when). Aim for under 150 lines; move long reference material or scripts into files next to SKILL.md.
- Paths, commands and flags must be real: run or `ls` them before writing them down.
- No secrets, API keys or tokens, ever. Point to where a key lives; never paste one.
- Write for every agent: no Claude-only tools unless the step says "Claude Code:". Plain shell works everywhere.

## How

1. Read the existing skill (and `git log -p -- <name>` if it changed recently) before editing.
2. Make the change. Keep the owner's own words when they are the reason ("owner 2026-11-16: ...").
3. Check it: does the description trigger on the phrasing a real request would use? Do the commands run?
   For a big skill, test it on a real task or with the skill-creator skill's evals.
4. Commit: `git -C ~/.agents/skills add <name> && git -C ~/.agents/skills commit -m "<name>: <what changed and why>"`.
   The commit hook pushes it to GitHub by itself (the owner wants every improvement on GitHub, 2026-12-17): the
   whole folder to the private backup `DevCrazyCube/agent-skills-private`, and every shareable skill to the PUBLIC
   library `DevCrazyCube/agent-skills` after a privacy check (vendor skills and those in
   `~/.agents/si/skills-private.txt`, such as security-principles, stay private). So write every skill as public:
   no names, contacts, friends or their projects, home paths, money details or security internals of the owner's
   apps. A minute after committing, read the end of `~/.agents/si/skills-publish.log`; on `BLOCKED` or `FAILED`,
   fix the cause in the same task. A new skill that must stay private goes on `skills-private.txt` before its
   first commit.
5. Say in your final report which skill you made or changed, in one line.

## Sources of improvement

- The brain archive has every agent's memories and conversations: `python3 ~/.agents/si/brain/brain.py search <words>`.
  Owner corrections in project memories (`feedback` type) are the richest source.
- `python3 ~/.agents/si/skills.py list` shows every skill, who made it, its last change and how often agents used it.
