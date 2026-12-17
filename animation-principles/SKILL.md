---
name: animation-principles
description: Craft rules for agent-built 2D, 2.5D and 3D motion, with numbers. Covers the 12 principles, timing and spacing at 24/30/60 fps, holds and beats, easing curves and springs, camera moves and the 180° rule, acting and readable poses, 9:16 staging and safe zones, character rigs and arms, and for 3D: lighting, PBR, colour management (sRGB/AgX/Neutral), Blender Cycles, three.js and Remotion render settings, loops, real-time performance and headless-render gotchas. Use when animating a character or mascot, a reel or Short, a promo film, a 3D scene or loop, when planning camera moves, when something "looks stiff", "floaty", "robotic", "jittery", "too 3D", "cheap" or "AI", and before any render.
---

# Animation principles

The owner judges motion by eye, at real size and speed, and has rejected work that passed every check. Most
rejections had the same few causes: motion built from keyframe loops instead of poses, camera moves without ease,
jittered pieces, a third arm on a reach, props that float or pass through hands, frames too busy to read. This
skill is the craft that prevents them. The numbers come from the owner's references and verdicts. Measure your own
film against them with `film-ear-eye` instead of judging by feel.

Related skills: the idea comes first (`short-reel-method`), then the owner's taste (`design-pass`). Measure with
`film-ear-eye`, get a critic on the stills with `art-director-round`, and check `laptop-safe` or `runpod` before
heavy renders. Hooks, packaging and posting are in `short-video-growth`; UI transition durations are in
`design-principles`.
Details: `references/timing-easing.md` (frames, holds, curves, springs, loops), `references/3d-render.md` (light,
PBR, colour, Cycles, three.js, performance), `references/headless-render.md` (deterministic rendering, encoding,
flash check), `references/sources.md`.

## Order of work

1. **Start from references.** Take two or three pieces the owner likes. Tear them down at 6 fps or more, full size,
   with the audio: one line per shot, plus the look rules (palette count, what is on screen at once, blur, bloom, 3D).
   Then measure them with `film-ear-eye/scripts/eye.py`; their table is your target. (On 2026-11-20 a reel built
   from 2 fps thumbnails missed that its reference was voice-led, with bloom and depth of field. The owner called it "AI slop".)
2. **Lock the sound** (voice, song, beat) before animating, then animate to it.
3. **Key poses as stills first.** Every pose reads as a silhouette. A new look gets the owner's OK on stills first.
4. **Block pose to pose** in seconds. Then breakdowns, then spacing and easing, then overlap and secondary action.
   Camera last.
5. **Before rendering**, run the checklist at the end of this file.

## The 12 principles, as rules for agent-built work

From Thomas & Johnston, *The Illusion of Life* (1981).

| Principle | Rule here |
|---|---|
| Squash & stretch | Keep the volume: 2D `sx = 1/sy`, 3D `sx = sz = 1/√sy`. Squash from the contact point (feet, base), not the centre. Use it on landings, hops, surprises and takes, never on rigid props, text or UI. In proportion, never rubbery: a poke squish of about 8 %, a breath of about 1 %. A bouncy squash-and-confetti promo was called "childish" for a serious product. |
| Anticipation | A small move the other way, 0.17–0.25 s, before every big action. A character looks before it acts. |
| Staging | One idea per shot and one focal action. The rest of the frame stays calm (eye.py busy-ness ≤ 5). Faces readable at 390 px wide. |
| Straight ahead / pose to pose | Agents work pose to pose: keys at times in seconds, eased between. Straight ahead is for simulation only (fire, smoke, liquid, cloth, particles), seeded and deterministic. |
| Follow-through & overlap | Ears, tails, stalks, cloth, papers and liquid surfaces lag the body by about 0.05–0.15 s and settle after it stops. Nothing stops dead all at once. |
| Slow in / slow out | Every pose change and every camera move eases. Curves are below. |
| Arcs | Hands, heads and thrown things travel on arcs. Interpolating a position between two keys gives a straight line, so add an off-line breakdown key or rotate around the pivot (shoulder, elbow). |
| Secondary action | Blinks, breath, eye darts, a tail flick. They support the main action and never compete with it. Background extras are never frozen for 5 s or more. |
| Timing | Frame count is weight. Heavy things start slowly and settle long; light things are quick. A take: start, anticipation (0.17–0.25 s), accent reached in ≤ 0.12 s, settle (about 0.3 s), then a hold. |
| Exaggeration | Push the pose, not the decoration. Expressions must read at phone width, and every thumbnail face needs its own extreme expression (two alike were called out). Brand and enterprise films are restrained in acting and decoration (no bounce, lens flares, grain, particles or blobs) but never in pace: a new thing on every beat. Slow, quiet "cinematic" cuts were rejected as often as gimmicky ones. |
| Solid drawing | One light direction, consistent perspective, real scale for props next to the cast, contact shadows. 2.5D means flat shapes with a darker side, a lighter belly and small white glints. |
| Appeal | Each character has its own silhouette and shape language, drawn from its concept. The default mascot (one recoloured squircle, round eyes with highlight dots, blush circles) was rejected as generic. "Make it alive" means motion and expression on the existing design, not a redesign. |

