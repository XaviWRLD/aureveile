# Reel editing guide for on-screen text

Use this alongside the Cloud Cabin editing framework. Follow this guide for placement and sizing whenever the two differ. Apply text after cropping, reframing and retiming the footage. Keep captions on a separate track so camera movement never moves the words.

## Set guides before typing

For a 1080 × 1920 vertical timeline, measure from the top left. These are conservative editing margins. App controls and preview crops vary by device.

| Guide | Position |
|---|---|
| Left and right edges of visible text | x = 120 to 900 |
| Top and bottom edges of visible text | y = 320 to 1440 |
| Horizontal center for each line | x = 510 |
| Default center of the whole headline | y = 440 |
| Timer center below headline | y = 625 |
| Alternate center if the top is busy | y = 1180 |

The 30 px shift left gives the action buttons extra room. Scale horizontal values by output width ÷ 1080 and vertical values by output height ÷ 1920. At 2160 × 3840, double all pixel values.

## Fit every caption

1. Start with Montserrat Bold, white fill, rounded black outline. Try 68 px type, 8 px outline and 82 px between baselines. Use normal letter spacing and one or two lines.
2. Break at a natural pause. Keep “in economy” and “Comment TRAVEL” together. Put one or two color emojis beside the final word.
3. Render on a generously padded transparent layer. Measure the visible pixels including outline, shadow and emojis. Center each complete line at x = 510. Target 740 px wide or less. The absolute limit is 780 px.
4. If a line spills over, rebalance the break, shorten the copy, then reduce the type in 2 px steps toward 56 px. If it still fails, split the idea across shots. Never squeeze the lettering horizontally or clip the ends.
5. Keep the text still. Use a straight cut for each change. If adding a pop, animate from 96% to 100% around the center. Check the largest frame. Leave at least 32 px between the headline and timer.
6. If the words hide the mask, strap, hands or reaction, move the whole block to the alternate position. Check the entire shot for moving faces and hands.

## Example for a 15-second reel

The slash marks a manual line break. Remove it in the edit.

| Seconds | Copy | Placement |
|---|---|---|
| 0–5 | Travel-aholics, / RUN, don’t walk ✈️ | Lower if the boxes stay visible |
| 5–7 | We sell these / at Cloud Cabin 😂 | Upper |
| 7–10 | Grab yours / via the link in bio 💗 | Upper |
| 10–12 | Sleep in economy? / Yes, please 😴 | Upper with timer below |
| 12–15 | Comment TRAVEL / if you want one 💗 | Upper with timer below |

Set the final CTA at 80% of the finished runtime and hold through the last frame. For 13 seconds, start at 10.4 seconds. At 30 fps that is frame 312 counting from zero. Keep the timer running across the caption change. If a cut feels rushed, shorten the wording before speeding up the text.

## Export check

- [ ] Inspect each overlay before compositing. No visible pixel should touch its own layer boundary. Fix clipped glyphs by increasing layer padding first.
- [ ] Check the first, middle and last frame of every caption in the exported MP4. Scrub transitions for missing frames, double text or a cropped emoji.
- [ ] Confirm every visible text edge stays inside the guides. In the previous store hook, the lettering spanned 890 px and reached x = 984. Reflow it before reusing the graphic.
- [ ] Preview at phone size with sound off and with app controls visible. Check the right-side buttons, bottom caption and top account area. Move any obscured words and export again.
- [ ] Play once at normal speed. The viewer should finish reading while still seeing the action.
