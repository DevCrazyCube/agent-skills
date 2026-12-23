---
name: runpod
description: Rent a cloud GPU/CPU machine on RunPod for renders or heavy compute, safely and cheaply. Use when a render or job is too slow or too big for the laptop, when the owner says "use runpod", "rent a GPU", "render on a 4090/5090", or asks about cloud render costs. Never use AWS.
---

# RunPod renders

RunPod is the only cloud allowed. **Never AWS:** two forgotten AWS render boxes ran up a large bill in two weeks and the
owner closed the account on 2026-12-02. Every pod is a purchase from a small prepaid balance.

## Rules

1. **Ask first.** Tell the owner the live hourly price, the GPU, the price cap and the expected hours, and get a yes.
   Count the paid startup in it (see below), and say so if the balance won't cover startup twice plus the work.
2. One pod at a time, unless the owner explicitly asks for more.
3. **Always tear down** right after pulling outputs (`down`), and log what it cost. A lost connection does not stop a pod.
4. The API key is `~/.config/runpod/api_key`. Read it only inside a script that sends it to api.runpod.io.
   Never `cat`, `grep` or `sed` it: on 2026-12-09 a "masking" sed printed it into a transcript and it had to be rotated.

## The driver

`~/youtube/tools/pod/pod.py` with `up`, `push`, `sh`, `pull`, `status`, `down`:
- `up --max-rate <$/h> --hours <n>`: price cap, plus a self-terminate watchdog after n hours. State in `tools/pod/state.json`.
- The pod mirrors the laptop's user name and paths (`~/youtube` is the same path on both), so render scripts run unchanged.
  Own SSH key: `~/.ssh/runpod_youtube_ed25519`.
- `push` skips `out/`: copy outputs with rsync directly.
- On the pod, never `pkill -f <pattern>` inside a `pod.py sh '...'` line containing that pattern (kills its own session).
- StudySync's promo pipeline has its own scripts in `~/StudySync/promo-video/infra/`; read them before use.

## Startup is paid time (measured 2026-12-20, a 60 GB model server)

- The same image and model took 7 minutes to be ready on one host and was still not ready after 20 on the next, probably
  because that host first had to fetch the 9.7 GB image. Every new pod can land on such a host, so
  tell the owner "7 to 20+ minutes".
- Say "ready" only after the pod has answered a real request. Hand over the start
  command alone; mention `down` in a sentence, not in a copy block below it (that deleted a ready pod).
- For a pod that serves something, the REST API v2 (`https://api.runpod.io/v2`) takes a `stopAt` time and has
  `/pods/<id>/logs`. RunPod's HTTPS proxy answers 403 to Python's default User-Agent, so set your own.
  Working example: `~/llm-pod/qwenpod.py`.

## What's worth it (measured 2026-12-09)

- **Yes:** CPU-parallel 2D renders. Dead by Noon doodles with `render2 --jobs 8` on an RTX 4090 secure pod
  ($0.89/h, 32 CPUs, 187 GB): about 4x the laptop. Blender Cycles photoreal renders (GPU).
- **No:** three.js / headless-Chrome 3D (CrazyCube). It draws with `RENDER_POD=1 RENDER_ANGLE=gl-egl`
  (check with `tools/pod/webgl_test.sh`) but runs 3–6 s a frame against 0.25 s on the laptop. Render 3D locally.
  x265 two-pass was no faster on the pod either.
- Stock is thin: 4090/5090 often sold out; an A40 secure at ~$0.59/h was available. Prices seen: RTX PRO 6000 $1.69/h
  community, $2.69/h secure.
