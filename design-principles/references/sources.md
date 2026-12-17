# Sources

Every external claim in this skill, with where it came from. All pages accessed **2026-12-10**. Wording in the skill
is a summary, not a quote, except where marked. Re-check standards yearly: WCAG 3 is moving.

## Accessibility standards

| Claim used | Source |
|---|---|
| WCAG 2.2 is a W3C Recommendation, dated 12 December 2024 (editorial republication; first published October 2023). All success-criterion numbers, levels and thresholds: 1.3.5, 1.4.1, 1.4.3 (4.5:1 / 3:1), 1.4.4 (200 %), 1.4.10 (320 CSS px), 1.4.11 (3:1), 1.4.12 (1.5 / 2 / 0.12 / 0.16), 1.4.13, 2.1.1, 2.1.2, 2.2.2 (5 s), 2.3.1 (3 flashes), 2.3.3, 2.4.1, 2.4.3, 2.4.7, 2.4.11, 2.4.13 (2 px, 3:1, AAA), 2.5.3, 2.5.5 (44 px, AAA), 2.5.7, 2.5.8 (24 px and its exceptions), 3.2.2, 3.3.1-3.3.4, 3.3.7, 3.3.8, 4.1.2, 4.1.3. Large text = 18 pt, or 14 pt bold. | https://www.w3.org/TR/WCAG22/ |
| WCAG 2.1/2.2 editorial updates published 12 Dec 2024. | https://www.w3.org/WAI/news/2024-12-12/wcag2updates/ (found via search) |
| WCAG 3.0 is still in development; a Working Draft was published for review in September 2026. | https://www.w3.org/WAI/ |
| 1.4.3 exceptions (inactive controls, decoration, logotypes); placeholder text must meet contrast; ratios are not rounded (4.47 fails). | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| 2.5.8: why 24 px, larger is encouraged, the 24 px circle spacing test, the inline-link exception, aim for 2.5.5 on important controls. | https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html |
| 2.4.11: sticky headers and footers, non-modal dialogs and cookie banners are the usual causes of hidden focus. | https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html |
| 3.3.8: copy-paste and password managers count as the helping mechanism; blocking them fails; typing characters from a CAPTCHA is a cognitive function test. | https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html |

Arithmetic, not a source: CSS defines 1 pt = 4/3 px, so 18 pt = 24 px and 14 pt = 18.67 px. The yellow and amber
ratios in SKILL.md were computed with the WCAG luminance formula (the snippet in `checklist.md`): #FACC15 1.53,
#FFC107 1.63, #F59E0B 2.15, #D97706 3.19 on white; 6-12:1 with #111111 text on them.

## Platform guidelines

| Claim used | Source |
|---|---|
| Apple control sizes: iOS/iPadOS default 44 x 44 pt (minimum 28 x 28), visionOS 60 x 60, macOS 28 x 28; about 12 pt padding around bezelled elements, 24 pt around bezel-less ones; text sizes iOS default 17 pt, minimum 11 pt; thin weights need larger sizes; contrast table (4.5:1 up to 17 pt, 3:1 at 18 pt or bold); respond to Reduce Motion. | https://developer.apple.com/design/human-interface-guidelines/accessibility (read through its JSON: https://developer.apple.com/tutorials/data/design/human-interface-guidelines/accessibility.json) |
| Apple Dark Mode: colours are not simple inversions; base vs elevated backgrounds (elevated brighter); at least 4.5:1, strive for 7:1 for custom colours in small text; dim white-background images; icons may need a border in dark; avoid hard-coded colours. | https://developer.apple.com/design/human-interface-guidelines/dark-mode (JSON as above, `dark-mode.json`) |
| Apple Motion: add motion purposefully, make it optional and never the only carrier of information, keep feedback brief and precise, avoid motion on frequent interactions, let people cancel motion. | https://developer.apple.com/design/human-interface-guidelines/motion (JSON as above, `motion.json`) |
| Android: touch targets at least 48 x 48 dp; text contrast 4.5:1 (3:1 for large or bold text). | https://developer.android.com/guide/topics/ui/accessibility/apps |
| Material 3 easing curves (standard 0.2,0,0,1; standard decelerate 0,0,0,1; standard accelerate 0.3,0,1,1; emphasized decelerate 0.05,0.7,0.1,1; emphasized accelerate 0.3,0,0.8,0.15) and duration tokens short1 50 ms to extraLong4 1000 ms; duration grows with the area travelled. | https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md |
| Material dark theme: dark grey instead of black (better shadows, less eye strain with light text); elevation shown by lighter overlays (now tonal surfaces). | https://github.com/material-components/material-components-android/blob/master/docs/theming/Dark.md |

