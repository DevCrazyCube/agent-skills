# Pre-ship design checklist

Run it on the real, rendered screen, not on the code alone. Every line is pass or fail; one fail is a fail. Write
the result down per screen (a line per fail, with where it is), so the next person can see what was checked.
Grounded in the owner's 56-rule fine-craft rubric (`~/StudySync/CRAFT_FIXES.md`, section "Full fine-craft rubric"),
WCAG 2.2 AA and the sources in `sources.md`.

## 0. Quick greps (code you can read)

Run from the project root; `src` stands for wherever the UI code lives. Each hit is a question, not always a bug.

```bash
# off-grid spacing in CSS (anything not 0/1/2/4/8/12/16/20/24/32/40/48/56/64/80/96 px)
rg -n --pcre2 '(margin|padding|gap|inset|top|left|right|bottom)[\w-]*:\s*[^;{}]*?\b(?!(?:0|1|2|4|8|12|16|20|24|32|40|48|56|64|80|96)px)\d+(\.\d+)?px' src
# off-grid spacing in inline JSX styles
rg -n --pcre2 '\b(margin|padding|gap)\w*:\s*(?!(?:0|4|8|12|16|20|24|32|40|48|56|64|80|96)\b)\d+\b' -g '*.tsx' -g '*.jsx' src
rg -n '\d+\.5px' src                                   # half pixels
rg -o --no-filename --pcre2 'font-?[sS]ize:\s*[\d.]+(px|rem)?' src | sort | uniq -c   # how many sizes really exist
rg -o --no-filename '\b\d{2,4}ms\b' src | sort | uniq -c | sort -rn                    # how many durations
rg -o --no-filename 'border-radius:\s*[^;]+' src | sort | uniq -c                       # how many radii
rg -n 'outline:\s*(none|0)\b' src                      # focus removed? needs a :focus-visible replacement
rg -n '\bwindow\.confirm\(|\balert\(' src               # browser dialogs instead of in-app ones
rg -n '<(div|span)[^>]*onClick' src                     # clickable non-buttons
```

Contrast of two colours, without a browser (WCAG relative luminance):

```bash
python3 -c 'import sys
def L(h):
    c=[int(h.lstrip("#")[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
a,b=sorted([L(sys.argv[1]),L(sys.argv[2])],reverse=True); print(int((a+0.05)/(b+0.05)*100)/100)' '#d97706' '#ffffff'
```

Give six-digit hex colours. It prints the ratio cut (not rounded) to two decimals. Needs 4.5 for text, 3 for large text and UI parts; 4.47 fails.

## 1. System

- [ ] Every size, gap, radius, shadow, duration, easing and colour comes from a named token; the greps above show a
      short, closed list.
- [ ] Pages compose shared primitives; no component is restyled inline for one page.
- [ ] Same job looks the same everywhere (all stat tiles, all chips, all list rows); different jobs look different.
- [ ] Predictability: you could guess any element's spacing, colour, radius and motion from rules seen elsewhere.
- [ ] No defaults where decisions belong: browser `confirm()`, unsorted or A-to-Z lists where another order matters,
      views that open at an arbitrary point (midnight, page 1 of the past), raw dates and enums.

## 2. Layout and hierarchy

- [ ] Blurred to about 10 px, the intended first element still wins each region.
- [ ] One primary action per view; one focal element per region; the accent marks only what to notice.
- [ ] A focal number is a full type step above its neighbours.
- [ ] Gaps inside groups are visibly smaller than gaps between groups; each label sits nearest its own field or value.
- [ ] Shared left edges; card contents share one padding; nothing sits a pixel or two out of line.
- [ ] No card inside a card; one separation method per surface family; at most one focal raised surface per page.
- [ ] Each fact appears once on the page and has one owner page.
- [ ] Icons on a 16 / 20 / 24 grid with one stroke weight, optically centred next to text.

## 3. Type