## Timing, holds and beats

- **Author in seconds** and convert to frames only at render time (owner rule for the 60 fps films). A frame lasts
  41.7 ms at 24 fps, 33.3 ms at 30 and 16.7 ms at 60. A rule written in frames breaks when the fps changes:
  offsets measured on a 30 fps preview doubled on the 60 fps master.
- **Pose, hold, pose.** In a story reel the picture rests at least 60 % of the time. Hold 0.5–1 s after an action
  and 1.0–1.5 s on the punchline reaction (up to about 2 s), nearly still: a blink and a breath only.
- **Beats:** one beat is 60/BPM seconds (0.5 s at 120 BPM). Land pose changes and cuts on beats or syllables.
- **On ones and twos:** a drawn 2D character may run on twos at 24 fps (12 drawings a second). The camera, pans
  and anything the eye tracks run on ones. Never add stop-motion jitter or line boil. The owner rejected pieces
  shifting ±1.6 px and ±0.35° per drawing as "shaking", and an 8 fps line boil as low effort.
- **Words on screen** stay up 0.3 s per word plus 0.5 s.

## Easing

- **Camera:** `cubic-bezier(0.55, 0, 0.25, 1)`. Its speed peaks at 0.41 of the move: a decisive start and a long
  settle. Never linear, never ease-out only (that starts at full speed, a jolt), and never a glide with an
  even-speed middle (it reads as linear). A motion designer's note on the owner's reels (2026-10-29): "use more
  easing on camera movement".
- **A→B moves:** use an asymmetric in-out that peaks at 0.35–0.45. Entrances ease out (cubic for calm, quint or
  expo for a slam); exits ease in and run shorter. Falls ease in (gravity), then squash, then settle.
- **Overshoot** only on deliberate impacts: at most 4 %, settled within 0.25 s (owner rule). `easeOutBack`
  overshoots about 10 %. Remotion's default spring (mass 1, stiffness 100, damping 10) overshoots about 16 %;
  damping 14 gives 4 %, and 20 or more gives none.
- **Springs** are for things that follow live input: a cursor, a drag, a mascot flying to a spot. The camera never
  spring-follows a live target. Use designed keyframes or a low-passed path, with zero roll and at most one change
  of direction per move.
- **Real-time damping** must not depend on the frame rate: `x += (target - x) * (1 - Math.exp(-rate * dt))`.
- **Zoom in log space** (interpolate log(scale)), or the zoom seems to speed up and the anchor drifts.

## Acting and readable poses

- **Order:** eyes lead, the head follows, the body comes last. (In the desktop mascot the eyes damp at 16/s and
  the head at 4.5/s.)
- **Silhouette test:** fill the characters black and remove the text. Each pose, and the change between key stills,
  still reads.
- **Eyelines** point at what matters and match across cuts. A character reacts only to what it can see or hear.
- **No two characters share a pose.** One moves broadly at a time. Give each its own rhythm: quick pops, slow and
  soft, or still with only the eyes moving.
