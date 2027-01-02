---
name: laptop-safe
description: Run builds, tests, dev servers, headless browsers, renders and big data jobs on the owner's laptop without crashing it. Use before any heavy job (vitest, pytest, tsc, next build, Chromium, ffmpeg, Remotion, Blender), when memory is tight, when a job died with no traceback, when the disk is full or needs cleaning up, or after the laptop froze or crashed.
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
4. **Cap a job whose memory you can't predict** (fuzzers, `forge test`, compilers on unknown code). `heavy` only checks
   free memory at the start. On 2026-12-22 two test runs passed 7 GB, one of them within 39 seconds. This kills the job
   at the limit (exit 137) instead of freezing the laptop:
   `systemd-run --user --scope -q -p MemoryMax=4500M -p MemorySwapMax=512M heavy <cmd>`
5. **Check the power mode:** `powerprofilesctl get`. On 2026-12-25 the laptop was on the charger but in `power-saver`,
   at 1.2 GHz instead of 3.7: agents built for two hours at a third of the speed until the owner asked to speed it up,
   and the same night a proof failed because it ran close to a 2-second limit. On the charger
   (`cat /sys/class/power_supply/A*/online` prints 1), this holds full speed for one job and puts the old mode back after:
   `powerprofilesctl launch -p performance heavy <cmd>`
   Tell the owner it will be hot and loud. A speed, fps or timing number counts only with the mode written next to it.
6. **Check the disk before a job that writes a lot** (`df -h ~`), and give every agent you brief a floor to stop at, such as
   14 GB free. On 2026-12-25 one agent's tests filled the disk to 0 while other projects were saving files.
   Go's build cache alone reached 19 GB; `go clean -cache` empties it when no Go build is running. Deleting only its older
   files during a build is no safer: on 2026-12-27 and 29 that broke running builds.
7. **Is the owner using the laptop right now?** `heavy` looks at free memory, not at the processor. On 2027-01-01 nine agents ran test
   suites and compilers while the owner watched a series: load 35 on 8 threads, and the video kept stuttering until they told
   the agents to stop. Before you start a job or send out agents: `playerctl -a status` (any line `Playing`) and `cat /proc/loadavg`.
   - Something is playing, or the first number is above 8: one heavy job at a time for all your agents together, at the lowest
     priority and with a cap on the processor. The one urgent test ran with these limits later during the same series:
     `systemd-run --user --scope -q -p CPUQuota=300% -p CPUWeight=10 -p IOWeight=10 nice -n 19 ionice -c 3 heavy <cmd>`
   - They say it lags: pause your own agents and jobs first (note where each one was), check that the load really drops, then
     say what stopped and what still runs. Start again when they say so, with two or three agents, not nine.
8. Don't start dev servers or browsers to "look" at UI unless asked: the owner runs and reviews the app themselves.
   Edit, lint the changed files, tell them how to start it.

## While working

- `/tmp` (and the agent scratchpad under `/tmp/claude-1000`) is **tmpfs = RAM**. Put frames, videos, venvs and datasets on disk
  (e.g. under the project or `~/tmp-archive/`), and delete frames after encoding.
- **Give a job that can be cut off its own temp folder, and remove that afterwards.** A job stopped by `timeout` or earlyoom
  leaves its temp files behind. On 2026-12-29, 157 leftovers (3.6 GB) made a build fail with "disk quota exceeded"
  while `/tmp` was only 70% full: it has a limit per user. In a bash script:
  `export TMPDIR=$(mktemp -d /tmp/job.XXXXXX); trap 'rm -rf "$TMPDIR"' EXIT; timeout 540 <cmd>` (no `exec`, or the trap
  never runs). Afterwards, also look for servers your test started: one test left nine running and 6.6 GB on the disk.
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

## When you send out background agents

They share this laptop, its Docker and one scratch folder, and they tidy up after themselves. In one day (2026-12-30) that went
wrong three times: a wildcard in the shared scratch folder, a `docker builder prune` that wiped about 10 GB of build cache, also from
the owner's own projects, and hours later a `docker buildx prune` by an agent whose brief already forbade it. Put this in every brief:

- **Your own subfolder, and delete by exact name.** Never with a wildcard in a folder others use too.
- **No `docker ... prune` in any form,** also not with a filter. Label what you make (`docker run --label lane=<name>`,
  `docker build --label lane=<name>`), and afterwards remove only what this lists: `docker ps -aq --filter label=lane=<name>`,
  `docker images -q --filter label=lane=<name>`. Leave the build cache alone. If the disk needs it, ask the owner.
- **Reading first; a build or a container only after your yes,** one or two at a time.

Check when an agent reports back, and at once when disk space suddenly appears: `docker ps -a`, `docker images`, `docker volume ls`.
Tell the owner what went, also when it can be rebuilt.

**A test that depends on timing can fail because the laptop is busy.** Two did that night: a repair test that passed on the second
run, and one the owner ran by hand, on a test phone that hadn't finished starting. Pause your own jobs first
(`docker pause <name>`, afterwards `docker unpause <name>`) and run it again before you believe a failure. Report both runs.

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
- **"My laptop crashed":** check before you name a cause: `journalctl -b -1 -n 200 --no-pager`, and
  `journalctl -b -1 --no-pager -g 'Power key pressed|Powering off'`. On 2026-12-23 the "crash" was a short press of the
  power key followed by a normal shutdown. The log can't say whether the screen had frozen before that: ask.
- Job vanished without a traceback: `journalctl -u earlyoom --since today --no-pager | grep 'sending SIG'`.
- Long jobs better done elsewhere: CPU-parallel renders → the `runpod` skill (costs money, ask first).

## When the disk is full

It sat at 99% on 2026-12-23. The first answer to "what fills it?" came from a measurement that had been cut off, and the
owner had to ask again. The cleanup then took it from 6 GB free to 66 GB.

1. **Measure everything, in parallel** (one plain `du` over the home folder takes more than a minute):
   `find ~ -mindepth 1 -maxdepth 1 -print0 | xargs -0 -P8 -n1 du -xsh 2>/dev/null | sort -rh | head -20`
   Then `/usr`, `/var/cache/pacman/pkg`, `/var/log/journal` and `docker system df`. Add it up: if the total is far below
   "used" in `df -h /`, you missed something, so don't report yet.
2. **Show one list, biggest first,** split into what comes back by itself (`node_modules`, `.next`, build caches, failed
   captures, old packages) and what doesn't (worlds, footage, datasets, databases). Get a yes on named items.
3. **Look inside before you delete,** also after a yes. One game install was 30 GB of map cache around 0.4 GB of the
   owner's own worlds: copy such things out, check the copy, then delete. Check that no dev server uses a build folder and
   no kept project reads from the folder.
4. **For videos and renders,** search `~/.agents/si/learning/reels` for the folder name first. A piece the owner loved is
   the reference for new work: name it and offer to keep the final file and its notes. In that cleanup the best-rated film
   went with its folder, and nobody had mentioned it.
5. Leave Docker volumes alone, they hold databases. Commands that need `sudo` go to the owner to run, such as
   `sudo paccache -rk2`.
6. Afterwards: say what went, what was kept and where, and what must be reinstalled. Note deleted folders in the
   project's memory.
