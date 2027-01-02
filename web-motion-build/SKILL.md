---
name: web-motion-build
description: Build, check and ship animated web pages (WebGL, three.js, GSAP and ScrollTrigger, Lenis, liquid, glass or fluid effects) so they look right, run light and deploy as a real site. Use when building a portfolio, landing page or artifact with live motion, when "the site lags", "uses too much CPU", "flickers", "screenshots come out black or frozen", a WebGL box goes blank on a phone, or when putting a static site on GitHub Pages.
---

# Animated web pages that run light

Learned building the owner's portfolio (Dec 2026, 17+ rounds, `~/portfolio/prototypes`, live at
devcrazycube.github.io). Design process and taste are in `design-pass`; this is the build and check side.

## Build

1. **One WebGL context, not one per box.** Phones keep about 8 live contexts and drop the oldest without warning:
   with 11 paint boxes, the footer and hero went blank on a phone (2026-12-11). Run the simulation on one hidden
   WebGL canvas, copy each frame into a plain 2D `<canvas>` per box (`drawImage` right after drawing), and create
   or wake work only for boxes near the viewport. Reference: `~/portfolio/prototypes/site17/js/paint.js`.
2. **Nothing runs per frame at rest.** Measured on the portfolio: idle CPU 152% → 54%, style work 608 → 18 ms/s.
   - Animate `transform`/`opacity` on the compositor. Animating an inherited custom property (a `--spin` glow ring)
     restyled the whole hero every frame.
   - Pause endless CSS animations off screen; throttle ambient motion to ~20 fps; skip work when nothing moved.
   - three.js: render on change only, pixel ratio ≤ 1.25–1.5 (up to 2 on a phone), load the bundle only where it's
     drawn (not with reduced motion), and never block parsing with it.
   - **A WebGL layer pinned to the screen trails a phone's scroll.** A phone scrolls on the compositor; a fixed
     canvas drawn on the main thread arrives a frame or more late, and the owner saw the pipes "lagging back /
     tripping". On a phone make the canvas part of the page: `position:absolute`, the screen's height plus ~45%
     above and below, moved with `translate3d(0, top)` and drawn with the camera at `top` on every draw
     (`top = clamp(scrollY - margin, 0, docH - canvasH)`, so it never makes the page longer). Between draws it
     scrolls with the content. Ignore address-bar height changes smaller than the margin. A desktop scrolling
     through Lenis on the main thread can keep the fixed canvas.
