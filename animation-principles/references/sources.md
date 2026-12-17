# Sources

All accessed 2026-12-10. Summarised, not copied. Where a page refused automated fetching, the source named here is
the copy that was actually read.

## Animation and film craft

- Frank Thomas & Ollie Johnston, *The Illusion of Life: Disney Animation* (1981): the origin of the 12 principles.
  Read via https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation (the list, volume in squash and
  stretch, slow in/out, arcs, timing).
- On ones, twos and threes: https://en.wikipedia.org/wiki/Traditional_animation
- The 180° rule and how to cross it: https://en.wikipedia.org/wiki/180-degree_rule
- Cutting on action: https://en.wikipedia.org/wiki/Cutting_on_action
- Shot sizes: https://en.wikipedia.org/wiki/Shot_(filmmaking)
- The 180° shutter (exposure 1/(2 × fps), 1/48 s at 24 fps): https://en.wikipedia.org/wiki/Rotary_disc_shutter
- Three-point lighting (placement, a fill of about half the key): https://en.wikipedia.org/wiki/Three-point_lighting
- Photosensitive flashes, at most 3 in any second: https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html

## Easing and springs

- CSS easing keywords (ease, ease-in, ease-out, ease-in-out as cubic-bezier): https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function
- Penner-style curves as cubic-bezier, from easings.net's own data file:
  https://raw.githubusercontent.com/ai/easings.net/master/src/easings.yml
- Remotion `spring()` (defaults mass 1, damping 10, stiffness 100; overshootClamping, durationInFrames, delay):
  https://www.remotion.dev/docs/spring
- Remotion `interpolate()` (extrapolation defaults to 'extend'; Easing.bezier): https://www.remotion.dev/docs/interpolate
- Frame-rate independent damping: https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/
- Peak positions (`t_peak`), overshoot percentages and spring damping ratios in `timing-easing.md` were computed
  from these definitions (sampled curves; ζ = c/(2√(km)); overshoot = exp(−ζπ/√(1−ζ²))).

## Blender (docs.blender.org refuses automated fetches, so the manual's source and Blender's code were read)

- Sampling, noise threshold, denoisers and input passes:
  https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/render_settings/sampling.rst
- Light paths, clamping, filter glossy, caustics:
  https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/render_settings/light_paths.rst
- Motion blur shutter: https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/render_settings/motion_blur.rst
- Persistent data, tiles: https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/render_settings/performance.rst
- Overwrite, placeholders, image sequences before movies:
  https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/output/properties/output.rst
- Command-line rendering and argument order:
  https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/advanced/command_line/render.rst
- View transforms (Standard, Khronos PBR Neutral, AgX, Filmic deprecated, False Color; saving PNG vs EXR), from the
  Debian copy of the 4.3 manual: https://sources.debian.org/src/blender-doc/4.3-1/manual/render/color_management.rst
- AgX replacing Filmic as the default in new files (Blender 4.0 release notes, read through search results):
  https://wiki.blender.org/release_notes/4.0/color_management/
- Cycles defaults in 4.5 LTS (samples 4096, adaptive threshold 0.01, OIDN with albedo and normal, Accurate
  prefilter, bounces 12/4/4/12/8, indirect clamp 10, filter glossy 1.0):
  https://projects.blender.org/blender/blender/raw/branch/blender-v4.5-release/intern/cycles/blender/addon/properties.py
- Default motion blur shutter 0.5 and 24 fps:
  https://projects.blender.org/blender/blender/raw/branch/blender-v4.5-release/source/blender/makesdna/DNA_scene_defaults.h

## three.js

- Colour management (working space, texture colour spaces, OutputPass, render targets):
  https://raw.githubusercontent.com/mrdoob/three.js/dev/manual/pages/color-management.html