- [ ] At most about 6-9 sizes, all on the scale; no half pixels; about three size levels in any one view.
- [ ] Body line-height 1.4-1.6; headings tighter; text survives line-height 1.5 and letter-spacing 0.12 em.
- [ ] Reading text runs 45-75 characters per line.
- [ ] Numbers that update or line up use tabular figures and are right-aligned in columns; digits grouped; units shown.
- [ ] Text is sized in rem/em; at 200 % zoom nothing is cut off or overlaps.
- [ ] Long strings truncate with an ellipsis and the full value on hover or focus, never a mid-word cut or overflow.
- [ ] Long unbroken strings inside text that must stay readable (chat, logs, paths) wrap with
      `overflow-wrap: anywhere`; code scrolls inside its own box. Nothing widens its column.

## 4. Colour and contrast

- [ ] Text 4.5:1, large text 3:1, icons, input borders, focus rings and chart marks 3:1, in both themes, on the real
      background (including over images and tints). Placeholders included.
- [ ] Status never carried by colour alone: every status colour has text or an icon with it.
- [ ] One colour per meaning across the product; values coloured through one threshold helper.
- [ ] No colour by index; no new hues introduced inline.
- [ ] Dark mode: roles remapped (not inverted), depth shown by lighter surfaces, no hard-coded hex, borders visible.

## 5. States

- [ ] Every interactive element: default, hover (under `@media (hover: hover)`), focus-visible, pressed, disabled, and
      selected and loading where they apply, all from shared styles.
- [ ] Hover never fades the element (that reads as disabled); static things have no hover or pointer cursor.
- [ ] One selected style, exposed with `aria-pressed` / `aria-current` / `aria-selected`.
- [ ] Loading never shows "no data" or confident zeros; skeletons only for waits over about 1 s, in the page's shapes.
- [ ] Empty states say why and offer the one next action; zero values say something true.
- [ ] Errors say what happened and how to fix it, keep the input and offer a retry; no codes or stack traces.
- [ ] Background work that outlives the page has a persistent indicator.
- [ ] Destructive actions use an in-app dialog that names the object and count; undo where possible.
- [ ] Dialogs: focus in, trapped, Esc and Cancel close, focus returns to the trigger.
- [ ] Counts match what a click shows; no raw ISO dates, enums, snake_case or IDs on screen.

## 6. Forms

- [ ] One column; visible labels above fields; no placeholder-only labels; optional fields marked.
- [ ] Correct `type`, `inputmode` and `autocomplete` on every field.
- [ ] Validation on blur (not while typing); errors clear as soon as the input is valid; submit validates everything.
- [ ] Each error next to its field in text with an icon or border; a summary on submit links to each field.
- [ ] No "invalid", "please", "sorry", "oops" or blame; messages reuse the label's words.
- [ ] Paste works in every field, password managers work, no text CAPTCHA; nothing asked twice in one flow.
- [ ] One primary button named for the outcome; it shows a busy state and blocks double submits.

## 7. Motion

- [ ] Every animation explains a change; none carries information alone.
- [ ] Durations from 3-4 tokens within about 100-400 ms; exits shorter than entrances; ease-out in, ease-in out.
- [ ] Only `transform` and `opacity` animate; nothing waits on an animation to accept input.
- [ ] `prefers-reduced-motion: reduce` removes movement, parallax, zoom and autoplay (test it in the browser's
      rendering settings or the OS).
- [ ] Anything moving by itself for over 5 s can be paused; nothing flashes more than 3 times a second.
- [ ] Content visible at rest is in its final state (no half-played reveals on load).

## 8. Accessibility (WCAG 2.2 AA)

- [ ] Keyboard only: every action reachable, order follows meaning, no traps, skip link to `<main>`.
- [ ] Focus visible on everything, about a 2 px ring at 3:1, never hidden under sticky headers or banners.
- [ ] Composite widgets (radio groups, tabs, grids) are one tab stop with arrow keys.
- [ ] Targets at least 24 x 24 CSS px or spaced per 2.5.8; 44 x 44 on touch and for primary controls.
- [ ] Every control has an accessible name containing its visible label; icon-only buttons labelled; decorative
      icons hidden; states exposed (`aria-pressed`, `aria-expanded`, `aria-current`, `aria-checked`).
