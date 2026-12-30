---
name: design-pass
description: The owner's design process and taste for any UI, landing page, app screen, game, prototype, artifact, icon set, reel or visual. Use before designing or restyling anything visual, before building a game or its HUD, items or map, when redesigning someone else's product, or when the owner says "AI slop", "too cluttered", "too playful", "make it look good", "go all out", "make it unique" or sends a reference to copy, and for a portfolio or personal site.
---

# Designing for the owner

The owner judges by product craft, not decoration, and has rejected many rounds as "AI slop". Their eye decides:
agent reviewers contradict each other and are advice, not the gate.

## Process (every time)

1. **Anchor the taste** before drawing. Their loves: linear.app, attio.com, duolingo.com — real depth (soft shadows,
   glass, tasteful gradients), confident colour, live motion, polished rounded sans. For a new product, ask for 2–3 real
   references if none exist; don't guess a look twice.
2. **Teardown references** they send: watch at 6+ fps full size, transcribe the audio, and write the spine (one line per
   shot/section) and the look rules (palette count, what's on screen at once, blur/bloom/3D). Show that first.
3. **Prototype before build:** a standalone page with realistic data (including thin/empty states), rendered and checked
   by you, shown as an artifact or screenshots. Their OK, then implement in the real app.
4. For art or variants, end with a picker page they can tap through, and use their picks.
5. **"Unique", "go all out", "a piece of art"** means an art direction made for this piece: its own illustration
   style or characters, hand-made icons, custom assets and custom animation. Dropping existing screenshots and
   films into a layout is the fail, however real the material is. The owner rejected a portfolio built that way on
   2026-12-11 as missing a human creative mind, and gave the same verdict on generic reel casts and sets. Pitch the
   concept in one line before building. Pick a medium you can finish to a professional level: type, layout,
   motion, shaders, 3D materials. Characters an agent draws as SVG shapes in one session come out as clip art and
   were rejected the next round; what landed was one idea with a physical logic, built from the look of the
   owner's own product.
6. **Use the newest material.** Before reusing a film, screenshot or logo, check what the live site or the newest
   commit uses; an old promo reads as neglect. Leave out projects the owner has said they don't value.
7. **When one part lands, bring everything else up to it.** Once the owner names what they like (a hero, an
   effect), rebuild every other section in that material and to that finish, or cut the section. A loved hero over
   ordinary sections came back five rounds running; it was accepted when one system ran from the hero through every
   section, the titles and the sub-pages. Check the hand-off from the hero to the next section most of all.
8. **Measure what it costs before showing it.** For a page with live animation, read idle CPU and scroll frame
   times on this laptop's own GPU (headless, through `heavy`, see `laptop-safe`). An accepted page kept more than a
   full CPU core busy at rest until the owner asked for no lag; the fixes changed nothing visible: one shared WebGL context, no per-frame work
   at rest or off screen, no SVG filter under blurred glass.
9. **A "make it better" round shows something new to look at.** Asked to take a site "to 10/10", a round spent only
   on speed came back with "what did you do ... where is the prototype". Lead with the visible changes as a
   prototype; do speed, accessibility and fixes alongside them, not instead of them.

## Taste rules

- Minimal app UI: monochrome + one signal colour, closed type scale, 8pt spacing, one "selected" style, at most one raised
  surface per page, few top-level tabs, each fact stated once, one verb per action.
- Type never thin (body ≥ 500 weight). Tinted neutrals, not pure black/white.
- Icons hand-made on one grid and stroke, never stock packs or emoji-looking 2.5D icons next to text. Real brand logos for
  real products.
- **Banned generic AI patterns:** centred hero with two buttons over a mockup, bento grids, three-step icon rows,
  Geist/serif dark heroes, logo strips, glows everywhere, pill eyebrows, cards around everything, numbered sections, stat
  rows, chips + icon tiles, mono/hairline "paper" pages, googly-eye blob mascots, too jolly/curvy ("feels like a memecoin
  page about to rug"). Also, inside a custom direction (each rejected 2026-12): every section in the same form, a
  colour bar or its own accent colour on each card, a row of phone mockups, a device frame around footage that
  already shows the device, a big container around little content, a row of equal boxes along a line (a timeline or steps as five cards in a
  row: use rows of type fed by the line, or a shape the content has, like stairs for a flow).
- **A physical effect has to be physically right.** Liquid, glass, a pour or a drop need a source, a route and
  material cues: rim light, refraction, a visible wall over the fill, taper and splash. Flat 2D shapes (a translucent
  CSS fill, a clip-path stream) were rejected four rounds in a row however they were tuned. Render the material
  (WebGL or 3D) or drop the effect; nothing fills from nowhere and no pipe ends in mid-air.
- Motion: smooth eased loops beat heavy rigs; 2.5D vector, not "too 3D".
- No pinned section that swaps its content as you scroll (tabs the scroll switches). It takes the pace away from
  the reader, and a fast scroll skips content: rejected as "very hard to follow ... bad UX". Stack the items and let
  the reader scroll; say each item once, in reading order (name, meaning, proof), biggest text first.

## Someone else's product

Keep their brand (logo, colours, fonts); fix flow, hierarchy and bugs; remove AI tells. Deliver one clickable working
flow, no screen-switcher bar. Never reuse StudySync's cobalt or tokens.

## A site for a real business (a pitch or a client)

A demo site for a local shop, built from type, a redrawn logo and empty product cells, came back as "de ai slop wat
eruit komt is diabolical" (owner, 2026-12-12). What sells a shop is the shop itself.

1. **Real material first.** Their shelves, products, shopfront, offer posters and people, from their own public
   pages. Ask the owner once, at the start, to OK saving those photos for a private demo. A section with no real
   material is cut, never filled with big type, placeholder boxes or icons.
2. **Never restyle their logo.** Use their file. Until they send it, a faithful vector trace checked 1:1 over a
   photo of their sign, at logo size. A redrawn logo blown up into a hero and a blurry photo crop of the sign
   were both rejected (2026-12-12). A potrace of a JPEG sign comes out lumpy (critics flagged it twice): blur the
   colour masks, trace with `potrace -b geojson`, then keep the corners, make near-straight runs straight and
   smooth the curves (`logo-trace-clean.py` in this folder), and check it again over the photo.
3. **Anchor on their trade, not on SaaS.** Find 2–3 good real sites of the same kind of business (a corner shop,
   a bakery, a garage) and say what you take from each before drawing. The owner's linear/attio taste is for apps.
4. **A fresh critic before anyone sees it.** Give a new agent phone and desktop shots, the banned lists and
   the closest gold WHY.md (`~/.agents/si/learning/reels/gold/`). Its first question: would a top agency put
   this in its portfolio next to the gold? If not, FAIL, however clean the checklist is. A critic that only
   ticked the banned list passed a page the owner called "the basic 50 euro website" (2026-12-12). Also give it the
   shots of the rejected rounds as what failed, and let it scroll the live page: stills hid a fill that started full
   and a cart cut by a clip edge. Build in a draft folder and copy to the folder the owner knows about only after
   a PASS: the owner opens files mid-build.
5. **One idea, not a stack of blocks.** Real photos and facts alone give a template: headline and info card,
   offers box, full-width photo, hours table. Pitch an idea only this business could have (something from
   its logo, its place, its door) that runs through the page and moves, as the portfolio's pipe does. Show
   three concept stills on a picker before building one out. Then carry it through every section (step 7 of the
   process): a hero idea followed by plain shelves and an hours table read as the €50 site again (round 3).
6. Also banned here: tiny caps labels over every heading, a giant rating number beside a checklist, dark cards with
   bright borders in a grid, alternating dark and cream bands with the same heavy italic heading in each.

## A page that sells a service to businesses

When the owner offers a service (a check, a scan), start calm and premium, like an Apple product page: white, light grey and
black, one accent colour on the button only, large tight type, a lot of empty space. The confident colour they love is for apps:
full-width colour bands and a loud themed object were rejected here (2026-12-29), the calm version accepted a round later.

- **One realistic object that means the offer,** rendered with real light and material (a metal padlock for a security check),
  with one small physical movement. No Blender on the laptop: a small path tracer of your own that writes WebP frames was enough.
- **Show the problem before the offer,** with one example the customer recognises, such as a fake mail in their own name.
- **Asked for working animations?** Let the object answer to scroll and drag and let the example play out. Check reduced motion,
  dark mode and the published link. At the hand-over, say what is a guess (the price) and what is missing (contact details).

## A game

A game the owner picked on its pitch was then rejected three times in one day (2026-12-14): the loop built was not
the one they pictured, hours went into landmarks while the loop stood still, and there was one collectible where
the genre has dozens.

1. **Name the device first.** Read in the existing game, or ask, what it is played on, and whether the owner wants maximum
   graphics or maximum speed there. Put both in the first message and in every agent's brief. On 2026-12-25 a phone game
   was rebuilt for two and a half hours with the laptop as the main target until the owner pointed it out; the agent then
   planned lighter graphics for the phone, and the owner wanted the maximum.
2. **Agree the loop, not only the pitch.** One pitch fits two different games. Before building, write what the
   player does every minute in one line (do, get, spend it on) and get the owner's yes on that line.
3. **Loop first, scenery after.** Build the loop the genre's biggest games share (your research already lists it)
   until repeating it is fun. Originality goes into the theme and the art. The map is where the loop happens; it
   grows afterwards.
4. **Content in the genre's quantities.** Where the hits have dozens of collectibles over many tiers, plan dozens
   and build a pipeline that makes them; one sample reads as thin. Every item gets its own silhouette, and a tier
   reads at a glance from colour, effect, frame and reveal. Never one model recoloured.
5. **Take the HUD from the genre's top games,** not from your concept still and not from the owner's app taste
   (linear, attio): flat translucent pills were rejected for a game. Knowing this rule was not enough: three themed
   concepts drawn from the agent's own ideas were all rejected two days later. So before drawing, collect screenshots of
   the same screen (HUD, shop, inventory) in 2–3 top games, write one line per game on what you take from it, and show
   those next to your concept. For a rack or shelf the owner asked for a carousel that
   shows the whole collection. Look at the rendered concepts yourself before sending them; reading the code is not looking.
6. **Judge reveals in motion.** An unlock, hatch or reward animation is the centrepiece: capture frames across the
   whole sequence and check them with `animation-principles`, never one still.
7. **When the owner plays while you build,** don't take over their camera, character or screen for a test. Test on
   a copy off to the side. Twice a "stop" arrived while a test held their view.

## Artifacts

Use classic UMD `<script src>` tags (e.g. three.js `build/three.min.js`), not import maps or ES modules: modules passed local
review but failed in the published artifact. Make fallbacks look deliberate. Open the published page and read the console.

## Reference

StudySync is their craft reference: `~/StudySync/CRAFT_FIXES.md`, `~/StudySync/frontend/components/ui/MIGRATION_GUIDE.md`,
`~/StudySync/.play-build/design-pass.md`. Claude Code also has the `frontend-design` skill for direction.