## Research and practice

| Claim used | Source |
|---|---|
| Law definitions and takeaways (Fitts, Hick, Miller, Jakob, Doherty 400 ms, Tesler, Peak-end, Goal-gradient, Zeigarnik, Von Restorff, Serial position, Aesthetic-usability, Postel, Gestalt laws). Misuse notes: Hick "don't simplify to the point of abstraction"; Miller "don't use the magical number seven to justify unnecessary design limitations" (short quotes); aesthetics "can mask usability problems"; purposeful delay. | https://lawsofux.com/ and its pages: /hicks-law/, /fittss-law/, /millers-law/, /jakobs-law/, /doherty-threshold/, /teslers-law/, /peak-end-rule/, /aesthetic-usability-effect/ |
| Response-time limits 0.1 s / 1 s / 10 s and percent-done indicators for long waits. | https://www.nngroup.com/articles/response-times-3-important-limits/ |
| Animation durations: 100-500 ms, about 100 ms simple feedback, 200-300 ms for larger changes, up to 400 ms for big moves, 500 ms drags; ease-out in, ease-in out; exits shorter; frequent animations shorter. | https://www.nngroup.com/articles/animation-duration/ |
| Skeleton screens vs spinners vs progress bars by wait length (none under 1 s; skeleton for full pages 2-10 s; spinner for one module; progress bar over 10 s). | https://www.nngroup.com/articles/skeleton-screens/ |
| Placeholders as labels harm usability; use visible labels outside the field. | https://www.nngroup.com/articles/form-design-placeholders/ |
| Error-message guidelines: visible, near the problem, plain language, constructive, keep input, no blame. | https://www.nngroup.com/articles/error-message-guidelines/ |
| Inline validation: validate on blur, not while typing; once in error, re-validate per keystroke so it clears; fixed-length fields when complete; no premature errors; positive validation. | https://baymard.com/blog/inline-form-validation |
| Error messages: next to the field and in a summary at the top, same text in both; say what went wrong and how to fix it; avoid "please", "sorry", "valid/invalid", "oops", blame; keep all answers. | https://design-system.service.gov.uk/components/error-message/ |
| Buttons: sentence case, describe the action ("Save and continue", "Add another address"); one default button per page; warning buttons only for serious destructive actions, red not relied on alone; prevent double submits. | https://design-system.service.gov.uk/components/button/ |
| Line length 45-90 characters including spaces. | https://practicaltypography.com/line-length.html |
| Line spacing 120-145 % of the point size. | https://practicaltypography.com/line-spacing.html |
| Modular scale ratios (major second 1.125, minor third 1.2, major third 1.25, perfect fourth 1.333, perfect fifth 1.5, golden 1.618, ...). | https://www.modularscale.com/ |
| 12-step colour scale and the job of each step; text steps 11 and 12 reach APCA Lc 60 / Lc 90 on step 2. | https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale |
| 8-point grid for dimensions, padding and margins, with a 4-point baseline for text. | https://spec.fm/specifics/8-pt-grid |
| Animate `transform` and `opacity`; avoid layout-triggering properties; `will-change` sparingly. | https://web.dev/articles/animations-guide |

## Web platform (MDN)

| Claim used | Source |
|---|---|
| `prefers-reduced-motion`: `reduce` means minimise non-essential motion; replace movement with gentler effects such as fades. | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| `hover: hover` / `none`. | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover |
| `pointer: coarse` / `fine` / `none`. | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/pointer |
| `:focus-visible` vs `:focus`; don't remove focus styles. | https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible |
| `font-variant-numeric: tabular-nums`. | https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric |
| `inputmode` picks the virtual keyboard and enforces no validation. | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode |
| `color-scheme: light dark` switches form controls, scrollbars and canvas. | https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme |

## Checked and left out

- Material's exact dark surface colour (#121212) and on-dark text opacities (87 / 60 / 38 %): the Material 2 page is
  script-rendered and could not be read; only the "dark grey, not black" rule from the Android docs is used.
- Material 3 touch-target page (m3.material.io): script-rendered; the Android 48 dp figure is used instead.
- Letter-spacing rules for display and all-caps text, colour-blindness prevalence figures, and automated-testing
  coverage percentages: common in practice but not verified this round, so not stated.
- Type-scale ratio advice (1.125-1.2 for dense apps, 1.25-1.333 for marketing) is this skill's guidance built on the
  modular-scale ratios, not a quoted standard.
