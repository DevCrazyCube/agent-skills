# Owner lessons behind the rules

Each "owner lesson" in SKILL.md comes from a real audit, bug or correction in the owner's projects. Taste
calls (what the owner likes) live in the design-pass skill; these are craft failures any product can have.
Memory paths are under `~/.agents/si/brain/memories/claude/`.

## System

| What happened | Rule it gave | Source |
|---|---|---|
| A 52-agent critique of 23 app pages found 207 issues with one cause: decisions re-made per component while tokens and primitives existed and were bypassed. | State each decision once; ask "could I predict this?" | `StudySync/project_craft_pass_2026-07.md`, `~/StudySync/CRAFT_FIXES.md` (meta-rule) |
| The token system stopped at colour: no type scale, a spacing scale with zero consumers, no elevation tiers; every page hand-authored; the same stat strip existed four ways. | Tokens for type, space, radius, elevation and motion; compose pages from one primitive layer. | `StudySync/project_design_audit_2026-07.md`, `~/StudySync/frontend/components/ui/MIGRATION_GUIDE.md` |
| A UX-law audit's test: "a decision someone made, or a default the framework handed us?" (`window.confirm`, A-to-Z sort, a schedule opening at 00:00). | Defaults where decisions belong are bugs. | `StudySync/project_ux_law_audit_2026-07.md` |
| The owner judged an unrendered, hand-placed map on sight ("what is this"). | Never show a screen or drawing you haven't rendered and looked at. | `StudySync/feedback_play_design_craft.md` |

## Hierarchy, type, colour, layout

| What happened | Rule it gave | Source |
|---|---|---|
| The dashboard's focal number was only 2 px larger than its neighbours: no focal point. | A full type step between focal and supporting numbers; one focal tile per strip. | `CRAFT_FIXES.md` S4 |
| Off-grid spacing (7, 9, 10, 13, 14, 18, 22, 28, 34 px) next to correct tokens in the same files was "the single loudest DIY tell"; 522 values were snapped. | 8-pt grid with a snap map. | `CRAFT_FIXES.md` S1, `project_craft_pass_2026-07.md` |
| 30+ ad-hoc font sizes with half pixels (13.5, 14.5, 16.5); headings in px flattened when the reader enlarged text. | Closed type scale, no half pixels, headings in em/rem. | `project_design_audit_2026-07.md`, `CRAFT_FIXES.md` S2 |
| Icons at 11-18 px with two stroke weights; every icon exposed to screen readers. | 16 / 20 px grid, one stroke, `aria-hidden` by default. | `CRAFT_FIXES.md` S3, `project_design_audit_2026-07.md` |
| Inner radius 8 inside an outer radius 4; radii 5 and 8 that were not tokens. | Closed radius set; inner = outer minus padding. | `CRAFT_FIXES.md` S11 |
| Scores were coloured with five different threshold and palette sets across pages; a "passing" line was 75 % in one place and 70 % in another. | One threshold helper and one constant per meaning. | `project_design_audit_2026-07.md`, `project_ux_law_audit_2026-07.md` |
| Status ticks cycled hue by row index. | Never colour by index. | `CRAFT_FIXES.md`, Dashboard |
| An error message in ochre on ochre-soft measured about 1.96:1. | Tone text on its own tint fails; use the tone's text variant. | `CRAFT_FIXES.md`, Lectures detail |
| A danger card's border equalled its background, so it had no edge. | A border the colour of its fill is invisible. | `MIGRATION_GUIDE.md` (b) |
| The owner found pure white and pure black "too much". | Tinted neutrals (taste detail in design-pass). | `si/icons-custom.md` |
| A grid cell holding a 1162 px product film had no `min-width: 0`, so the whole landing scrolled sideways; the fix was checked at 360 / 768 / 1024 / 1280 / 1440. | `min-width: 0` on grid/flex children with wide content; check each width. | `StudySync/project_landing_redesign_2026-07.md` |
| A 26ch clip cut text tracked at 0.08 em; an 84 px `clamp()` floor overflowed a 390 px phone. | `ch` ignores letter-spacing; `clamp()` floors must fit 320 px. | `project_landing_redesign_2026-07.md` |

## States and components

