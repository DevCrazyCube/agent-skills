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
   **A new look starts as one screen,** at the size they will look at it. No sub-pages, brand pack or team of agents before a yes.
   On 2027-01-01 six complete versions of one site were rejected in a row, each on a guessed look; agent critics had scored one
   of them up to 9. The single screen shown after that got a yes at once. That yes covers the look, not the page: the
   full site built from it in one go was dropped again, so show the next two sections before the rest.
   After two rejected looks, stop guessing and ask for one existing site they want it to be like.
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
- Icons: one set, on one grid and stroke, sharp at the size shown, never emoji-looking 2.5D icons next to text. Draw them yourself only
  if they come out as crisp as a professional set: two home-made sets (rendered glass, then flat two-colour) were rejected in one
  night as dull and unpolished (2027-01-02). Otherwise take one open-licence set made by designers, and say so. Real brand logos
  for real products.
- **Banned generic AI patterns:** centred hero with two buttons over a mockup, bento grids, three-step icon rows,
  Geist/serif dark heroes, strips of client logos, glows everywhere, pill eyebrows, cards around everything, numbered sections, stat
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

Until 2027-01-02 this section said: white and calm, with one rendered object that stands for the offer. A first small page in that
style was accepted; the full site built on it was rejected as having no colour, no motion and no experience, and the rendered
lock got "is this lock online security?". What thirteen versions taught (the last one has no verdict yet):

1. **Start from the company they want to be.** Ask for one, or find two or three in the same trade and let them point. Take its section
   order, grid, card sizes and tone of voice. Your own text, colours and images; never its words or photos, and no certificates,
   clients or partners the owner doesn't have. This was the first version whose structure drew no complaint, and the next
   round was "the right way".
2. **Show the thing itself, not a metaphor.** A scam mail, a line of code with the hole in it, the real report. Locks, keys and
   keyholes came back in version after version until the owner asked what it was with the agent and keys. A name may be a metaphor;
   the pictures and headlines may not. A headline says literally what the customer gets, no wordplay.
3. **The first screen says what the company does,** for whom, and the next step. Then the problem, with an example the customer
   recognises, before the offer.
4. **Calm is not empty, and alive is not busy.** One tile style, one width and one corner radius (small) for the whole page, few things per
   screen, colour mostly in the icons and logos. Then give each section one thing that moves or can be tried. "Too busy" and
   "dead and boring" came twenty minutes apart, about two versions in a row.
   A strip with the real logos of the products the service works with, right under the hero, was the part they liked best.
5. **No mood pictures.** Versions with an invented shop, a made-up customer, a 3D scene or atmospheric photos were all rejected. Use a
   picture only if it shows something real.
6. **Phone first,** at 390 px, when that is where they look. Ask dark or light with the first screen: the dark one won here.
7. **Before you show it, read your own page from top to bottom as a customer,** on the phone size. The owner asked why the agent
   didn't look at its own site. Don't call a version good yourself.
8. At the hand-over, list every promise the page makes in their name (price, free checks, what happens to data) and what is a guess.

## A game

Read `games.md` in this folder before you build a game, its HUD, items or map: name the device, agree the minute-to-minute loop,
build the loop before the scenery, take the HUD from the genre's top games.

## Artifacts

Use classic UMD `<script src>` tags (e.g. three.js `build/three.min.js`), not import maps or ES modules: modules passed local
review but failed in the published artifact. Make fallbacks look deliberate. Open the published page and read the console.

## Reference

StudySync is their craft reference: `~/StudySync/CRAFT_FIXES.md`, `~/StudySync/frontend/components/ui/MIGRATION_GUIDE.md`,
`~/StudySync/.play-build/design-pass.md`. Claude Code also has the `frontend-design` skill for direction.
