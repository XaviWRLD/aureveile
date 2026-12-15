# PopFetch Ball – 5 Santa hooks for the US (plan, 15 Dec 2026)

**Product:** PopFetch Ball – Pop-Up Flying Disc Dog Toy 🥏 (Shopify 16433504026956, handle `popfetch-ball`).
- $24.95, compare-at $45. Colours: pink, blue, green, red.
- How it works: press it flat and throw it like a disc; seconds later it springs back into a ball.

**Proven starting point:** "Cat moms… wait for it 😼" = Genjutsu job **1426c137** (Santa in his workshop, orange tabby, 720p) = **6.1K views**.
- Driving video: competitor clip **9f319664** (12.6 s), in four beats:
  1. 0–3.07 s: Santa's homemade cardboard ball gets crushed.
  2. 3.07–6.10 s: the gift box opens.
  3. 6.10–8.50 s: hallway chase; the ball is squashed flat and springs back.
  4. 8.50–12.6 s: the cat holds it flat, it pops up, the cat jumps.

Nothing is generated until the user says go.

## The idea
- **New hooks:** remake only the first ~6 s of 9f319664 (failed cardboard ball → gift box reveal) with Genjutsu at 720p. Each hook gets a new Santa, a new pet and a new American room.
- **Payoff:** cut to the PopFetch-in-action b-roll we already have.
- The hook is where the views are won. The payoff only has to show the pop-up.

## US targeting in every Reel
- **Setting:** American Christmas morning (brick fireplace with red stockings, tree with warm white lights, hardwood floors, a snowy suburban street through the window).
- **Animals and language:** US-popular breeds; "mom", not "mum".
- **Text and caption:**
  - CTA: "50% OFF today 🎄 / Comment "POP" 💬".
  - Caption: "free US shipping · order by Dec 18 for Christmas".
- **Posting:**
  - Schedule for 01:00–04:00 Malta (7–10 pm ET) and tag a US city.
  - Max 1 Reel per page per day.

## The 5 hooks (strongest first)

| # | On-screen hook | New cast and setting (Genjutsu, 9f319664 trimmed to 0–6.1 s) | Payoff b-roll |
|---|---|---|---|
| 1 | **Dog moms… wait for it 🐶** | Classic Santa, cozy American living room. A **Golden Retriever** waits beside him while his cardboard ball gets squashed. Then he opens the gift, and the Golden's head tilts at the PopFetch. | 498ae2a2, 8.5–12.6 s (pop-up jump; the Golden is in the shot) |
| 2 | **Cat moms… part 2 😼** | Different Santa (round glasses, rosy cheeks), Christmas-morning living room with a snowy window. A fluffy **grey Maine Coon** crushes the cardboard ball, then reaches into the gift box. | f4f242f5, 2.3–4.6 s (flat → spring-back) |
| 3 | **Santa tried to make it himself 😂** | Santa at a kitchen table covered in tape and cardboard, ugly-sweater family laughing in the background. A **Frenchie** stomps the cardboard ball flat, and Santa gives up and opens the real one. | 498ae2a2, 6.1–8.5 s (hallway chase + spring-back) |
| 4 | **Wait for grandma's reaction 👵🎄** | Grandma in a red Santa hat on the couch, the grandkids filming. A **Dachshund** destroys the cardboard ball; grandma opens the box and gasps. | f4f242f5, 0–0.8 s jump + 2.3–4.6 s |
| 5 | **He said the dog didn't need another toy 🙄** | Dad in a Santa suit (US dad look: beard, cap under the hat). A **Labrador** flattens the cardboard ball while dad laughs; mom hands him the real gift. | 498ae2a2, 8.5–12.6 s (another section, slowed differently) |

**Hook timing:** each hook is ~5–6 s and ends on the gift reveal. The beat drop lands on the payoff's pop-up jump, as in PawProjector_Backyard321_GSD_Beat.

