# 3D: light, materials, colour, render settings, real-time performance

## Lighting

- **Three-point lighting.** The key sits 30–45° to one side of the camera axis and 30–45° up. The fill comes from
  the other side, near camera height, at about half the key's brightness (about 2:1). The rim, or back light, sits
  behind and above, and separates the subject from the background.
- **One key per scene,** from the same side in every shot. Separate the subject from the background by value, not
  only by hue, and check a greyscale still. The background stays calmer and darker than the characters.
- **Colour temperature:** a warm key (sun, lamp) against a cool fill or rim (sky) reads natural. Don't let two
  warm sources fight.
- **Contact:** every object that stands on something casts a contact shadow. In three.js, ambient occlusion
  (GTAO) plus a tight shadow camera gives it.
- **The owner's three.js house look** (what-if Shorts, `lib/world.js`):
  - hemisphere light: sky `#dff0ff`, ground `#e9d6b8`, intensity 1.1;
  - sun: `#fff1dc`, intensity 2.6, from (4, 8, 6), PCF shadows at 2048, bias −0.0004, normalBias 0.02, a shadow
    box about ±6 units around the subject;
  - rim: `#cfe4ff`, 0.9, from behind-left (−5, 4, −6);
  - `RoomEnvironment` through PMREM as the environment, intensity 0.55;
  - fog matched to the background colour;
  - camera FOV 38.

## Materials (PBR, metallic–roughness)

- **Metalness is 0 or 1.** In-between values only at transitions. Painted metal is 0 (the paint is on top). Rust
  is not a metal.