| What happened | Rule it gave | Source |
|---|---|---|
| "Selected" drawn three ways; inline background paint outranked `:hover`, so chips had dead hover. | One selected style via ARIA state; never paint state inline. | `CRAFT_FIXES.md` S7 |
| Calendar events dimmed to 0.82 opacity on hover, which read as disabled. | Hover lifts or darkens. | `CRAFT_FIXES.md` Schedule, `project_craft_pass_2026-07.md` |
| Static badge cards had a hover-lift; a dashed "drop zone" did nothing ("coming soon"). | Honest affordances. | `CRAFT_FIXES.md` Badges, Assignment detail |
| Clickable `<div>` rows had no role, tab stop or focus ring; focus rings were clipped by `overflow: hidden`. | Real buttons and links; inset focus rings. | `CRAFT_FIXES.md` S8 |
| Stats flashed "0 / 0 / 0" while loading; one summary spun forever; "error" had four visual forms; the same page loaded three ways. | Loading is not empty; one empty/error template; zero states say something true. | `CRAFT_FIXES.md` S5, `project_ux_law_audit_2026-07.md`, `~/StudySync/.play-build/design-pass.md` section 9 |
| A sync kept running on the server, but its progress UI vanished when the user left the page, so it looked broken. | Persistent indicator for background work. | `project_craft_pass_2026-07.md` |
| Every destructive action used the browser's `window.confirm()`: no undo, no danger styling. | In-app confirm dialog naming the object; undo. | `project_ux_law_audit_2026-07.md` |
| A modal with `position: fixed` was trapped under a transformed ancestor. | Mount overlays at the body. | `project_landing_redesign_2026-07.md` |
| Material filter counts used a broader classifier than the filter itself, so counts didn't match the list. | Counts equal what a click shows. | `CRAFT_FIXES.md` Materials |
| Raw ISO timestamps, lowercase enums and "No report payload" reached the screen. | Format every model value for people. | `CRAFT_FIXES.md` S9, `project_ux_law_audit_2026-07.md` |
| A disabled primary button was used as the "no cards" empty state. | A disabled button is not an empty state. | `CRAFT_FIXES.md` Courses detail |
| A calendar grid made 168 hour cells into tab stops. | Composite widgets are one tab stop with arrow keys. | `project_craft_pass_2026-07.md` |
| Quiz options showed right and wrong by colour only. | Radio group with `aria-checked` and text for right/wrong. | `project_design_audit_2026-07.md` |

## Motion

| What happened | Rule it gave | Source |
|---|---|---|
| Durations sprawled over 120 / 140 / 150 / 200 / 220 / 300 / 600 ms with inline transitions fighting the global curve. | 3-4 duration tokens, 1-2 easings. | `CRAFT_FIXES.md` S12 |
| A scroll-scrubbed fade froze half-way for text already in view at rest. | Content in view at rest shows its final state. | `project_landing_redesign_2026-07.md` |
| A film scaled with `transform: scale` above 1 looked 480p. | Don't scale bitmaps up; re-layout instead. | `project_landing_redesign_2026-07.md` |
| The owner's apps run a "Calm" mode tied to `prefers-reduced-motion`: nothing moves on its own; skeletons appear after a 120 ms beat. | Reduced motion means still; delay skeletons slightly. | StudySync project instructions (`~/.agents/si/brain/instructions/StudySync__CLAUDE.md`) |

## Flow, copy, pages

| What happened | Rule it gave | Source |
|---|---|---|
| Onboarding collected a daily goal; the dashboard never showed it ("dead data"). | Close every loop you open; show progress to the user's goal. | `project_ux_law_audit_2026-07.md` |
| A landing's only plain statement of what the product does was screen-reader-only; sighted visitors had to infer it. Later, visitors liked a homepage's look and still couldn't tell who it was for. | The first screen says who it is for and what it does. | `project_ux_law_audit_2026-07.md`, `StudySync/project_homepage_feedback_2026-12.md` |
| The owner removed a closing band that repeated the call to action a third time. | Peak-end is not "repeat the CTA". | `project_craft_pass_2026-07.md` |
| Two stacked "doors" on a phone hero: "double cta looks weird". | One primary per view; two buttons side by side or stacked full width. | `project_homepage_feedback_2026-12.md` |
| Four verbs for launching a quiz (Take / Retake / Retry / Start); "cannot" vs "can't" in two copies of one dialog; reading time shown three times; a 75 % threshold restated four times. | One verb per action; one style; each fact once. | `CRAFT_FIXES.md` Quizzes, Cheatsheet, Weak-areas; `project_ux_law_audit_2026-07.md` |
| Each fact got one owner page, with a summary and link elsewhere; no card in a card. | One owner page per fact. | `~/StudySync/.play-build/design-pass.md` section 9, `StudySync/feedback_play_design_craft.md` |
| The SI dashboard prototype was "very cluttered and AI slop"; the owner asked for one selected style, one raised surface per page, one verb per action. | Restraint as a system (taste side in design-pass). | `si/design-taste-minimal.md` |
| On phones, buttons were made at least 44 px tall, segmented controls 44 px, and two chunky buttons share a 2-column grid or stack full width. | Touch sizes and two-button layouts. | `~/StudySync/.play-build/design-pass.md` section 5 |