## B-roll (product in action, already generated)
- **498ae2a2** (1080p, tuxedo cat + Golden, lime ball) and **f4f242f5** (720p, white British Shorthair, lime ball) both show the real mechanism: flat → springs back → jump.
- **1426c137** (the posted 6.1K Reel) is **not** reused.
- Each b-roll section is used in at most 2 of the 5 Reels, each time with a different cut, speed and caption, so Meta doesn't read it as recycled content.
- **If 498ae2a2 or f4f242f5 were posted anywhere,** generate 1 fresh 6 s b-roll at 720p (~42 credits) and use that instead.

## Cost (credits)

| Item | Credits |
|---|---|
| 5 reference images (Santa + pet + room, 4K) | 10 |
| 5 Genjutsu hooks at 720p (6.1 s source each, ~42 each) | ~210 |
| 1 beat (reused) + voice lines ("Ho ho ho", grandma gasp) | ~3 |
| Retry buffer (~15%) | ~35 |
| **Total** | **~260** (+42 if fresh b-roll is needed) |

The full 12.6 s driving clip would cost ~88 credits per hook. Trimming it to 6.1 s saves about 230 credits across the 5. Trimming needs the host `d2ol7oe51mr4n9.cloudfront.net` allowed so the clip can be downloaded.

## Expected views (from our own results)
- **Likely: ~12–25K total.** Hook 1 or 2 should be around the 6.1K original; the others ~1–3K each.
- **Upside:** one breakout → 50K+.
- **Sales:** ~46 orders per 1M views at $24.95 → ~1 order per 20K views. Only a breakout makes this pay.

## Before generating
1. Were 498ae2a2 (tuxedo cat + Golden) or f4f242f5 (white British Shorthair) ever posted?
2. Allow `d2ol7oe51mr4n9.cloudfront.net` so 9f319664 can be trimmed to 6.1 s.
3. Product reference: Shopify image popup-ball-pink.jpg (and the other colours). Use a different colour per Reel (pink, blue, red, green, pink).

## Build log – 15 Dec 2026 (all 5 generated)
- Scene refs (nano_banana_3 4K, 2 cr each): 525f9d24 Golden, 71026863 Maine Coon, 94ac2f94 kitchen, 19f12e2c grandma, b92e04aa dad Santa + black Lab.
- Genjutsu Motion Transfer 720p (42 cr each), driving video c89be4ba (first 6.1 s of the competitor clip): 8bd6a5b0 (1), e8eb8440 (2), 13426929 (3), e3d05613 (4), 9c38eb9c (5). Each prompt used 2 shots (Santa's DIY ball → paper burst; POV gift-box reveal) and an AVOID block (fire, text, glow). No fire and no baked-in text in any of the 5.
- Hook 3: the Frenchie came out as a fluffy chow-like dog (it inherits the cat's fluffy shape from the driving clip). Paper bursts in 1/3/4/5 rise in a tall streamer column; hook 2 scatters flat (best).
- B-roll ball colour fix: the payoff b-roll (498ae2a2 / f4f242f5) has a lime ball. `recolor.py` does a selective HSV hue swap (hue 65–150 °, sat > 0.35) → pink 330 / blue 225 / red 0. The couch, tree and room stay untouched.
- Payoff sections (each used ≤ 2×): 498 living-room pop (R1, R4), f4f carpet pop (R2, R5), 498 hallway squash (R3, R5), f4f close-up (R4). Pop frame = 10.7 s in both clips; hallway squash = 7.5 s.
- Music: new elevenlabs sleigh-bell build (22b8860f, 0–6.87 s) hard-cut into the 808 groove of 90d7703d at its drop. Drop placed on the squash/pop. SFX: Epidemic paper rip at 1.55 s + cartoon boing on the pop (downloaded once per video).
- Text: hook y=1020 (0–2.9 s), "Vs… the real one 👀" y=1240 (3.05–5.96 s), CTA "50% OFF today 🎄 / Comment “POP” 💬" (top over the dark couch, bottom on the hallway).
- Music versions are loudnormed to about -13.3 LUFS. NoMusic versions have SFX only at a fixed level (about -24 LUFS), to sit under an in-app sound.
- Credits: 10 (images) + 210 (hooks) + 1.75 (music) ≈ 222 cr.