- [ ] One `<h1>`, headings in order, landmarks, `lang` attribute.
- [ ] Status messages and toasts announced through `role="status"` / `aria-live` without moving focus.
- [ ] Hover and focus pop-ups dismissible with Esc, hoverable and persistent; dragging has a click alternative.
- [ ] Reflows at 320 CSS px with no sideways scrolling; works at 200 % zoom.
- [ ] Spot-check with a screen reader (Orca on Linux, VoiceOver on macOS and iOS, TalkBack on Android).

## 9. Copy

- [ ] One verb per action across the product; the same action keeps its label, icon and place.
- [ ] Buttons say what happens, in sentence case; dialog buttons repeat the verb, never "OK" / "Yes".
- [ ] One casing and one contraction style; no developer words; numbers and dates formatted for people.
- [ ] The first screen says who it is for and what it does, in plain words.

## 10. Responsive and touch

- [ ] No horizontal overflow and no overlap at 320, 390, 768, 1024, 1280 and 1440+ px (check a fresh load at each).
- [ ] Wide tables, code and charts scroll inside their own container.
- [ ] Grid and flex children holding wide content have `min-width: 0`.
- [ ] Every `clamp()` minimum fits a 320 px screen.
- [ ] Nothing depends on hover; main actions in thumb reach and clear of the home indicator.
- [ ] Two buttons on a phone sit in equal columns or stack full width, with one primary.

## 11. Verification

- [ ] You rendered it and looked: phone (390 px) and desktop (about 1440 px), light and dark, real data and thin or
      empty data. Screenshots attached to the hand-off.
- [ ] A view that shows live data (chat, transcript, log, terminal, file list) was fed the worst real input on the
      machine, not samples: the largest real file, the longest unbroken path or URL, the real program it wraps
      instead of a stand-in. You selected and copied text, scrolled, and restarted the process behind it once.
      Owner lesson 2026-12: four bugs the owner hit in one night of daily use (no copy, sideways scroll, wheel sent
      keys to the agent, empty sessions after a reboot) had all passed tests on sample data.
- [ ] A view that wraps another program (a terminal, an agent's TUI, a chat that types into one) was driven through
      that program's own states, not only its idle prompt: busy with input queued behind it, Esc or cancel while
      queued, a permission or choice menu open, a multi-line paste, and a full-screen app on the alternate screen
      (it leaves no scrollback, so wheel scrolling must reach the app itself). Owner lesson 2026-12-13: messages that
      queued and never sent, and a terminal tab that would not scroll, both passed tests that drove a plain shell
      and a stand-in with no input queue.
- [ ] Speed measured before showing, on this laptop's own GPU (headless, through `heavy`): CPU while idle for 10 s,
      frame times during a scripted scroll (p95, frames over 33 ms), and on a phone emulation for anything fixed or
      animated. Owner lesson 2026-12: a lagging file browser, a transcript view re-parsing every second, a page idling
      at 152% CPU and pipes trailing a phone's scroll were all found by the owner, never measured first.
- [ ] The phone was read, not glanced at: every page at 360 and 390 px, a list of every piece of text clipped by a
      box or off screen (start from web-motion-build's `phone-cut.cjs`; set its URL and page list), then each section read in strips
      while scrolling. Everything that reveals or animates on desktop does so on the phone too. Owner lesson 2026-12:
      three builds checked from a few phone shots came back as "phone width is really rough".
- [ ] An independent critic judged the stills (art-director-round method) and copy got a cold read (cold-read skill)
      when the owner will see it next.
- [ ] Heavy checks (builds, headless browsers) run one at a time, following the laptop-safe skill.
