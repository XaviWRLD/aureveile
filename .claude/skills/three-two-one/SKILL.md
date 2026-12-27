---
name: three-two-one
description: Make a "3-2-1" blanket reveal hook for organic e-commerce Reels, TikToks and Facebook videos. A person says "Three" and teases the blanket, says "Two" and teases it again, then says "One" and pulls it off to show the product. Use whenever the user says "3 2 1", "321", "three two one", "blanket reveal", "blanket tease", "countdown reveal" or "reveal hook", or wants a hook that raises 3-second watch time by hiding the product first. Covers the concept, still images, the timed video prompt, a cheap 480p draft, the sync check, the 1080p final and the edit.
---

# 3-2-1 blanket reveal

## The concept

Something is hidden under a blanket. Each count is a promise, so people stay to see what it is.

| Count | What they say | What the hands do, during the word | What we see |
|---|---|---|---|
| 3 | "Three..." | Small lift, then drop | A thin sliver, nothing you can name |
| 2 | "Two..." | Higher, faster lift, then drop | A flash of color or a corner |
| 1 | "One!" | The whole blanket comes off in one sweep | The full product, sharp and still |

Rules that make it work:

1. **The hand moves while the number is being said.** Not before it, not after it.
2. **The blanket is already moving in the first frame.** No standing around first.
3. **Two is bigger than three.** The same tease twice feels like a loop.
4. **The blanket drops fully after each tease.** The product is hidden again.
5. **A half-second freeze before "One".** That pause is the tension.
6. **"One" is one clean sweep.** Slow or snagged pulls kill the payoff.
7. **Hold the reveal for at least 1.5 seconds** before the first cut.
8. **The first 3 seconds end between "Two" and "One",** so the viewer who reaches 3 seconds still has a reason to stay.

## Timing (8-second clip)

| Time | Beat |
|---|---|
| 0.0-1.5 s | "Three..." + small tease |
| 1.5-3.2 s | "Two..." + bigger tease |
| 3.2-3.7 s | Freeze, breath, tight grip |
| 3.7-4.6 s | "One!" + the pull |
| 4.6-8.0 s | Product in full, real reaction |

## Step 1: Pick the scene

Settle these before writing a prompt. Take what the user already gave and only ask what is missing.

- **What is hidden:** one product, a stack, a pallet, or the product in use.
- **Who pulls:** someone the buyer sees themselves in. A reacting pet or family member helps if it fits.
- **Where:** a real, ordinary place. USA homes, yards or stockrooms by default.
- **Blanket:** thick plush, one solid color that contrasts with the product, so the reveal is also a color change.
- **Grip:** hands on the edge they will pull toward. If they stand behind, the blanket comes up and back toward them.

Check `CLAUDE.md` and `ORGANIC_ECOM_PLAYBOOK.md` for brand rules, true product sizes, past flops and scenes already used. Do not repeat an old scene.

Do not show a real store's name, logo or look unless the product is really sold there. Do not show packaging that customers will not receive without telling the user first.

## Step 2: Stills

Make them in this order with the latest Nano Banana at 4K, and quote the credits:

1. **Product or box** close up, with the exact print.
2. **Uncovered scene:** what the viewer sees after "One".
3. **Covered scene:** the same room and camera, made from still 2 as the reference, with the person holding the blanket.

Look at every still at full size. Check logo spelling, count, size against the person, and hands. Fix a still before animating, because the video copies its mistakes.

Do not use a mid-pull still as a reference. It confuses the start of the video.

## Step 3: Draft video at 480p

- Model: `happy_wan`, `mode: generate`, 8 s, 480p, 9:16, `generate_audio: true`.
- Pass the stills as `image_references`: covered scene, uncovered scene, product close-up. No start frame.
- Get the price with `estimate_video_cost` first. It was 8 credits for 8 s at 480p in December 2026.

Prompt template (fill the brackets):

