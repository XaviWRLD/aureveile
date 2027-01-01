# German pillow Reels (31 Dec 2026)
Rebuilt from three pillow Reels the user sent (blanket off 0-2.2 s, plastic torn and hand press 2.2-4 s, couple swaps pillow 4-6.2 s, close-up, he leans back). New people, rooms, blankets and clothes; German text; comment word RÜCKEN.
- 1 Berlin Altbau, 50s couple: "Dein Mann hat Rücken? HOL IHM DAS"
- 2 Bavarian attic room, about 70: "Kann er nicht flach liegen? Schick ihm das"
- 3 modern row house, 40s: "Dein Mann hat Rücken? Zeig ihm das NICHT"
"Rücken haben" is everyday German for a bad back. The originals' "now he rests comfortably every night" was left out: AI couple, so no customer result claims.
Song: ABBA Happy New Year, chorus 47.54 s lands on the 4.0 s cut (in-app start 0:43.5). Beat 0.4535 s. Build: `build_de.py`.
Photos (Nano Banana 3, 4K): 1a 104b89d6, 1b 2b94b8cc, 1c d554ae15, 1d c097b023; 2a 972cdcc7, 2b_v2 72f78292, 2c f7e02e24, 2d d8f3d5a9; 3a 184567b6, 3b 55fd7b23, 3c_v2 3c7ea8b5, 3d 15cc7eb5. Pillow reference fad28b21.
HappyWan 1080p: 1h b4eb6a86, 1c d23db6b1, 2h cbf7c2ae, 2c 0941ec39, 3h aca034f8, 3c 8e3561ad. Cost: 28 photos + 40 drafts + 160 finals = 228 credits.
What worked: one photo per state (covered / wrapped / couple before / couple after) as references; ask for "lips closed" or the man looks like he is snoring.
Open: RÜCKEN auto-reply (also RUECKEN, RUCKEN), native German check, supplier confirms back use, size and colour (earlier note says gray only for Malta; these show blue).

## Text style v2 (user, 31 Dec 2026): like the competitor
Their font is Proxima Nova Semibold (paid). We use Metropolis SemiBold (free, near-identical, `Metropolis-SemiBold.ttf`), white, 5 px black outline, up to 70 px, iPhone emojis on every caption. Emojis: PNGs from iamcal/emoji-data `img-apple-160`, saved in `emoji/` (not in git). Use this style for the German pillow Reels, not Montserrat.
Build: `python3 build_de.py Metropolis-SemiBold.ttf <song.mp3> <workdir> <1|2|3>`.

## 3-2-1 openings (31 Dec 2026)
New HappyWan openings: she counts "Drei, zwei, eins" and pulls the blanket on "eins"; the rest of each Reel is unchanged. Build: `build_321.py` -> `BACKNEST_321_*`.
480p drafts: 1 8466c0cf, 2 b348c6c3, 3 f8d12549 (18 credits). 1080p `{n}t_1080.mp4`: 1 f0a2ad4f-3593-4d5e-bdb2-0314e4630027, 2 d7d0b6a4-2171-4ae7-8f17-5a1e86d68016, 3 62cfe69e-4602-42cf-81e0-f53393c4ad0b (72 credits).
References: covered photo (a_hook) + wrapped photo (b_pillow) + pillow. No new photos needed.
Words were up to 0.7 s off the hands in 1 and 3: each word cut out and placed on its lift, pauses played at 2.5-3.5x. Works because nobody's mouth is visible.
ABBA chorus on the reveal: finished time 3.60 / 3.03 / 3.10 s, in-app song start 0:43.9 / 0:44.5 / 0:44.4.

## English test versions (1 Jan 2027)
Same video, song and timing as the German 3-2-1 Reels; only voice and text change: `python3 build_321.py <font> <song> <workdir> <1|2|3> en` -> `BACKNEST_EN_321_*`. Comment word BACK.
Hooks: 1 "His back hurts again? GET HIM THIS", 2 "He can't lie flat? Send him this", 3 "Wives, do NOT show him this pillow".
Voices (seed_audio, about 0.4 credits each, wav not in git): 1 Nora 3fd279f4-eacb-42f1-be1c-25b5f7858534, 2 Elena 37702563-0add-4bbd-8d21-0a671e6d47aa, 3 Sienna 2bdd90a0-560b-49d9-940a-8053f47e4ff1. Save as `voice_en/{1,2,3}.wav`.

## Couch shot (1 Jan 2027)
The sofa line now plays over each man asleep on his own living room couch (4 beats), then the cut to the bed carries the pillow line. In both the German and English 3-2-1 builds. Lengths 14.9 / 17.1 / 14.4 s.
Photos `{n}e_couch.jpg` (couple photo as the only reference): 1 a838d0e8, 2 28949de9, 3 9fa12687. Drafts: e6f17d8f, 8a2ebc9d, a0d9b30f. 1080p `{n}e_1080.mp4`: 1 eeec527f-8c9b-4575-907f-bae627d3f9f9, 2 e506de2b-19e7-4e83-920e-1cf696044ad3, 3 77b6c914-fbcd-4e97-a1ff-22fc993f0ad0. About 51 credits. Snoring raised 13 dB in the edit.
