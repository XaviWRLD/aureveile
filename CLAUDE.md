# myHeatedGloves – working preferences

## START HERE (added 19 Dec 2026)
- Read `ORGANIC_ECOM_PLAYBOOK.md` first: results log, winning formats, hooks/CTAs, Higgsfield costs and lessons, editing framework summary, sound library with drop times, footage inventory (used vs fresh clips), project log.
- On-screen text: `edits/REEL_ON_SCREEN_TEXT.md` (user's guide, 25 Dec 2026) wins over the framework for text placement, sizing and style: Montserrat Bold 68 px, white, 8 px black outline, centered at x=510, inside x 120–900 / y 320–1440, CTA from 80%. Example build: `edits/tossjet/build_reel01_v5.py`.
- Full editing spec: `edits/REEL_EDITING_FRAMEWORK.md`. Latest builds: `edits/hohohound/originals20/build.py`, `edits/hohohound/santa321_catmoms/build.py`.
- Story hooks beat ICP-claim hooks ~5x ("My Husky finally met someone louder than him" 8.6K vs "Every Husky Mom NEEDS this" 1.7K). Cat moms over-perform on IG.
- CTA keywords (PAW/HUNT/CAT/MOUSE/BALL/POP/GIFT) each need a DM automation to the right product page; today only PAW exists and it points to the projector.
- Single-pass loudnorm can land too hot: always re-measure with ebur128 and correct (edits/tools/fixloud.sh).
- Songs (mp3) are not in git; keep them locally in edits/Reels/songs/.

## Image / video generation (user feedback, Nov 2026)
- AI-looking, unrealistic images are NOT acceptable. Realism is the top priority.
- Preferred image model: **Nano Banana 2.1 at 4K** – it gave the user a realistic result where GPT Image 2.6 (1k, "low" quality default) looked fake.
- Never use low-quality / 1k defaults for frames meant for posting; always request the highest resolution/quality the model allows.
- Before generating, check the model catalog (Higgsfield `models_explore`) for Nano Banana / the latest photoreal model and use it.
- Prompt for realism: shot on iPhone, natural imperfect lighting, real skin texture with pores and fine lines, candid unposed moment, slight motion/handheld feel, ordinary real-world setting – avoid "perfect", glossy, studio, model-like looks.
- If I cannot view a generated result myself, say so and ask the user to check it before building on it.
- Only generate through Higgsfield when the user explicitly asks; otherwise write prompts for the user to run.
- Video generation (user rule, 22 Nov 2026): NO start-frame images, and NO reference frames taken from earlier videos/Reels (it makes results look like the old ones). Never generate concepts, scenes or looks similar to what was already made – check edits/ (9_reels, premium, scout_reels, native_ads, niche_reels) first.

## Results log (what NOT to repeat)
- 24 Nov 2026: 20 HoHoHound "Weihnachts-Mama" Reels + 20 gloves "engagement-hook" Reels, all re-cut from clips already posted in earlier Reels, posted hourly incl. overnight, commercial songs baked in, vote/tag/comment-bait hooks → all flopped (best 340 views/24 h). Don't recycle already-posted footage into new Reels, don't post more than 1–2 Reels/day per page, avoid engagement-bait hooks ("vote 1 or 2", "tag someone", "wrong answers only"), prefer in-app licensed sounds.
- 25 Nov 2026: 4 fresh-footage English 3-2-1 gloves Reels (competitor format) got 40 / 3 / 2 / 2 views in ~10 h on the myHeatedGloves page. Fresh content still ~0 reach → the page itself looks throttled after ~45 Reels in 3 days. Check Page status / recommendation eligibility before posting more there.

## Brand
- Store: myheatedgloves.shop (Shopify). Logo: "my" bold sans + "HeatedGloves" italic serif. Colors: black, cream, burgundy accent (#7a1e2c). Tagline: "Cold days. Warm hands."
- Product: black heated gloves, grey chevron, red button with 3-bar LED, buckle wrist strap, zipped cuff; runs on 3 × AA per glove (not rechargeable).
- Prices (user-set, updated 20 Nov 2026): $44.95 for 1 pair, $79.95 for 2 pairs. Ad creatives currently show no price (desire-led).

## HoHoHound (hohohound.shop)
- 27 Nov 2026: store switched to English + USD (theme "HoHoHound – English" live; old German theme kept unpublished). Prices (28 Nov): Santa Piggyback $49.95 (compare $69.95), Christmas Tree $29.95 (compare $59.95). Bundle: 15% off 2+ on page and at checkout (matching). Header "Christmas Sale" bar counts down to LA midnight daily.
- The old myHeatedGloves FB page is now "HoHoHound English". HoHoHound is NOT sold at Target – never claim it.
- Costume quality (user feedback 29 Nov 2026): the costume must look premium, not cheap. 480p + Topaz upscale (59 cr/video) made the costume look cheap → generate costume shots at 720p minimum. Reveal/reference images must show the costume fitted properly (hood on the head, ruffled tiers covering the body, thick plush fleece, neat stitching, crisp gold star, full round pom-poms) – reject any reference where it hangs loose or sideways before animating. Real costume: colourful pom-poms, plain green ruffles, no lights, no white trim.
- Dogs/pets in costume (user rule, 29 Nov 2026): always friendly, happy and relaxed – wagging tails, soft eyes, open-mouth "smiles", playful, snuggly – clearly enjoying it and comfortable, warm and cosy. Never stiff, sad, nervous or annoyed. Costume must look like high-quality premium materials (thick soft plush, neat stitching) in rich, vibrant, saturated colours (deep emerald green, bright cherry red, shiny gold star, bright pom-poms) – write this into every image/video prompt and grade final edits with a little extra saturation/warmth.
- Target audience (user rule, 29 Nov 2026): USA first, for max conversions. American homes/suburbs/settings, US English spelling (mom, color, realized), US-popular breeds (Golden, Lab, Doodles, Frenchie, Cavalier, Dachshund, Corgi, small fluffy breeds), US Christmas moments (Christmas morning, ugly-sweater party, Elf on the Shelf, front-porch decor, Friendsgiving). Post for US prime time (US East 7–10 pm = Malta 01:00–04:00 → schedule it; or US lunch 12–2 pm ET = Malta 18:00–20:00). Prices/shipping in USD; mention the US Christmas delivery cut-off.
- Results 3 Dec 2026 (IG/FB): "The tree in our living room moved" (green velvet tree-skirt cone, Genjutsu 3-2-1) = 45.8K IG / 5.4K FB. "Wait for grandma's/grandpa's/her reaction" 3-2-1s = 1.2–1.6K. Flops (100–200): gift bag/box or product-first openers, statement/irony hooks ("Grandpa said NO", "Ugly sweaters"), outdoor/window starts, and a straight repost of the winner (148). Every new HoHoHound concept must be a real 3-2-1 (Genjutsu opening + Seedance middle via edits/tools/join321_1080.sh + finish321_card.sh), not a plain Seedance clip.
- 9 Dec 2026 (FB): the 6 Dec 23:52 FB post of "The tree in our living room moved" = 16.1K views after 3 days, flat at ~2K for 2 days then a second-wave spike on day 3 (98.8% from Reels, 27x more non-follower views, 3-s views 8.3K = 52%, 643 reactions, 30 shares, 28 comments, 31 link clicks, 74 follows). FB can re-push a Reel 2–3 days later, so don't judge FB Reels before day 3 and don't delete/repost slow starters.
- 16 Dec 2026 (IG grid, hoho.hound): Winners = (1) old real-looking Santa holding the PopFetch ball with pet staring, story hook: "Santa said ONE gift each. Watch the dog…" (Golden + tux cat) 10.5K, "Cat moms… wait for it" 7.6K, "I told my Maine Coon to open it gently" 7.3K; young "dad Santa" + Lab 3.4K; Santa face close-up with no pet 567. (2) Blanket tease with a reacting pet: "My Husky finally met someone louder than him" 8.6K vs SAME visual with "Every Husky Mom NEEDS this" 1.7K (story hook beats ICP-claim hook ~5x); GSD backyard 3-2-1 5.1K; Chihuahua "something under the blanket is CHIRPING" 2.8K. Tired: green velvet tree-skirt cone repeats (318–1.7K). Projector-chase-only clips mostly 400–950, except "Tired pup = happy mom" 4.8K.
- Winning format: 3-2-1 blanket tease (Genjutsu motion transfer of the viral clip's hand timing onto our own new scene) + spoken "Three… two… one!" + reveal on the music drop + family reaction. "Wait for grandma's reaction" (grey blanket, golden puppy) hit 1.2K IG views in 2 h.

## Paw Projector (HoHoHound, confirmed from supplier footage 15 Dec 2026)
- Real unit: white paw-shaped dome with green LED, black base; our branded version has the HoHoHound logo on the base. Landed cost $26 to US ($16.90 + $9.10 freight), 6–10 days. Sell $49.95.
- Real modes only: (1) gold holes with grass/flowers + orange squirrel, (2) same gold holes + lilac mouse, (3) cyan rings + white mice (faint grid lines between rings are real). Animals are cartoon-style; videos may render them sharper/photoreal but must keep the same animals, colours and hole style. NO purple bunnies / red foxes unless the supplier confirms more modes.
- The squirrel mode HAS SOUNDS (the projector plays its own squirrel/game sounds) – use real-style squirrel sounds in Reels and mention sound as a feature.
- 15 Dec 2026 – NEW cheaper supplier, 3 styles now on the listing (Shopify product 16436445053260, handle paw-projector, title "Critter Hunt Projector – Interactive Pet Toy 🐾", option "Style", all $49.95 / compare $99.95): (1) Paw – Squirrel Hunt (gold holes + cartoon squirrel), (2) Kitty – Mouse Hunt (white kitty-head unit, cyan rings + mice), (3) Black Cat – Red Mouse Hunt (black cat-head unit, red "void" holes + red mice). Red mice are real on the black cat unit only. New supplier unit cost still unknown – ask before repricing. Variant images are supplier renders; swap in real footage when available.
- Funnel note: send the "PAW" DM/bio link straight to /products/paw-projector, not the homepage (248/260 sessions landed on / in Dec 1–14).

## TossJet (new brand, Dec 2026)
- Product: blue foam RC jet, soft-looking black nose, 2 rear propellers. Brand files: `brand/tossjet/v3_toy/` (current toy style; ignore the root and v2 versions). Storyboards: `edits/tossjet/`.
- TRUE TO SIZE (user rule, 25 Dec 2026): the jet must be shown at real size in every photo and video. Dimensions from the Gravity Gliders listing (confirm with our supplier): jet 32 x 25.5 x 9 cm (12.6 x 10 x 3.5 in), box 35.5 x 29 x 7 cm. Cues: held in one adult hand, about a 6-year-old's forearm + hand long, about twice the remote's width. Keep it at the same distance from the camera as the people, never closer. Reject oversized results.
- No SU-27 text or red star on the jet; no "indestructible" claim. Still to confirm with the supplier: soft nose, age rating, take-off distance, US toy safety papers.
- Supplier listing seen 26 Dec 2026 (AliExpress, model FX620, $17.95 incl. shipping per user): jet 34 x 25 cm, box 37 x 26 x 8 cm, remote 11.5 x 10 cm (use these sizes over the Gravity Gliders ones). EPP foam, listing says silicone nose. Two controls only (throttle + steering) = glider, not shown to hover or fly indoors. In the box: 1 battery (~35 min USB charge), 2 propellers, foam glue, wire landing gear, LED light strip. Box art appears to say 10 min flight. Colors: blue, red, yellow.
- Real jet is printed "SU-35", "FX620", "CHINA AIR FORCE" and red stars: our videos show a different, clean design. Need a plain version from the supplier, or videos must match the real one. No age rating or US safety papers shown on the listing.
- Variants seen 26 Dec 2026 (same listing, limited-offer prices): FX520 silver, F-35-like, 26.5 x 20.5 cm, $18.75, box says 14+; RX620 Camouflage 34 x 25 x 9 cm, $21.39, no text visible on the jet, red star on the box; J20 FX630 grey, $22.72, box says 14+; also SU57 FX657 and FX523 (not checked). CHOSEN: FX520 silver (user, 26 Dec 2026). Use its size and look in all new visuals; older blue-jet videos, images and orange box no longer match. Concepts: `edits/tossjet/CONCEPTS_FX520.md`. Angle: dads and teens 14+.
- AGE: boxes seen say 14+. Don't show young children flying the jet unless the supplier proves a lower rating; show teens, dads, adults.
- Target: US boy moms. CTA keyword: JET.

## Content
- Facebook Reels perform best (474k-view winner). Facebook captions: story-style, specific ICP, "Tag them 👇 Link in comments", max 4 Facebook-relevant hashtags (no TikTok tags like #TikTokMadeMeBuyIt).
- Top ICPs: Raynaud's / always-cold people (keep "comfort product, not a treatment"), gift buyers, dads, dog walkers.
