---
name: design-principles
description: The universal craft of visual and UX design, with real numbers - hierarchy and Gestalt, type scale, line length and line-height, colour and contrast, dark mode, 8-pt spacing, component states (hover, focus, disabled, loading, empty, error), forms and validation, motion durations and easing, UX laws and their misuse, WCAG 2.2 AA accessibility, microcopy, responsive and touch, and a pre-ship checklist. Use when building, reviewing or fixing any UI, page, component, form, dashboard or design system; when fixing a chat, terminal, transcript, log or file view that drops messages, won't send, won't scroll or can't copy; when something "looks off", "feels DIY", "cheap" or "inconsistent"; when asked to "check contrast", "make it accessible", "what size, spacing or duration should this be", "add the states" or "write the error messages"; and before shipping UI. For the owner's taste and process, use design-pass.
---

# Design principles

design-pass says what the owner wants a thing to look like and how to get there. This is the craft under any look.
Numbers come from standards (WCAG 2.2, Apple HIG, Android, Material, NN/g, GOV.UK, Baymard: `references/sources.md`)
or from the owner's own audits, marked "owner lesson" (stories and sources: `references/owner-lessons.md`).

## The rule under all the rules

**State each decision once, then repeat it everywhere**: one spacing scale, one type scale, one accent, one radius set,
one motion curve, one selected style, one empty-state template. A 207-finding craft audit of the owner's app found one
root cause: decisions re-made per component while the tokens and primitives existed and were bypassed. Ask of each
element: *could I predict this from rules already on screen?* and *is this a decision or a framework default*
(`window.confirm`, A-to-Z sort, a calendar opening at 00:00, a raw ISO date)? A surprise or a default is a bug.

## How to work

1. **Tokens before screens**: type, space, radius, elevation, motion and colour roles. A token nobody uses is not a
   system (owner lesson: a spacing scale existed with zero consumers while pages used raw px).
2. **One primitive layer** (Button, Surface, PageHeader, ListRow, Field, EmptyState, ConfirmDialog). Pages compose
   primitives and never restyle them inline. Design every state (below) before a component is done.
3. **Render and look**: 390 px and about 1440 px wide, both themes, keyboard only. Never show the owner a screen or
   drawing you have not rendered and looked at yourself (owner lesson: an unrendered map was rejected on sight).
4. **Run `references/checklist.md`** before shipping. For a review not anchored on yours, give screenshots to a fresh
   critic as in the art-director-round skill; test hero text, onboarding and copy with the cold-read skill.

## Hierarchy and grouping

- One dominant element per region: one largest number, one accent, one primary button. Blur the screen (about 10 px):
  the intended first thing must still win. Build it with weight and colour first, size second; about three sizes a view.
- A focal number sits a full type step above its neighbours; 2 px bigger reads as no hierarchy (owner lesson).
- Gestalt: **proximity** (gaps inside a group visibly smaller than between groups, e.g. 8 vs 24; a label sits nearest
  its own field), **common region** (one bounded area per group, no card inside a card), **similarity** (same job looks
  the same, different job looks different), **uniform connectedness** (a value, its unit and its label read as one).
- Each fact appears once per page and has one owner page; elsewhere a summary and a link. One left edge per column;
  nudge icons, play triangles and chevrons to the optical centre, not the box centre.

## Typography

- A closed scale of 6-9 sizes from one ratio: about 1.125-1.2 keeps dense app steps close, 1.25-1.333 gives marketing
  pages contrast. A working app scale: 11 / 13 / 14 / 16 / 20 / 26 / 32 / 42 px. No half pixels, no one-offs.
- Body 14-16 px in dense UI, 16 px or more for long reading; nothing meant to be read below 11 px (iOS: 17 pt default,
  11 pt minimum). Size in rem or em so text settings and 200 % zoom (1.4.4) scale the whole ramp (owner lesson: px
  headings flattened the hierarchy when a reader enlarged the text).
- Line-height: screen body 1.4-1.6 (print 1.2-1.45, Butterick); tighter as size grows: headings 1.15-1.35, display 1.05.
  Layouts must survive WCAG 1.4.12 overrides: line-height 1.5, letter 0.12 em, word 0.16 em, paragraphs 2 em.
