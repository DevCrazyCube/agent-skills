# Headless rendering gotchas, encoding and final checks

Run every heavy job through `laptop-safe`: one heavy render at a time, never a 4K Chrome render next to a 4K
encode. Keep frames on disk, not in `/tmp`, which is RAM.

## Determinism: a frame is a function of time

Renderers capture frames out of order, in parallel tabs or after a pause. Anything driven by the wall clock
flickers or drifts.

- **Never** use `Date.now()`, `performance.now()`, `Math.random()`, CSS animations or transitions, `setTimeout`,
  or physics stepped by the real frame time. Use seeded random generators. Pre-bake simulations, or step them by
  frame index.
- **Remotion:** drive everything from `useCurrentFrame()` with `interpolate` (clamp it, since the default
  `'extend'` runs past the range) and `spring({ frame, fps })`. Use `random(seed)`. Load assets through `<Img>`,
  `<Audio>` and `<Video>`, and use `delayRender()` for your own data. Wait for fonts before measuring text.
- **GSAP:** use one timeline and `seek(t)` per frame. For screenshots, set `gsap.ticker.lagSmoothing(0)`. A
  timeline is a thenable, so never pass it through a promise.
- **three.js:** a shot exports `frame(t)`. Load fonts (`document.fonts.load`) and every texture before frame 0.
- **Node canvas** (`@napi-rs/canvas`):
  - it applies the transform at fill time, so paint with clip + rect;
  - `destination-out` under a scaled context clips to the wrong bounds (a hard line), so use a pre-made sprite;
  - a negative scale draws nothing, so use an explicit flip option;
  - give the GC a turn every frame (`node --expose-gc`), or long renders die after a few hundred frames.
- **Global caches** keyed by name (`once(key)`) silently collide across files. They only break in segments that
  start later, so stills pass. Before a full render, grep for duplicate keys.

## Chrome, WebGL and backends

- **On the laptop**, headless Chrome on the real GPU (`--use-angle=gl`) works for three.js.
- **Remotion:** `gl: 'egl'` was about 10× faster than swangle on the laptop. Remotion's docs suggest `angle-egl`
  on a cloud GPU and `swangle` without one. `angle` leaks memory, so split long renders.
- **SwiftShader flags** crashed WebGL pages during headless review; keep the default flags.
- **On a RunPod container,** WebGL drew only with `RENDER_ANGLE=gl-egl` (or swiftshader, or xvfb) and ran at 3–6 s a
  frame. Vulkan lost the context and rendered black. So render three.js locally.
- **Capture JPEG** at q 0.93–0.97: about 40 % faster than PNG.
- **CSS 3D:**
  - `preserve-3d` slabs mis-sort, so use one tilted plane plus a fake extrusion;
  - one huge floor plane doesn't render, so use tiles;
  - a translucent floor sorts over objects unless floor and objects live in separate perspective wrappers with
    `z-index` and `isolation`;
  - cull layers more than about 10k units ahead, or Chrome silently skips raster tiles;
  - `text-stroke` breaks on huge layers, so use SVG strokes;
  - never put `will-change` or `translate3d` on anything that scales: it rasterises blurry.
- **Background grids** made with CSS `background-size` snap to whole pixels and jump during slow zooms. Draw grids
  as SVG lines.
- **Portals:** a world seen through a portal keeps its background on the same plane as its content, or the zoom
  speed jumps at the handoff.
- **Motion blur:** accumulate 4–8 sub-frames in float, outside the browser. In-browser `plus-lighter` blending
  hue-shifts dark colours. Keep the blur at 180° or less, per element, never on text.
- **Long renders:**
  - launch them detached (`setsid nohup`) with a finisher script;
  - relaunch Chrome and resume at the same frame when it dies;
  - wait on a pidfile the job writes itself, not on a wrapper's pid;
  - never `pkill -f` a pattern that appears in your own command line.

## Encoding

- **Master** losslessly or near it, then deliver H.264 High, `yuv420p` (not `yuvj420p`), BT.709 tags,
  `-movflags +faststart`. A flat-graphic 4K60 film at CRF 14 was only about 10 Mbps; the owner's 45–60 Mbps target
  needed CRF 1.
- **Pipe decoding into encoding** (y4m), encode video only, and mux the audio afterwards. A 4K x264 run with an audio
  input and `-shortest` queued frames until it was killed at 5–6 GB.
- **Audio:** AAC at 320 kbps keeps the true peak at or below −2 dBTP; 192 kbps added about 1.3 dB.
- **Upload copies** under 10 MB, for browser upload tools: use two-pass x265.

## Final checks (commands tested with ffmpeg)

**Flashes** (WCAG 2.3.1: at most 3 a second; aim for 2, one peak per strike, strikes ≥ 0.55 s apart):

```bash
ffmpeg -v error -i film.mp4 -vf "signalstats,metadata=mode=print:key=lavfi.signalstats.YAVG:file=yavg.txt" -f null -
python3 - yavg.txt 30 <<'EOF'
import re, sys
fps = float(sys.argv[2]); y = [float(v) for v in re.findall(r'YAVG=([\d.]+)', open(sys.argv[1]).read())]
ext, d = [], 0
for i in range(1, len(y)):
    s = (y[i] > y[i-1]) - (y[i] < y[i-1])
    if s and s != d: ext.append(i - 1); d = s
ext.append(len(y) - 1)
sw = [ext[k+1] for k in range(len(ext) - 1) if abs(y[ext[k+1]] - y[ext[k]]) >= 20]   # swings of >= 20 of 255
w = int(fps); worst = max((sum(a <= f < a + w for f in sw) for a in range(max(1, len(y) - w + 1))), default=0)
print(f'worst 1 s window: {worst / 2:.1f} flashes (limit 3, aim 2)')
EOF
```

A 5 Hz strobe reports 5.0; a steady test pattern reports 0.0.

**Loop seam.** The jump from the last frame to the first should look like a normal frame step:

```bash
ffmpeg -v error -y -i film.mp4 -vf "select=eq(n\,0)" -frames:v 1 first.png
ffmpeg -v error -y -i film.mp4 -vf "select=eq(n\,1)" -frames:v 1 second.png
ffmpeg -v error -y -sseof -0.05 -i film.mp4 -frames:v 1 last.png
ffmpeg -i last.png -i first.png -lavfi psnr -f null - 2>&1 | grep -o 'average:[^ ]*'    # the seam
ffmpeg -i first.png -i second.png -lavfi psnr -f null - 2>&1 | grep -o 'average:[^ ]*'  # a normal step
```

The seam's PSNR should be close to the normal step's. A much lower value means a hitch or a jump.
