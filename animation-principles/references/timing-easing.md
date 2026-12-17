# Timing, easing, springs and loops

## Frames and seconds

| fps | one frame | 0.1 s is | where it is used here |
|---|---|---|---|
| 24 | 41.7 ms | 2.4 frames | film-like 2D; Blender's default. A drawn character may go on twos (12 drawings/s). |
| 30 | 33.3 ms | 3 frames | the three.js what-if Shorts (1080×1920 at 30 fps) |
| 60 | 16.7 ms | 6 frames | promo films and UI-heavy motion (owner rule: 60 fps, all timings in seconds) |

- Keep every timing in seconds and convert at the render boundary: `frame = Math.round(t * fps)`.
- When the fps changes, re-derive anything that was counted in frames. A 3-frame mouth shape is 100 ms at 30 fps and
  only 50 ms at 60, which is too short to read. Hold each mouth shape for about 0.1 s.

## Measured targets (eye.py numbers from pro references and the owner's verdicts)

| | target | notes |
|---|---|---|
| picture at rest, story or dialogue reel | ≥ 60 % | a creative director's own reels: 67–87 %; the earlier reels they called badly paced: 39–46 % |
| picture at rest, brand film with cuts | 45–55 % | pros about 50 %; the rejected v1 had 34 % |
| picture at rest, one-shot promo (one camera journey, no cuts) | about 35–40 % | a different genre: the accepted one-shot spec ad rested 36 %, camera moving 61 %, moves median 1.31 s, travels between scenes 0.6–0.8 s. Don't judge it by the cut-film rows |
| hold after an action | 0.5–1 s | so the action reads |
| punchline / reaction hold | 1.0–1.5 s, up to about 2 s | nearly still: a blink and a breath |
| camera repositioning move | 0.4–0.6 s | pros' median about 0.45 s; the rejected v1 had 0.77 s |
| slow push | < 5 % of frame width per second | |
| where a move's speed peaks (`t_peak`) | 0.35–0.45 | 0.5 = symmetric; near 0 = no ease-in |
| `jerk_med` | ≤ 110 | |
| busy-ness (median frame change ×1000) | ≤ 5 | one focal action at a time |
| cuts per minute, story reel | 15–45 | varied lengths |
| music or trend reel | a cut or punch-in every 0.5–2 s; first hit ≤ 0.3 s | first-second frame change 5.5–17 in Duolingo's reels |
| take | anticipation 0.17–0.25 s, accent ≤ 0.12 s, settle about 0.3 s | |
| blink | 0.1–0.16 s, every 2–6 s, about 1 in 5 a double | the desktop mascot |
| text on screen | 0.3 s per word + 0.5 s | |
| a Short's first frames | the premise visible within 1.2 s | stay rate decides reach |

One beat lasts 60 / BPM seconds: 0.6 s at 100 BPM, 0.5 s at 120 BPM.

## Curve cheat sheet

`t_peak` is where the speed peaks, as a fraction of the move's time. It was computed by sampling each curve, so it
compares directly with eye.py's `t_peak`.

| curve | cubic-bezier | t_peak | overshoot | use for |
|---|---|---|---|---|
| **smooth** (owner camera default) | 0.55, 0, 0.25, 1 | 0.41 | 0 | every camera move |
| **cam** (piecewise, below) | p = 0.36 | 0.36 | 0 | camera repositions, punch-ins |
| ease (CSS default) | 0.25, 0.1, 0.25, 1 | 0.21 | 0 | small UI moves; too front-loaded for a camera |
| ease-in-out | 0.42, 0, 0.58, 1 | 0.50 | 0 | symmetric; reads mechanical on long moves |
| easeInOutSine | 0.37, 0, 0.63, 1 | 0.50 | 0 | floats, breath, pendulums, anything that loops |
| easeInOutCubic | 0.65, 0, 0.35, 1 | 0.50 | 0 | objects moving A→B |
| easeInOutExpo | 0.87, 0, 0.13, 1 | 0.50 | 0 | a whip or transition on a beat: long rests, very fast middle |
| easeOutCubic | 0.33, 1, 0.68, 1 | 0.00 | 0 | calm entrances; never the camera |
| easeOutQuint | 0.22, 1, 0.36, 1 | 0.00 | 0 | snappy UI entrances |
| easeOutExpo | 0.16, 1, 0.3, 1 | 0.00 | 0 | kinetic type slams, hard decisive arrivals |
| easeOutBack | 0.34, 1.56, 0.64, 1 | 0.00 | ~10 % | cartoon pop; above the 4 % rule, use rarely |
| easeInCubic | 0.32, 0, 0.67, 0 | 1.00 | 0 | exits, falls into an impact |

