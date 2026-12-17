---
name: laptop-safe
description: Run builds, tests, dev servers, headless browsers, renders and big data jobs on the owner's laptop without crashing it. Use before any heavy job (vitest, pytest, tsc, next build, Chromium, ffmpeg, Remotion, Blender), when memory is tight, when a job died with no traceback, or after the laptop froze or crashed.
---

# Running heavy work on this laptop

One MSI laptop: 15.7 GB RAM, no spare. The owner's Chrome takes 4–5 GB, swap is 4 GB zram + 8 GB swapfile and is usually full.
**earlyoom** (active since 2026-10-25) sends SIGTERM when `free -m` "available" drops near **1.0 GB**, killing the
highest `oom_score` first. On 2026-10-19 three parallel jobs took the whole desktop down ("je sloot letterlijk alles op me laptop").

## Before a heavy job

1. Run it through **`heavy <cmd>`** (`~/.local/bin/heavy`). It starts the job only while ≥ 3500 MB is available, runs up to
   6 at once, and gives each job `oom_score_adj 1000` so earlyoom kills the test run, never the desktop.
   Never lower `HEAVY_MIN_MB` and never brief an agent to.
2. For anything above ~0.5 GB, also check `free -m` and the top of `ps -eo rss,etimes,args --sort=-rss | head`.
   If an owner render runs (`render.mjs`, `render2.mjs`, `stu-frames.mjs`, ffmpeg, kokoro, Blender), wait for it:
   a small job of yours can get *their* render killed.
3. Keep any single job under ~2 GB RSS. vitest: `--maxWorkers=2`. One full pytest suite at a time across agents.
4. Don't start dev servers or browsers to "look" at UI unless asked: the owner runs and reviews the app themselves.
   Edit, lint the changed files, tell them how to start it.

## While working

- `/tmp` (and the agent scratchpad under `/tmp/claude-1000`) is **tmpfs = RAM**. Put frames, videos, venvs and datasets on disk
  (e.g. under the project or `~/tmp-archive/`), and delete frames after encoding.
- Never read a file over ~50 MB whole (transcripts, logs, datasets): use `grep`, `tail`, streaming.
- Wait on a pid (`tail --pid=<pid> -f /dev/null`) or a file, never `until pgrep -f <pattern>`: the pattern matches the loop itself.
- `pkill -f <pattern>` run from a tool shell kills that shell. Use `pkill -x <name>` or a pid.
- **A browser on a workspace that no monitor shows paints nothing.** Hyprland stops drawing it: screenshots time out,
  `requestAnimationFrame` never fires, and a YouTube upload dialog closes and drops the upload, while the page still
  says it is visible. There are two monitors, each showing its own workspace. Compare the browser's workspace in
  `hyprctl clients -j` with every monitor's `activeWorkspace` in `hyprctl monitors -j`. Don't use
  `hyprctl activeworkspace`, which only reports the focused screen. Check this before you tell the owner the screen is off or
  ask them to switch. Both mistakes happened (2026-12-10: 1.5 h lost and "the screen has always been on"; 2026-12-11:
  "i am literally in workspace 3"). For looks that need no sign-in, use a headless browser through `heavy`.
- Replace a running script atomically (`write x.new && mv -f x.new x`); shells read scripts while running.

## When memory is tight or something died

- Show the owner what uses memory per program and whose it is; stop only your own processes. Their browsers and old agent
  sessions are theirs to close. Don't pause other agents to save RAM (owner 2026-11-15: "you're worth it to eat up my ram").
- Free regenerable caches first: `/tmp/remotion-webpack-bundle-*`, old review clones, your own scratch outputs.
- **Count tmpfs as a program:** `df -h /tmp`, then `du -sh /tmp/claude-1000/s/* | sort -h`. On 2026-12-14 old agent
  scratchpads held 4.8 GB of RAM with swap full: `heavy` kept waiting and earlyoom killed the waiting job. Move your
  own scratch to disk first. In another session's scratchpad, move only a folder nothing wrote to in the last hour
  (`find <folder> -mmin -60 | head -1` prints nothing) and nothing holds open (`lsof +D <folder>` prints nothing):
  `cp -a` it to `~/tmp-archive/<date>/`, compare file count and size, remove it, and leave a symlink in its place.
  That freed 4 GB without stopping a process. Check `df -h ~` first: the disk is nearly full too.
- Job vanished without a traceback: `journalctl -u earlyoom --since today --no-pager | grep 'sending SIG'`.
- Long jobs better done elsewhere: CPU-parallel renders → the `runpod` skill (costs money, ask first).