- Measure 45-75 characters, 90 at most (`max-width: 65ch`). `ch` ignores letter-spacing: widen it for tracked text.
- Two or three weights per family, each with a job; thin weights need bigger sizes (Apple; the owner's floor is in
  design-pass). One family can carry a whole UI; a second must differ clearly (serif, or mono for code) and own a role.
- Numerals: `font-variant-numeric: tabular-nums` for counters, timers, tables and anything that updates; right-align
  number columns; group digits, show units, relative time with the absolute time on hover.

## Colour

- Components use **roles**, never hex: background, surface, sunken, text 1-3, border subtle and strong, accent (with
  hover and text variants), focus, success, warning, danger, info (each with a text-safe variant).
- Ramps of about 12 steps (Radix map): 1-2 app backgrounds, 3-5 component fills (rest, hover, pressed), 6-8 borders
  (8 = strong border and focus ring), 9-10 solid fill and its hover, 11-12 text. Tint neutrals slightly toward the brand
  hue; pure #000 and #fff look harsh (owner lesson, see design-pass).
- Ration the accent to the one thing to notice per view; accent on decoration hides the real call to action.
- Status colour: one meaning, one colour, always with text or an icon (WCAG 1.4.1). Colour by value through one
  threshold helper (owner lesson: scores were coloured by five threshold sets). Never colour by row index.
- Contrast (AA): text 4.5:1; large text (18 pt = 24 px, or 14 pt = 18.7 px bold) 3:1; icons, input borders, focus
  indicators and chart marks 3:1 (1.4.11). Placeholders count; disabled controls are exempt; never round (4.47 fails).
- Traps: tone text on its own pale tint usually fails (owner lesson: ochre on ochre-soft, 1.96:1; use the tone's dark
  text variant). Bright yellow and amber on white measure 1.5-3.2:1, yet pass 6-12:1 under near-black text: use them as
  fills. A border the colour of its own fill is invisible (owner lesson: danger cards had no edge).

## Dark mode

- Redefine every role; don't invert (Apple). Backgrounds dimmer, foregrounds brighter, accents usually lighter.
- Show depth with lighter surfaces, not shadows: elevated layers are brighter than the base (Apple base/elevated,
  Material overlays). Dark grey, not black, for general UI (Material: shadows stay visible, light text strains less).
- Check contrast in both themes; Apple asks 7:1 for small custom-coloured text. Dim white-background images; outline
  icons whose edge vanishes. Follow `prefers-color-scheme` and set `:root { color-scheme: light dark; }`.

## Spacing, layout and depth

- 8-pt grid, 4 for tight and icon-adjacent gaps: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 80. Snap strays: 10 to 8 or 12,
  14 to 16, 18 to 16 or 20, 22 to 24, 28 to 24 or 32, 34 to 32 (owner lesson: off-grid values were the loudest DIY
  tell). The same component keeps the same density on every screen.
- Radii from a closed set by role (e.g. 4 / 8 / 12 / 16 / pill). Inner radius = outer radius minus padding; an inner
  element is never rounder than its container.
- Elevation is a ladder with meaning: rest < raised < popover < modal < toast. At most one focal raised surface per
  page. One separation method per surface family: hairline or shadow or tint, not all three.
- A grid or flex child holding wide content needs `min-width: 0`, or it widens the page (owner lesson: a landing page
  scrolled sideways on phones). Tables, code and charts scroll in their own box; the page never scrolls sideways.

## Components and every state

Interactive: **default, hover, focus-visible, pressed, selected, disabled, loading**. Data regions: **loading, empty,
error, partial, success**.
- Hover lifts or darkens; fading to about 0.8 opacity reads as disabled (owner lesson). Put hover styles under
  `@media (hover: hover)` so touch screens never stick in hover.
- One selected style for the whole product, driven by `aria-pressed`, `aria-current` or `aria-selected` (owner lesson:
  "selected" was drawn three ways). Never paint state inline: inline styles beat `:hover` and kill it.
- Honest affordances: whatever presses looks pressable, and nothing static does (owner lesson: hover-lift on static
  cards, a dashed drop zone that did nothing). A chip is a label; a control is a button. `<button>` acts, `<a href>`
  navigates; a clickable `<div>` is invisible to keyboards and screen readers.