3. **Paint the hero before building the rest.** Lighthouse found the portfolio's name painting at 10.5 s on a slow
   phone: the page waited for a 500 KB 3D script, then set up every section before the intro's first frame.
   - Start the page at once. Preload the big script, but run it after the intro: running it during the intro
     took the intro's frames.
   - Set up everything below the fold when the intro ends, or at the first scroll, key or touch. Run each step in
     its own task, and drop the work if the visitor has already left the page.
   - **Never tween hundreds of elements with GSAP at load.** A `from()` stagger over ~370 grid squares recalculated
     the page's styles once per square (3.9 s on a slow phone). Use a CSS animation with `animation-delay:
     calc(var(--i) * 2.4ms)` instead.
   - Split text into lines only when it comes near the screen, and put it back together after it has played.
   - Build big 3D scenes in steps of about 12 ms, with a token so a newer build cancels an older one.
   - Measure with `Emulation.setCPUThrottlingRate` 4 plus a PerformanceObserver for `largest-contentful-paint` and
     `longtask`. Lighthouse's simulated score barely moves for a WebGL page (TBT counts the deferred work and
     every animation frame), so judge the boot by the observed paint times.
4. **No SVG displacement filter under a blurred glass surface.** `backdrop-filter: url(#lens) blur()` is
   re-rasterized on every scroll frame; it was most of the scroll lag. Fake glass with layered gradients,
   insets and shadows instead.
5. **Tubes and paths: straight segments plus arc fillets** (`LineCurve3` + small arcs in a `CurvePath`), never
   Catmull-Rom through a few points; it overshoots, and the owner saw "spaces not really straight".
6. **Scope every global CSS fix to the element that needs it.** A `box-shadow` added to liquid words also drew a
   black outline round the hidden DOM text under the glass titles ("weird outline ... all of them").
7. **Nothing shows before the page is ready.** While every page was `display:none`, the footer flashed under the
   menu on load ("double text"). Hide the footer until a page is on:
   `body:not(:has(.page.on)) footer{visibility:hidden}`.
8. **Fractional pixel edges flicker.** A canvas and a CSS box at the same fractional position rasterize a row apart
   and a live fill peeks out as a flickering line; extend the masking backing a few px past the edge.
9. **One page in a multi-page site: scope every lookup to the page on screen.** An unscoped `$('#stage')` found home's
   hidden How stage from a case page, measured it as 0×0 and drew a stray pipe at the top-left of every case page.
10. **Lenis: call `lenis.resize()` before `scrollTo` right after a page switch.** It hadn't measured the new page and
   clamped the scroll to 0, so a first visit to `/#work` stayed at the top (2026-12-12).
11. **Grep the stylesheet before naming a new class.** After many rounds, dead rules still match: a new `.ab-l` and
    `.path` picked up `grid-column:1/7`, an 18px font and monospace from old rounds and wrecked the layout. And a reset
    written as `.x li, .x li.lit{padding:0}` outranks a later `.x li{padding-left}`, so items lost their indent when lit.
12. **A fill tied to scroll ends where the scroll ends.** A last panel that was full a third of a screen before the
    bottom read as "already filled and I'm not even scrolled down". Map it to the real end
    (`end: () => ScrollTrigger.maxScroll(window)`, or the pipe front at the document bottom), and keep its text
    readable at every level: light text over the empty glass plus a dark copy clipped with the liquid's own
    clip-path, so the words change colour exactly at the surface.
13. **Blend tricks need a clean stack.** Text filled by a canvas via `mix-blend-mode` breaks (black box) if any
   ancestor creates a stacking context (transform, opacity < 1, filter, backdrop-filter, z-index on a positioned
   box). Put fixed WebGL layers at `z-index:-1` instead of wrapping sections. A scroll reveal counts too: `gsap.from({y})` leaves an
   inline `translate(0,0)` behind, and liquid words inside a revealed sentence showed dark boxes for two rounds.
   Keep reveals off any text that holds blended words, or clear the transform when the tween ends.
14. **Turn off scroll anchoring on a page that scrolls itself** (`html{overflow-anchor:none}`). After a link to a
   section landed, Chrome anchored on a line a reveal then re-split and threw the phone page 761 px down. Test
   direct links to every #section at phone size after any change near a section edge.
15. **A "fills as you read" step count comes from the scroll position, not from IntersectionObserver.** Calling
    `fill(n-1)` for steps that report "not intersecting, below the band" fires for every step on the first callback,
    so the cart started full, emptied and refilled (a shop demo, 2026-12-12). On a rAF scroll handler, count the steps whose
    top is above `innerHeight * .5`, start at 0, and act only when the count changes.

16. **Cards moved by the scroll must come to rest in place.** Sideways cards tied to every scrolled pixel stopped half-way when the
    reader did, and the owner saw at once that the active one wasn't centred. The test had only used the arrows, which
    always land right. Let the scroll pick the nearest step (`Math.round`) and tween to it (~0.75 s, ease-out); test by
    stopping at random scroll positions and measuring the active card's centre against its container's.
    Text in a step that isn't active yet stays readable: dimmed to near nothing, it looked broken when the trigger was late.
17. **An icon that "breathes" stays still; the light behind it breathes.** Animating groups inside each SVG cost 38% of a CPU core
    at rest. Whole SVG layers moved by the compositor cost 0.2%, but scaling them made every icon blurry. What was kept: a sharp, still
    icon with a soft radial gradient behind it (`::before`) whose `opacity` animates, paused off screen.
18. **In a published artifact the frame changes size after load.** ScrollTrigger kept the positions from before that, so the menu
    marker and the steps were out of line, while the local copy was fine. Read `getBoundingClientRect()` on scroll and from a
    `ResizeObserver` on the body instead of storing positions, and check the published link.

- **Product screens: use the recording, not frame 1.** The first frame of an animated recording can be mid-transition
  (a flashcard caught mid-swipe, off-centre, sat on the portfolio for weeks). Turn animated WebP or GIF recordings into
  short H.264 loops (PIL frames with their own durations piped into ffmpeg at a constant 30 fps, CRF ~26, faststart:
  1.4-3.2 MB of animated WebP became 140-320 KB). Pick each poster frame by looking. Play a film only while it is on
  screen, and in a sticky sequence only the screen that is showing.

## Check (always through `heavy`, see `laptop-safe`)

- **Measure before showing:** headless Chromium on the real GPU (`--enable-gpu --ignore-gpu-blocklist`, try
  `--use-angle=vulkan`; print `WEBGL_debug_renderer_info`), CDP `Performance.getMetrics` deltas, rAF frame times
  during a scripted scroll (p50/p95, frames over 33 ms), long tasks, idle CPU parked for 10 s, live context count.
  Scripts to copy: `~/portfolio/prototypes/site17/perf/` (method and table in `RESULTS.md`). Compare before/after
  screenshots at the same scroll points; random seeds change colours, not layout.
- **Software rendering (`--use-angle=swiftshader`) lies about motion:** a shot takes 1–40 s.
  - GSAP's lag smoothing freezes intros and page transitions: add `gsap.ticker.lagSmoothing(0)` in a debug copy
    only, never in the shipped page.
  - CSS transitions may not have advanced: read the computed style after a longer wait before calling it a bug.
  - A canvas that is black right after a scroll is a capture artefact: wait 5 s or more.
  - Smooth scroll (Lenis) keeps moving after `scrollTo`: wait before shooting.
- **Crop and zoom the joints, edges and the hand-off from the hero.** The owner zooms in; so must you.
- **Check that what you hid at a breakpoint is gone.** A phone rule `.x{display:none}` lost to an older
  `.parent .x{display:flex}`, so the old control stayed under its replacement for a round and made the page 10 px
  wider than the screen. Read the computed `display` of each hidden element, and check
  `document.documentElement.scrollWidth === innerWidth` at 360 px.
- **A phone is read, not glanced at.** Shots at one width missed a How panel whose text was cut by a fixed-height
  box, a tab row running off screen and a button arrow over its label; the owner found them after the push ("phone
  width is really rough"). Run `phone-cut.cjs` (in this folder) at 360 and 390 px: it scrolls every page and lists
  each piece of text clipped by a box or off the screen. Then shoot whole pages in strips and read each section.
  On a phone, tabs that swap a fixed-height panel become the panels stacked, each with its title.
- **Canvas-drawn text must fit the width itself.** Glass letters drawn in WebGL run wider than the DOM text they
  stand in for; on a phone "The si command" left the screen. Measure the drawn line and scale it to the container.

## Ship as a real site

- GitHub Pages user site: repo `<user>.github.io`, public, holding only the built files (keep plans and
  prototypes private). Add `.nojekyll`, `404.html`, `robots.txt`, `sitemap.xml`, an `og.jpg` at 1200×630 with
  absolute `og:image` URLs, and icons. For the portfolio, `python3 ~/portfolio/deploy.py prototypes/<build>` fills
  `~/portfolio/deploy/`.
- **Real addresses per page (`/studysync`, not `#studysync`):** ship one entry file per page as `studysync.html`,
  not `studysync/index.html`. GitHub Pages serves `x.html` at `/x` with no redirect (check: `curl -sI <site>/404`
  answers 200), so relative asset URLs keep working; a folder would redirect to `/x/` and break them. Each entry is a
  copy with its own title, description, canonical and `og:image`, since link previews never run JS. The page reads
  `location.pathname`, uses `pushState`/`popstate`, keeps the scroll spot in `history.state` for back, rewrites old
  `#page` links, and uses hash routing inside a frame (`window.self !== window.top`: a claude.ai artifact only passes
  a plain `#name`) and wherever `pushState` throws. `404.html` sends `/x/` and `/X` to `/x`.
  Test it on a local server that behaves like Pages (x.html at /x, 404.html as the 404 body), not `http.server`.
- Pushing is the owner's call: ask every time. After the push, wait for
  `gh api repos/<user>/<user>.github.io/pages/builds/latest` to read `built` with your commit, check a served
  file's hash against the local one, and load the live URL for console errors and failed requests.
