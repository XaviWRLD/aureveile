# Pop-A-Doxie: competitor remake + 3 split tests (30 Dec 2026)
Same middle (press, plops into a drink, dog follows each drop) and same CTA (Comment "DOXIE", about 70%). Only the first 2-3 s and the hook text change.
Product look (pink lid, clear box, stopper) follows the competitor Reel; match it to the real unit before making videos. Lid top is smooth, dog shapes are underneath.
| File | Hook text | Job |
|---|---|---|
| 00_opening_v2 (main) | He's been waiting for this all day | 909db345-0cb2-4e59-a094-6d04cdda6f17 |
| 01_babies (A) | He thinks these are his babies | b66e8a12-4108-452f-b0b6-d721de80f7a5 |
| 02_race_v2 (B, low end raised, 3 iced teas) | Our dachshund takes the Sunday wiener race very seriously | 5b811385-acd0-42b4-b8c9-d9e21b8e968c |
| 03_mom (C) | We made mom 12 tiny versions of her favorite child | 564c977f-617e-4360-af3a-c38aa6e8a5d5 |
Fixes for the retakes: 01 lid must be smooth and the ice in a messy pile (now stacked like the competitor); 02 ice dogs too small, pitcher not at the end of the track; 03 ice dogs hard to see, mom looks sad. nano_banana_3 supports native 8K. User wants 8K and maximum realism.

480p drafts, 5 s each, happy_wan (5 credits each): main c78983e4-ef2b-4b8f-a31d-60937222c946, A ee3bff1f-5384-4d5e-ab82-49b1eb0cb946, C 6cd6b326-e8a9-4e69-9a27-72297cf654d1, B e3b6a008-a9d0-4bd7-a4b8-bebc183fa180.

Draft check (30 Dec): C mom works (best), A babies works (restack the ice in the final), B race works (three dogs, three glasses). Main press failed: lid lifted, ice fell as lumps. Fix: 04_drop photo (job 7936b9d9-e147-4691-832c-a232ef73d828, dachshund-shaped ice falling, lid closed; box too tall, use 00_opening_v2 for the box size) plus a prompt that keeps the lid shut and every piece dachshund-shaped.
Main press v2 (ea7e71bf-c6a9-484e-892d-524dc0c0f068): doxie shapes and closed lid OK, but two pieces hung in the air and the box was too tall (copied from 04_drop). v3 uses 05_landed (job 417c24d5-e122-4bef-8545-2bc7cb300c1d, low box, ice already landed) as the end state and 00_opening_v2 as the start state. Lesson: never use a mid-air photo as the video reference.
Main press v3 (ef3230c9-0f66-4dc6-8f4f-da816ad84776) works; go closer in the final. Shared clips: S1 plops f4971be1-fbe6-430d-8a80-ba4a4332012b (4 s), S2 last drop + CTA ea0d2652-8ce3-4113-84ea-5e78d5e5a0da (3 s). Edit: build_drafts.py.

## New Year's Eve split tests (30 Dec 2026) - song: ABBA "Happy New Year" (user's file, not in git)
Rules: only ice on screen, never the press box. Same elderly red dachshund with white muzzle in all clips. Same middle + CTA so only the hook changes.
- D "My husband said no more dachshunds in 2027. So I got 12 😂"
- E "Our old man stayed up till midnight for this 🥹" - photo job 6b60dad4-5dd9-4091-a313-e35738136afa
- F "12 wiener dogs just crashed our New Year's party 🎉"
Song: 132.3 bpm (beat 0.4535 s); chorus from ~48 s, strongest hits at 51.17, 54.79, 58.42 s.
HappyWan: 1080p = 4 cr/s, 480p = 1 cr/s.
Photos: D husband 37ac54f6-4196-429b-9702-9f77286d88ac, F party d6168ab1-cddf-45f5-8c84-556e6c9556af. 480p clips: E 0e33eae9-5b1d-4093-bb30-57b1733f5590, NYE plops a9a221c6-0d40-4850-ada1-a677429fcc13, NYE CTA ba501628-691f-4519-9241-11078a008e49.
D 67d4f619-fe50-428a-ad10-9b5f15b7e34c, F 8d67afff-c664-4255-a391-94cd91521397.