- Loading: under about 1 s show nothing; 2-10 s a skeleton in the page's own shapes (a spinner for one module); over
  10 s a progress bar with an estimate (NN/g). Wait about 120 ms before a skeleton so fast loads don't flash. Never show
  confident zeros while loading (owner lesson: "0 / 0 / 0" flashed). Work that outlives the page keeps a persistent
  indicator (owner lesson: a sync kept running, but its progress vanished on navigation and looked broken).
- Empty: say why and offer the one action that fills it. Zero states say something true ("No quizzes yet", "Study
  today to start a streak"); no 0 % bar for nothing. Inside a card, an empty state is one muted line.
- Error: plain words, what happened and how to fix it, input kept, a retry. No codes, no bare "Something went wrong".
  Success: confirm in place and announce it (`role="status"`), then get out of the way.
- Destructive: an in-app dialog naming the object and count, danger colour only on the final button, undo where you
  can. Never the browser's `confirm()` (owner lesson: the most consequential click looked framework-made).
- Dialogs: focus moves in and is trapped, Esc and a visible Cancel close, focus returns to the trigger. A `transform`
  on any ancestor traps `position: fixed`: mount overlays at the body (owner lesson).
- Counts equal what a click shows (owner lesson: filter counts that disagreed with the list read as a bug). No raw
  model values on screen: ISO dates, lowercase enums, snake_case titles, "No report payload".

## Forms and validation

- One column, a visible label above each field, never a placeholder as the label (NN/g); hints stay outside the field.
  Width hints at the answer's length; mark optional fields; set `type`, `inputmode` and `autocomplete` (1.3.5).
- Validate on blur, not per keystroke; fixed-length fields once complete. After a field shows an error, re-check it on
  every keystroke so the error clears the moment it is right (Baymard). Validate again on submit.
- An error sits next to its field as text + icon + border, never colour alone (1.4.1, 3.3.1), and says how to fix it
  (3.3.3) in the label's words. On submit, a summary at the top links to each field. Keep every answer.
- Write "Enter your email address", not "Invalid", "Please", "Sorry", "Oops" or blame (GOV.UK).
- Never ask twice in one flow (3.3.7). Allow paste and password managers at sign-in; no text CAPTCHAs (3.3.8).
- One primary button per form, named for the outcome ("Save changes"); its busy state blocks a double submit; no Reset.

## Motion (UI; for characters, films and 3D use animation-principles)

- Animate only to show cause and effect, where something came from or went, or a change of state. Motion never carries
  meaning alone (Apple); interactions people repeat all day get little or none.
- Durations (NN/g): about 100 ms for toggles and small feedback, 150-200 ms hover and press, 200-300 ms dialogs and
  panels, up to 400 ms for large moves; about 500 ms starts to drag. Longer for a bigger area or distance (Material
  tokens run 50-1000 ms). Exits a little shorter than entrances (e.g. 300 ms in, 200-250 ms out).
- Easing: enter ease-out, exit ease-in, move on screen ease-in-out. Material: standard `cubic-bezier(0.2, 0, 0, 1)`,
  emphasized decelerate `(0.05, 0.7, 0.1, 1)`, emphasized accelerate `(0.3, 0, 0.8, 0.15)`. Linear only for progress
  and loops. Keep three or four durations and one or two easings (owner lesson: 120/140/150/200/220/300/600 ms sprawl).
- Animate `transform` and `opacity`, not `top`, `left`, `width` or `height` (web.dev). Scaling a bitmap above 1 blurs it
  (owner lesson: a product film looked 480p). Never make anyone wait for an animation (Apple).
- `prefers-reduced-motion: reduce`: remove movement, parallax, zoom and autoplay; keep instant changes or short fades
  (MDN). Anything moving by itself for over 5 s needs a pause (2.2.2); never more than 3 flashes a second (2.3.1).
- Content in view when the page rests shows its final state (owner lesson: a scrubbed reveal froze half-faded).

## UX laws, and where they are misused

Examples and sources: `references/ux-laws.md`.
- **Fitts**: big targets near the user's attention or thumb. Misuse: big targets crammed together; spacing counts too.
- **Hick**: fewer choices when speed matters, the recommended one marked. Misuse: simplifying until it is abstract.
- **Miller**: chunk long lists and numbers. Misuse: "at most 7 items" as a law; lawsofux itself warns against that.
- **Jakob**: work like the products people already use, and like yourself. Misuse: copying another product's identity.
- **Doherty**: visible feedback within 400 ms. Misuse: a fake "working" delay on every click.
- **Tesler**: the system absorbs complexity (good defaults, state in the URL). Misuse: pushing work onto users.
- **Peak-end**: craft the best moment and the ending; fix the worst one first. Misuse: a third repeated call to action.
- **Goal-gradient**: show progress to the goal the user set; close every loop (owner lesson: a goal asked, never shown).

## Accessibility: WCAG 2.2 AA

WCAG 2.2 (W3C Recommendation, republished 12 Dec 2024) is the target; WCAG 3 is still a working draft.
- Targets at least 24 x 24 CSS px, or spaced so a 24 px circle on each touches no other (2.5.8). Aim for 44 x 44 (2.5.5
  AAA, Apple 44 pt, Android 48 dp) for touch and primary controls. Links inside sentences are exempt.
- Keyboard: everything works by keyboard (2.1.1), no traps (2.1.2), order follows meaning (2.4.3), a skip link to
  `<main>` (2.4.1). A radio group, tab list or grid is one tab stop with arrow keys inside (owner lesson).
- Focus always visible (2.4.7), never fully hidden under sticky bars or cookie banners (2.4.11); aim for a 2 px ring
  at 3:1 (2.4.13, AAA but cheap). Style `:focus-visible`, never bare `outline: none`; inset it under `overflow: hidden`.
- Every control's name contains its visible label (2.5.3); icon-only buttons get `aria-label`; decorative icons get
  `aria-hidden="true"` (owner lesson: every icon leaked into the screen-reader tree). Expose state with
  `aria-pressed`, `aria-expanded`, `aria-current`, `aria-checked` (4.1.2).
- One `<h1>`, headings in order, `main` and `nav` landmarks, `lang` set. Status messages announce without taking focus
  (4.1.3). Hover and focus pop-ups close with Esc, can be hovered and stay put (1.4.13). Dragging has a single-pointer
  alternative (2.5.7). Zoom to 200 % (1.4.4) and reflow at 320 CSS px without sideways scrolling (1.4.10).

## Microcopy

- One verb per action, everywhere: "Delete" or "Remove", never both (owner lesson: Take, Retake, Retry and Start for one
  action). The same action keeps its label, icon and place.
- Buttons say what happens, in sentence case: "Save changes", "Add another address" (GOV.UK). Dialog buttons repeat the
  verb ("Delete deck" / "Cancel"), never "OK" / "Yes".
- State each fact once (owner lesson: reading time printed three times, a 75 % threshold four times).
- The user's words, not the database's: no IDs, enums, snake_case or jargon. "No cards due. Start a review" beats "No
  data". One casing and contraction style (owner lesson: "cannot" vs "can't" in two copies of one dialog).
- The first screen says who it is for and what it does (owner lesson: visitors liked a homepage, not knowing for whom).

## Responsive and touch

- Mobile first; breakpoints where the content breaks, not at device names. Check 320, 390, 768, 1024, 1280 and 1440+
  for zero horizontal overflow and no overlap.
- Touch: targets as in Accessibility, spaced as Apple asks (about 12 pt around bezelled controls, 24 pt around bare
  ones). Main actions in thumb reach near the bottom, past the home indicator. Nothing only on hover.
- Two buttons on a phone: equal columns or full-width stacked, one primary (owner lesson: two stacked choices read as a
  "double call to action"). Every `clamp()` floor fits 320 px (owner lesson: an 84 px wordmark overflowed 390 px).

## Before you ship

Run `references/checklist.md`. With time for only five checks:
1. Every size, gap, radius, shadow, duration and colour is a token; one primary, one focal, one selected style a view.
2. Every control has hover, focus-visible, pressed and disabled; every data region has loading, empty and error.
3. Contrast passes in both themes; targets 24 px minimum, 44 px on touch; keyboard-only works; reduced motion is still.
4. Rendered and looked at, at 390 px and about 1440 px, light and dark, with real and with thin data; live-data
   views also with the worst real input (largest file, longest path, the real program), then copy, scroll, restart.
   A view that wraps a program: drive it busy, queued, mid-menu and full-screen, not only at an idle prompt.
5. Measured and read on the phone before anyone sees it: idle CPU and scroll frame times, and every page at 360 and
   390 px for clipped text and reveals that never fire. The owner found the lag or the phone faults first on four
   builds in December 2026.