- Merging geometry (the 19,000-box globe example): https://raw.githubusercontent.com/mrdoob/three.js/dev/manual/pages/optimize-lots-of-objects.html
- HD-DPI and pixel ratio: https://raw.githubusercontent.com/mrdoob/three.js/dev/manual/pages/responsive.html
- Disposal: https://raw.githubusercontent.com/mrdoob/three.js/dev/manual/pages/how-to-dispose-of-objects.html
- Rendering on demand: https://raw.githubusercontent.com/mrdoob/three.js/dev/manual/pages/rendering-on-demand.html
- Source r187, as installed in the owner's what-if pipeline (tone-mapping constants, defaults of `toneMapping` and
  `outputColorSpace`, `Material.toneMapped` being ignored with post-processing, `InstancedMesh`, `BatchedMesh`,
  `renderer.info`): https://github.com/mrdoob/three.js/tree/dev/src
- Colour management background: https://www.donmccurdy.com/2020/06/17/color-management-in-threejs/
- Performance numbers (about 100 draw calls on mobile, textures ≤ 2048, texture memory, KTX2, shadow sizes);
  community guidance, not official limits: https://www.utsubo.com/blog/threejs-best-practices-100-tips

## Materials

- Metalness 0/1, reflectance, roughness: https://www.marmoset.co/posts/physically-based-rendering-and-you-can-too/
- Base colour ranges (non-metal 10–240, metal 170–255 sRGB): https://google.github.io/filament/notes/material_properties.html
- Dark floor of 30–50 sRGB (Substance PBR Guide, read through search results):
  https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2

## Remotion rendering

- Why renders flicker (frame-driven animation, random(), delayRender, asset components): https://www.remotion.dev/docs/flickering
- `--gl` options (angle-egl on a cloud GPU, swangle without one, angle's memory leaks): https://www.remotion.dev/docs/gl-options

## 9:16 safe zones (third-party summaries; the platforms do not publish one fixed box for organic posts)

- Meta Reels ads, about 14 % top, 35 % bottom, 6 % sides: https://blog.adnabu.com/meta-ads/meta-safe-zones/ and
  https://billo.app/blog/meta-ads-safe-zones
- YouTube vertical ads, about 288 px top, 672 px bottom, 192 px right on 1080×1920:
  https://reap.video/blog/short-form-video-safe-zones
- The organic rule here (top 12 %, bottom 20 %) is the owner's own.

## The owner's lessons (brain archive memories; find any with `python3 ~/.agents/si/brain/brain.py search <name>`)

- **Faceless channels:** art-feedback (no line boil, designed sets, real action), staging-feedback (depth order,
  contact, edges, frozen extras), review-feedback-ep1-3 (animal design and gaits), doodle-pipeline (stage lint,
  ghost fades, flash limit, canvas bugs), crazy-cube-channel and crazycube-idea-taste (first-frame premise, stay
  rates), shorts-format (the first 1.2 s, measured crops), runpod-render-pod (three.js is slower on a pod).
- **Mascot reels and promo films:** feedback_reel_arms, feedback_cast_generic, feedback_reel_storytelling,
  feedback_reel_punchline (no jitter or stepped camera), feedback_play_design_craft (2.5D, not too 3D; a per-frame
  emote rig over CSS loops), feedback_path_art_owner_eye (simple eased loops over heavy rigs at small sizes),
  feedback_pets_keep_design, feedback_promo_video_dead_end (the V1–V21 craft rules: seconds, 60 fps, no camera
  springs, overshoot ≤ 4 %, motion blur, encoding, CSS-3D gotchas), feedback_reference_teardown_first,
  reference_ear_tool, project_render_boxes, project_portfolio (Cycles on RunPod).
- **Desktop app:** mascot-idle-only, mascot-desktop.
- **Measured targets:** the promo pipeline's `reference/taste-profile.md` and `reference/direction-bible.md`
  (holds, move length, peak position, cut rates, camera easing).
- **Code read for settings:** the what-if three.js engine (`engine/page.html`, `lib/world.js`), the desktop
  mascot (`ui/mascot.js`), the portfolio's Cycles scene (`render/scene.py`, `render/job.sh`), and the reel kit's
  easing table (`kit/core/act.ts`).