Redrafts at 480p: E2 1189fc80-ff72-4e3e-a592-084d5fd165a4 (closer, no tongue on the glass), F2 ebdc7d8d-bda5-4e48-9590-aa1a18f6d1d3 (closer, livelier dog, no bottle). D passed. D final text: "My husband said no more doxies. So I got 12 😂" on his shirt, never over the ice. In the 1080p prompt keep the dog tail out of frame. Edit: build_nye.py.
E2 and F2 passed at 480p. F text: "12 wiener dogs just crashed our party 🎉".
1080p finals (88 cr): D 671ff644-342d-4f85-86b9-e6abb35d205e, E 69cc329e-3ecd-4e68-aa09-63f036977d1f, F 2f8e3542-6c81-47ac-a371-7e02c3720377, plops c17eb3e8-2035-4735-b0ff-cfb650dc4b2d, CTA 0a302838-884a-4bf8-97e3-8a24fdc1cc2b. New takes = new timings: re-measure every event before running build_nye.py with tag 1080.
1080p finals built and sent 30 Dec 2026: NYE_{D,E,F}_*_1080_{HappyNewYear,NoMusic}.mp4 (10-11 s, not in git). In-app song start points (D / E / F): 45.27 / 46.36 / 46.51 s, so the chorus (47.54 s) lands on the laugh / plop / splash. Song placement not yet confirmed by ear.
Lesson: at 1080p HappyWan renders a new take, so timings and framing change every time.

## Tray Reel "coffee doxies" (30 Dec 2026)
Product: flat pink silicone tray, 9 cavities (3x3), upload 37a03052-a9a1-44a8-9649-131d3ee5fd0d. It makes FLAT smooth silhouettes: one front leg, one back leg, no ears. Never show round four-legged figures for it; it also means the A-F Reels (rounded four-legged ice, "12") do not match this tray.
Idea: the tray alone has little wow, so it is on screen about 2 s; the wow is frozen COFFEE doxies the same color as a real chocolate doxie, melting into milk. Hook: "I froze my coffee into 9 of him 😭". Coffee always out of the dog's reach (caffeine is toxic to dogs).
Photos v1 (rejected: wrong ice shape): 7cb21230-7214-4c57-9fb0-e5e073b08ba5, 89cdb302-36b6-46af-89e8-0edce3f63755, 1065a39d-f579-4674-834f-c4f87ff28a25.
Photos v2: 20_coffee_twin (a184a4c1-cfde-4a6b-bf10-d5a837e8d35c) great composition but the ice has an ear, tail and paws the tray cannot make; 21_coffee_tray (764e7548-f230-48ae-b6fb-11777cf0761a) tray is right, loose pieces still 3D with ears and facing the wrong way; 22_coffee_milk (ba46ddc1-b844-429c-97dc-860db3a72a66) close enough to use.
Next (waiting for the user's yes, 4 credits): redo 20 and 21. For 21 drop the loose pieces on the table, piece leaves its cavity facing right. Then 480p clips, about 12 credits.
Photos v3 (used): twin a0d70f8d-2f5e-45c9-b012-0adc57323dce, tray b14c1514-2724-4cc3-a4d4-b52ebe6c0a1e. What fixed the shape: a picture of one bare cavity shape as a reference (brand/doxie-on-ice/piece-shape.jpg, upload 0f72c991-ab2a-42d5-9682-d11dc89c44b8). Use it for every tray shot.
480p clips: T1 hook 6d129cde-a27d-4371-9205-d0f47a56f7cf (4 s), T2 tray 321dd967-31d1-4770-bb1a-898dcd14c252 (3 s), T3 milk fa73cb37-c74a-41f8-a003-1ca0dc1d8d21 (5 s).
Draft built with `build_batch3.py` (10 s, no music). For 1080p: the tray clip is the weak one (pieces drift, a fourth gets four legs), only 1.1-2.36 s is used; ask for one row popping out at once.
1080p: T1 65ec772e-6936-44cc-9e8d-cf8840f3437e, T3 208eccc1-9915-4846-81d8-37b05a377cec, T2 tray from the refilled photo 23_tray_full.jpg (upload 18f2dacd-7b55-4677-8923-951dd4c9eaf0). Song: Be My Baby (drop 130.48).
1080p song edits: `build_final3.py` (A/B/D). In-app song start: frozen phone Thunderstruck 2:36.9.
Finals built 30 Dec 2026 (`FINAL_*_{Song,NoMusic}.mp4`, not in git). In-app song starts: husband Can Can 1:41.3, doxies Be My Baby 2:06.9. Tray clip 0afa74fd-cab2-4a90-819e-eb9fe08d1be7: usable only to 1.74 s (landed pieces are lumps). Husband flight shot: a second jet under his arm, only 7.02-8.17 s used, cropped.