- **Idle life:** breath; irregular blinks (0.1–0.16 s long, every 2–6 s, sometimes a double); eye darts. Never a
  loop the viewer can spot.
- **Animals** need real anatomy and gait cycles (walk, trot, gallop with weight), never rigid sliding shapes.
  Render a still of each animal before building scenes. (2026-12-06: the people landed; the animals "look and move"
  badly.)
- **The first frame** shows someone already doing something. In a Short, the premise must be visible in the first
  1.2 s. A calm opening holds worse than a fall into a pool.

## Staging and composition in 9:16

- **Safe zones:** keep words and key action out of the top 12 % and the bottom 20 % (owner rule, organic posts).
  Ads are stricter: third-party summaries of the platforms' guides give about 14–15 % top, 35 % bottom and up to
  10 % on the right, where the like and comment column sits. Captions never cover a face, a hand or the prop the
  shot is about. In product films, captions go in the margin, outside the phone.
- **Framing:** the subject sits on a third or is deliberately centred. Headroom stays consistent. No head, foot or
  hand is cut by the edge unless the crop is the point. No empty area over about a quarter of the frame without a
  purpose.
- **Depth:** foreground, middle and background. The background is calmer and darker in value than the characters;
  check the still in greyscale.
- **Contact:** feet on the ground line, hands on what they hold, sitters on seats, contact shadows under everything,
  correct depth order. Draw a held prop after the figure, in world units. Limbs never pass through props: a hand
  grips the front edge or is fully hidden behind it.
- **Cropping 16:9 to 9:16:** measure the crop box from pixel edges, never by eye. One crop took three renders by eye.

## Camera language

- **Shot sizes:** a small fixed set (wide, medium, close), each at one scale for the whole piece. Neighbouring shots
  differ clearly, or the cut reads as a jump.
- **Moves:** repositioning moves last 0.4–0.6 s (pro median about 0.45 s). Slow pushes stay under about 5 % of the
  frame width per second. Every move leaves and lands at rest. At most 3 punch-ins per piece, only on a reveal, a
  reaction or the climax, and at most one crash zoom. No shake unless something lands.
- **Cuts:** a story reel runs 15–45 cuts a minute with varied lengths (long, short, short, long). The camera moves
  40–60 % of the time while the picture rests at least 60 %. A music or trend reel cuts or punches in every 0.5–2 s,
  with its first hit inside 0.3 s.
- **One-shot promo or brand film:** a different shape from a story reel, so the move and rest numbers above don't
  apply. One continuous camera journey through every scene, no hard cuts, with a line or object the camera follows
  from one subject to the next. Travels between scenes take 0.6–0.8 s, moves run about 1.3 s (median), and the
  camera moves about 60 % of the time. Promos cut scene to scene or joined with wipes read as frames that don't
  belong to each other; the one-shot versions were the ones accepted (2026-11).
- **180° rule:** draw a floor plan with each character's place and facing, the props and the line, and check every
  shot against it. Cross the line only with a camera move across it or a neutral shot on it.
- **Cut on action:** the movement continues across the cut. Use match cuts where the space changes, and hide app
  page changes under a match or a wipe.