The bezier values are from easings.net and the CSS spec. In Remotion, use
`interpolate(frame, [a, b], [x, y], { easing: Easing.bezier(0.55, 0, 0.25, 1), extrapolateLeft: 'clamp',
extrapolateRight: 'clamp' })`. The default extrapolation is `'extend'`, which keeps moving past the range.

### An asymmetric in-out with its peak at p

This is the reel kit's `lead` (p = 0.4) and `cam` (p = 0.36). It is quadratic before the peak and cubic after, and
both the value and the speed are continuous at p:

```js
const lead = (p) => { const b = 1 / ((1 - p) ** 2 * (1 + p / 2)), a = 3 * b * (1 - p) ** 2 / (2 * p);
  return (k) => (k < p ? a * k * k : 1 - b * (1 - k) ** 3); };
const cam = lead(0.36);   // a = 3.531, b = 2.069
```

## Springs

A damped spring has the damping ratio ζ = c / (2√(k·m)). Below ζ = 1 it overshoots by exp(−ζπ / √(1 − ζ²)).

| spring | ζ | overshoot |
|---|---|---|
| Remotion default: mass 1, stiffness 100, damping 10 | 0.50 | 16 % |
| mass 1, stiffness 100, damping 14.3 | 0.72 | 4 % (the owner's ceiling, for impacts only) |
| mass 1, stiffness 100, damping ≥ 20 | ≥ 1 | none (critically damped or more) |
| desktop mascot flying to a spot: k 24, ζ 0.82 | 0.82 | ~1 % |

- Remotion's `spring({ frame, fps, config: { damping, stiffness, mass, overshootClamping } })` also accepts
  `durationInFrames` (stretches the curve to fit) and `delay`. `overshootClamping: true` stops at the target.
- In real-time code, use semi-implicit Euler with a clamped dt:
  `v += (k * (goal - x) - c * v) * dt; x += v * dt;` with `dt = Math.min(dt, 0.05)` and `c = 2 * Math.sqrt(k) * ζ`.
- For smoothing that doesn't depend on the frame rate:
  `x += (t - x) * (1 - Math.exp(-rate * dt))`. The mascot uses rate 16 for the eyes, 4.5 for the head and 8 for
  the lean.
- Never put the camera on a spring that follows a live target (owner rule after the 4K promo). Use keyframes, or a
  low-passed path with no overshoot.

## Arcs and spacing

- Linear interpolation of position between two keys makes a straight line. To get an arc: add a breakdown key off
  the line, rotate around the joint, or move along a quadratic Bézier with an eased `u`.
- Spacing is the gap between positions on successive frames. Easing bunches them near the keys. An even gap reads
  as mechanical, except for machines.
- Stretch along the direction of motion: rotate the scale axis to the velocity, and only while the speed is high.

## Loops that loop

- Pick the loop length T first. Every periodic term is `sin(2π·n·t / T + φ)` with a whole number n.
- Loop noise by sampling it on a circle: `noise(cos(2πt/T)·r, sin(2πt/T)·r)`. Use seeded random lists that wrap,
  for blinks for example.
- Render frames 0 to N−1, where N = T·fps. Rendering frame N duplicates frame 0, and the loop hitches.
- Design the last 2 s backwards from frame 0. An unseamed loop end was one of the owner's notes on a promo.
- A reel may loop as a whole. It must not repeat an action loop inside itself (the same hop every 4 s, a door that
  keeps reopening).
- Check the seam with the commands in `headless-render.md`.