- **Base colour, in sRGB:** non-metals 30–240 (Substance's floor is 30 to 50; Filament allows 10–240), metals
  170–255. Never pure black or white on a dielectric.
- **Dielectric reflectance** is about 4 % (F0 0.04). It changes only when the material changes. Surface variation
  (smudges, wear) goes in roughness.
- `MeshStandardMaterial` needs an environment map for good results (three.js docs).
- **Owner taste:** chunky, glossy, toy-like 3D was accepted for a hero moment. Glossy characters were rejected as
  "too shiny". Inside the app, flat 2.5D with a darker side wins.

## Colour management and tone mapping

### three.js (r152+, checked on r187)

- The working colour space is Linear-sRGB. `THREE.ColorManagement.enabled` is true by default, so hex and CSS
  colours are read as sRGB and converted.
- **Colour textures** (`map`, `emissiveMap`, UI and sprite images): set `texture.colorSpace = THREE.SRGBColorSpace`.
  **Data textures** (normal, roughness, metalness, AO): leave them at the default, `NoColorSpace`. **HDR and EXR**
  maps: use `LinearSRGBColorSpace`. glTF (`GLTFLoader`) sets these correctly; older formats often don't.
- `renderer.outputColorSpace` defaults to `SRGBColorSpace`. With post-processing, end the chain with `OutputPass`,
  which applies the tone mapping and the colour conversion. Linear render targets need `HalfFloatType`.
- `renderer.toneMapping` defaults to `NoToneMapping`. The choices:
  - `NeutralToneMapping` (Khronos PBR Neutral): keeps brand and product colours close to true. This is the owner's
    house look, at exposure 1.0 (1.05 for the desktop mascot).
  - `AgXToneMapping`: photoreal highlights; bright colours roll off toward white.
  - `ACESFilmicToneMapping`: a filmic look; saturated brights shift in hue more than with AgX. Compare a still
    before choosing it.
- `material.toneMapped = false` is ignored with post-processing or render targets. To get exact brand colours,
  draw text and logos on a 2D canvas after the 3D frame is copied in. The what-if pipeline does this.
- A `ShaderMaterial` must do its own output conversion: add the `colorspace_fragment` chunk.

### Blender

- **AgX** has been the default view transform for new files since 4.0, replacing Filmic, which is now deprecated.
  Over-exposed colours go toward white, as on a real camera, and the manual gives it 16.5 stops of range. The
  owner used the look "AgX - Medium High Contrast" at exposure 0.6.
- **Khronos PBR Neutral** is for product shots where colours must stay accurate. **Standard** applies only the
  display conversion; use it for flat graphics, exact brand colours and video editing. **False Color** shows a
  heat map for checking exposure.
- PNG and JPEG are saved with the view transform applied (display space). OpenEXR stays scene-linear with no loss;
  use it when compositing or grading follows.

## Cycles render settings (Blender 4.5 LTS; defaults read from its source)

| setting | default | do |
|---|---|---|
| Samples | 4096, adaptive on, noise threshold 0.01 | cap at 128–256 for animation; the owner used 192 on an RTX GPU |
| Denoise | on: OpenImageDenoise, Albedo + Normal passes, prefilter Accurate, quality High | keep on; OptiX denoises faster on NVIDIA; "Use GPU" needs extra VRAM |
| Max bounces | total 12 (diffuse 4, glossy 4, transmission 12, transparent 8) | the owner used 8 total; raise transparent bounces for stacked alpha cards |
| Clamp | direct 0 (off), indirect 10 | lower indirect if fireflies remain; it also dims real highlights |
| Filter Glossy | 1.0 | keep |
| Caustics | reflective and refractive on | turn both off unless the shot needs them (very noisy) |
| Motion blur shutter | 0.5 frame (a 180° shutter) | keep for film motion; bake physics and particles first |
| Persistent Data | off | on for animations: faster re-renders, more memory |
| Tile size | 2048 | 1024 or 512 if memory runs out |
| Device | CPU | GPU with OptiX if the driver offers it, else CUDA; print which one ran |

- **Render image sequences** (PNG, or EXR for grading), never straight to a movie. A crash then costs one frame, and
  you can re-encode cheaply. Turn Overwrite off and Placeholders on when several machines share a folder. The
  owner's `scene.py` skips frames that already exist on disk, so a restarted pod resumes.
- **Command line** (arguments run in order, so `-a` or `-f` goes last):
  `blender -b file.blend -o //out/frame_#### -F PNG -s 1 -e 96 -a`. For a scene built by script:
  `blender -b -P scene.py -- --samples 192 --device OPTIX`.
- **Denoised animation can shimmer** at low sample counts. Scrub a moving shot at full speed, and raise the samples
  if surfaces boil.
- **Assets:** the owner used Poly Haven (CC0) models and textures.
- **GPU renders** go on RunPod (the `runpod` skill: ask first, one pod, tear it down). The owner's pod job
  installed the Blender 4.5 LTS tarball, rendered with OptiX, and converted frames to WebP on the pod.

## three.js offline render setup (the owner's what-if pipeline)

- **Page** (`engine/page.html`): a `WebGLRenderer` with `antialias: false` (MSAA happens in the render target),
  `preserveDrawingBuffer: true` and `powerPreference: 'high-performance'`. `setPixelRatio(1)`, with the size set
  explicitly. PCF shadows, `NeutralToneMapping` at exposure 1.0, sRGB output. Fonts are loaded before the first
  frame.
- **Stage** (`lib/world.js`): `EffectComposer` on a `WebGLRenderTarget` with `samples: 4` and `HalfFloatType`,
  then `RenderPass`, then `GTAOPass` (radius 0.35, blend 0.8), then `OutputPass`.
- **A shot** is `build(ctx) → { dur, frame(t, out) }`: every frame is a pure function of t. Frames are captured as
  JPEG (q 0.93), piped to ffmpeg (x264, CRF 17, yuv420p, faststart), at 1080×1920 and 30 fps. That runs about
  0.25 s a frame on the laptop GPU.
- Text and HUD go on a 2D canvas over the copied 3D frame, so they are never tone-mapped and stay sharp.

## Real-time three.js (apps, the Electron desktop mascot, artifacts)

- **Measure:** `renderer.info.render.calls`, `.triangles` and `renderer.info.memory` (geometries, textures).
  Rising memory counts mean a leak.
- **Draw calls:** about 100 is a common mobile budget; desktops handle several hundred (community guidance, not an
  official limit). Every mesh costs at least one draw call.
  - Merge static geometry (`BufferGeometryUtils.mergeGeometries`). The manual's globe went from under 20 fps to
    60 fps by merging about 19,000 boxes into one.
  - Use `InstancedMesh` for many copies of one geometry and material. Set `instanceMatrix.needsUpdate = true` after
    `setMatrixAt`.
  - Use `BatchedMesh` for different geometries that share one material.
- **Textures:** 2048 or below unless it is a hero asset. A 4096² RGBA texture is 64 MiB of VRAM, about 85 MiB with
  mipmaps. KTX2/Basis cuts GPU memory 4–8×.
- **Resolution:** `Math.min(devicePixelRatio, 2)`. The manual advises against plain
  `setPixelRatio(devicePixelRatio)` for heavy scenes; size the drawing buffer yourself.
- **Shadows:** 512–1024 on mobile, 1024–2048 on desktop. Point-light shadows render six times. Keep to about 3
  dynamic lights.
- **Frame budget** (the desktop mascot, an always-on widget):
  - full rate only while it moves;
  - about 30 fps when idle and the window has focus, about 20 fps when it doesn't;
  - nothing while hidden (`document.hidden`);
  - `prefers-reduced-motion` slows the float;
  - `powerPreference: 'low-power'`, `alpha: true`;
  - frame-rate-independent damping (see `timing-easing.md`).
- Render on demand when nothing animates: request one frame per change.
- **Dispose** geometries, materials, textures (and `ImageBitmap.close()`) and render targets when they go. A
  material's dispose doesn't free its textures.
- **claude.ai artifacts:** load three.js as a classic UMD `<script src>`, not an import map. Modules passed local
  review but failed once published (`design-pass`).