- **Motion blur:** a 180° shutter blurs over half a frame (Blender's default shutter is 0.5). Blur per element only,
  never on text. Never put depth-of-field blur on text either.

## Rigs and limbs (owner lessons)

- **A reach is the rig's own arm,** blended from its rest pose with IK. Never draw a second arm for a reach. On
  2026-11-11 arms turned into thin sticks and a third arm popped in on grabs.
- **Arm stretch stays at 0.8–1.15 of the drawn length.** Volume-preserving stretch thins the limb. To reach
  further, the body leans, hops or steps, or you cut to an insert. Or move the prop to where the hand can be.
- **Picking up a prop:** swap the hand drawing on one frame.
- **Count the arms** on stills, one a second plus one at every grab: two per character, none thin.
- **Small sizes:** at 20–40 px, simple eased loops beat skinned two-bone rigs. The owner picked the older loops
  over the new rigs, whose arms looked wrong and whose motion was less smooth.
- **Full-size characters** need per-frame principles, not CSS keyframe loops. Version 1 of an emote sheet, built
  from CSS loops, felt like a "robot without emotion". Version 2 had anticipation, squash, overlap, blinks and eyes
  that lead, and the owner said "on point".
- **2.5D, not too 3D:** real 3D was liked but "too 3D" for a calm app. Flat vector with a darker side reads
  premium. No gloss streaks or light bands on characters ("too shiny").
- **Fade a figure as one picture** (offscreen, then composite). Fading each stroke lets the limbs show through
  the body.
- **App and desktop mascots idle only:** float, blink, eyes following the cursor. No reactive bouncing, and it
  stays where it is put (owner 2026-12-09: the constant bouncing was "annoying").

## 3D in brief (details in `references/3d-render.md`)

- **Light:** one key from one side (30–45° off the camera axis and 30–45° up), a fill at about half the key's
  brightness from the other side, a rim from behind. A warm key against a cool fill or rim is a safe default.
  Keep the same key for every shot of a scene.
- **PBR:** metalness is 0 or 1 (painted metal is 0). Non-metal base colour stays between 30 and 240 in sRGB,
  never pure black or white. Surface variation lives in roughness. Always give the scene an environment map.
- **Colour:** light in linear. Colour textures are sRGB; normal, roughness, metalness and AO maps stay NoColorSpace;
  output is sRGB. Pick a tone mapping: Neutral (Khronos PBR Neutral) when brand or product colours must stay
  true (the owner's three.js look); AgX for photoreal highlights (Blender's default since 4.0); Standard, or none,
  for flat graphics that must hit an exact hex.
- **Cycles:** cap the samples (the default is 4096) at 128–256, with denoising on. The owner used 192 samples,
  OptiX, AgX Medium High Contrast and exposure 0.6. Render resumable PNG or EXR sequences, then encode.
- **Loops:** every periodic term completes a whole number of cycles over the loop. Render frames 0 to N−1, because
  frame N is frame 0. Design the last 2 s backwards from frame 0.
- **Real time:** stay at or under about 100 draw calls on mobile (`renderer.info.render.calls`). Use
  `InstancedMesh` or `BatchedMesh`, keep textures at 2048 or below, cap the pixel ratio at 2, cap the frame rate
  when idle and stop when hidden, and dispose what you drop.
- **Where to render:** three.js renders on the laptop (0.25 s a frame). A cloud pod was 3–6 s a frame. GPU pods
  are worth it for Cycles.

## Before you render

1. **The look is approved.** For anything new, the owner has OK'd the stills.
2. **Stills of every shot**, at full size and at 390 px (`art-director-round/scripts/stills.py`). Count the arms
   and check contact, depth order, frame edges, safe zones, captions and greyscale separation.
3. **A separate critic** runs `art-director-round`. Render only on a PASS. The owner's eye still decides.
4. **Measure a draft** against the references with `film-ear-eye` (`eye.py` and `ear.py`): hold share, move length,
   `t_peak` 0.35–0.45, jerk, busy-ness, cuts a minute, loudness.
5. **Flashes:** a full-frame brightness change flashes at most 3 times in any second, ideally 2 (WCAG 2.3.1). The
   check command is in `references/headless-render.md`.
6. **The loop seam** jumps no more than a normal frame step does. Same file, same section.
7. **Heavy jobs:** go through `laptop-safe`, one heavy render at a time. Cloud GPUs go through `runpod`, and you ask
   first.
8. **Report** the numbers and the honest weak spots, not "looks good".

## What is standard and what is the owner's

The 12 principles, the 180° rule, the shutter rule, PBR and colour management are standard practice (see
`references/sources.md`). The hold shares, move lengths, peak position, overshoot limit, arm stretch and the
12 %/20 % safe zone were measured on the owner's references or set by the owner's verdicts. Re-measure them when a
new reference or new account stats disagree.