```
One continuous 8-second vertical phone video, no cuts, shot on an iPhone in [place]. Real unedited phone footage: slight hand shake, natural light, real skin, real fabric weight. No captions, no on-screen text, no music.

REFERENCES: image 1 is the exact opening situation: [person, room, blanket]. Image 2 is exactly what is under the blanket: [scene]. Image 3 is the product close up: copy its print exactly.

PERSON: [age, look, clothes, accent, mood]. Stands [position] and holds [which edge] of the blanket with both hands. Looks into the lens.

CAMERA: [height], straight on, product and face always in frame, stays in place.

TIMING, every hand move happens exactly WHILE the number is said:
0.0-1.5s: the blanket is already moving in the very first frame. Says "Three..." and at the same moment lifts it [a hand's width], only a thin sliver flashes, then lets it fall with a soft flop. Hidden again.
1.5-3.2s: says "Two..." and at the same moment lifts it higher and faster, [a flash of color], no logo readable. Freezes a split second, cheeky laugh, drops it. Hidden again.
3.2-3.7s: quick breath, tight grip, total stillness.
3.7-4.6s: shouts "One!" and on that exact word whips the whole blanket [direction] in one fast sweep, completely out of the way.
4.6-8.0s: [product] stands uncovered, sharp and perfectly still. [Real reaction].

RULES: [product] never moves, changes number, melts or changes print. True size: [cue]. Exactly [n] person with two hands. Says only "Three", "Two", "One", once each, in sync with the lips. Nothing is shown before "One" except the small slivers.

SOUND: raw room audio, voice clear and close, fabric rustle on each tease, a big whoosh on "One!", [reaction]. No music.
```

## Step 4: Check the draft

Run `scripts/check321.sh clip.mp4 outdir`. It makes a contact sheet with a time on every frame, plus a loudness curve.

- [ ] The blanket moves in the first frames
- [ ] There are two separate teases, and the second is bigger
- [ ] Each voice peak lines up with its lift
- [ ] The blanket is fully down between counts
- [ ] The pull starts on "One" and clears the product
- [ ] The product is not readable before "One"
- [ ] Count, size and print stay the same after the reveal
- [ ] Two hands, no extra people, no warped fabric

The loudness curve shows when there is sound, not which word it is. Ask the user to listen for the words and the accent.

**Known problem: the hands move after the word.** In the first draft the lift came 0.3-0.6 s after each number, even though the prompt asked for both together. Fix it in the edit, for free:

1. Find the frame where each word starts (loudness curve) and the frame where each lift starts (contact sheet).
2. Cut the still video frames between them. Cut the same number of frames from the silent audio after the word, so picture and sound stay the same length.
3. Keep the whoosh on the pull. Line that part up exactly.
4. Look at every cut for a jump in the face, hands or blanket.

Worked example: `edits/tossjet/321_pallet/build_draft1.py` (8.0 s became 6.1 s, with "One" at 3.1 s and the full reveal at 3.6 s).

**If the word comes after the lift** (1080p take, 27 Dec 2026): when the lift hides the face behind the blanket, move the audio word onto the lift. Cut the frames where the mouth says the number. The late "One!" goes onto the pull too, with room tone filling its old place. See `build_1080.py` in the same folder.

**If the product peeks out during a tease:** `cover.py` in the same folder stretches the blanket down over the strip, frame by frame. The model ignores "no boxes visible", so expect this on big lifts.

Tell the user what is wrong, then ask before paying for a retake. Small timing slips are often fixed for free in the edit by trimming the pauses between counts.

## Step 5: Final and edit

1. After the user approves the draft, quote and make the 1080p version with the same prompt and references. It is a new take, so check it again.
2. Put the music drop exactly on the reveal frame. Keep the song at about 0.35-0.6 under the counting and at 1.0 after it.
3. Add a white flash on the reveal: about 50% for 2 frames, then 20% for 2 frames.
4. Put a short story hook on screen from the first frame. No engagement bait such as "vote" or "tag someone".
5. Follow with 5-9 s of the product in use, cut every 2-3 s.
6. Put the CTA on screen from about 80% of the video.
7. Export 1080x1920 at 30 fps, one version with the song and one `_NoMusic`. Measure loudness afterwards, aiming for -14 LUFS.

On-screen text style: `edits/REEL_ON_SCREEN_TEXT.md`.

## Variations

- **Pet stare:** a dog or cat watches the blanket and reacts to each tease.
- **Moving blanket:** something shifts or makes a sound under it on "Two".
- **Family reaction:** the camera turns to the person seeing it for the first time.
- **Pallet or stack:** the restock version, good when real stock has arrived.

## What past results say

- Story hooks beat "Every [person] NEEDS this" hooks by about 5 times on the same video.
- "Wait for grandma's reaction" 3-2-1 Reels got 1.2-1.6K views. The best mystery reveal got 45.8K on Instagram.
- Outdoor starts, gift bags and showing the product first all flopped at 100-200 views.
- Reposting a winner flopped. Make a new scene each time.

Add each new result here with its views, so the format keeps improving.
