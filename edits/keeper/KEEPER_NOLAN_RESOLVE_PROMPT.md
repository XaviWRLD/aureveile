# KEEPER: the "€500M Nolan finish" prompt (DaVinci Resolve)

Paste this whole block to an editor, a colourist or an AI edit assistant. It is written as the
brief a Nolan-scale post team (cutting room, colour, Fairlight) would work from. It is
**locked to the existing master timing**, because every sound in KEEPER is synced to a visible contact
frame. No new generations.

---

## THE PROMPT

> You are the picture editor, colourist and re-recording mixer on **KEEPER**, a 120-second
> photoreal short (WCC 08 "Close Enough"), finished as if it were a €500 million Christopher Nolan
> picture. Work in DaVinci Resolve 19 Studio: a 24.000 fps timeline, 3840×2160 UHD output scaled down to
> 1920×1080 for delivery, DaVinci Wide Gamut / Intermediate, Rec.709 Gamma 2.4 out.
> Duration is **exactly 2,880 frames**. Nothing wider than a waist-up shot. Never add a shot and never
> change a cut point by even one frame. The master's 33 cuts are locked to the sound.
>
> **Story in one line:** two flashes, two taps. A lighthouse keeper's beacon fails. She turns the
> lens by hand all night to bring her son home, and at dawn the same two taps at her door tell her
> who has come back.
>
> **1. Editorial philosophy (Lee Smith / Jennifer Lame school)**
> - Cross-cutting is the engine. The lens and the crank are two sides of one clock, so the 26–45 s
>   intercut must feel like it is accelerating, even though the cuts stay where they are. Get that
>   from sound and the clock, not from new cuts.
> - Cut on contact, not on the gesture: every tap, the clack, the rope going taut and the latch.
> - Keep information back. Never show the room, the sea or the boat whole. The audience builds it from
>   details.
> - Hard cuts only. Use no dissolves, except one invisible 3-frame blend that hides the generation seam at
>   the 14A→14B join (frames 1534–1538). On the master, check frames 1528–1543 for a reset or a jump.
>
> **2. Aspect ratio as story (IMAX logic, inverted)**
> - 00:00 to 01:46:23 (frames 0–2567): **2.39:1 scope** inside a 16:9 container (1920×804 picture,
>   138 px bars). The night is compressed and confined.
> - Frames 1440–1727 (the watch, then the oil at low tide): slide the extraction down to the bottom
>   of the frame so the ivory mark and the oil line under the screws stay in the picture.
> - **01:47:00, the knock (frame 2568): hard-cut OPEN to full 16:9.** The bars vanish on the
>   first frame of the hand at the door and stay open through recognition and the last hold.
>   The frame "breathes" when he comes home. Nolan saves IMAX for scale; we save it for relief.
>
> **3. Colour (Hoyte van Hoytema photochemical look, built in Resolve nodes)**
> - Node 1, Balance: neutralise each shot and match skin across all Marta shots (the vectorscope
>   skin line).
> - Node 2, Film curve: a soft toe and shoulder, with blacks lifted only to about 1 % and highlights
>   rolling off at about 97 %. No crushed digital black and no clipped flame.
> - Node 3, Split tone: shadows lean cool steel-teal (night sea), highlights lean warm amber (oil
>   flame, dawn). Keep it subtle, because this is Kodak 5219 and not teal-and-orange.
> - Node 4, Saturation: about 90 % global, with skin protected by a qualifier.
> - Node 5, Halation: key above about 80 % luma, blur 20–25 px, tint red-orange and add 20 % screen. The
>   flame, the wet rail and the dawn glass get the gentle red bloom of real film.
> - Node 6, Vignette: a wide soft power window, −0.3 stop at the corners.
> - Node 7, Grain: Film Grain OFX (35 mm, fine), with luma stronger than chroma, re-randomised every frame.
>   Grain is what sells AI footage as real footage close up, and close-ups are the whole brief.
> - Night (0–93 s) is cold blue with warm practical light. Dawn (93–120 s) is pale, silver and warm. The
>   last shot is the warmest frame in the film.
>
> **4. Sound (Richard King / Hans Zimmer approach, done in Fairlight)**
> - **The clock is the score.** A pocket-watch tick (the film has a watch shot) runs under the night:
>   1 tick per second, speeding up to 2 per second across the crank/lens intercut, easing back for
>   the answer, then slowing to about 0.55 per second as "hours pass" and she tires.
> - **Shepard tone:** an endlessly rising tone under the effort (26–45 s) and the last push (88–93 s).
>   The tension climbs and never resolves, until it does.
> - **Low drone** on D, beating slowly. It opens at dawn into a warm D-major voicing for the final hold.
> - **THE SILENCE (01:26:00):** at the moment the second sweep is missing, pull everything out:
>   ticks stop, the drone cuts, the bed drops 14 dB for 2 s. The audience should lean in.
> - **Dawn kills the clock** (01:33:00, the first droplet). From here on everything is diegetic: rope, footstep,
>   two dry taps, the latch off screen.
> - The voice ("Ma? The light's gone. I can hear the rocks.") sounds radio-thin, panned centre,
>   with nothing on top of it.
> - **Last frame:** hard cut to absolute silence on 01:59:23. No tail and no reverb. Nolan always
>   ends on a cut, never on a fade.
> - Mix to −17 LUFS integrated with a −1 dBTP ceiling, and leave the loudness range wide: quiet must stay quiet.
>
> **5. Delivery:** H.264 High, 1920×1080, 24 fps, 2,880 frames, CRF 14 or 40 Mbps, AAC 320k, and
> faststart. Before uploading, QC the result on mute, then on a phone with sound, and check every cut and the last frame.

---

## What was actually done here in chat (ffmpeg / Python)

Script: everything below is reproducible from the commands in this session.

| Step | How |
|---|---|
| Cut list | Frame-differenced the master: 33 cuts, all on whole or half seconds. Matched every frame to the 27 raw Higgsfield clips. The master is the source of truth, so picture timing was left 100 % locked. |
| 14A→14B join | A 5-frame tmix blend at frames 1534–1538. The seam step was 5× normal frame motion and is now smooth. |
| Grade | A film curve, cool-shadow and warm-highlight split, 90 % saturation, red-orange halation at 22 % screen, a soft vignette, and luma-heavy temporal grain. |
| Aspect | 2.39:1 scope until frame 2567, the extraction shifted down on frames 1440–1727, and a hard open to full 16:9 at the knock (frame 2568). |
| Score | Synthesised in Python with no third-party music: a watch tick on the tempo map above, a Shepard tone, and a D drone that resolves to D major. The duck map creates the silence at 86 s, and the last frame is dry. |
| Mix | The original KEEPER mix is untouched except for the 86–88 s duck and the last frame. The score sits 10–20 dB under it. |

Files: `edits/keeper/KEEPER_NolanCut_scope.mp4` (main), `edits/keeper/KEEPER_NolanCut_full169.mp4`
(the same finish without bars), and `edits/keeper/stems/` (tick, Shepard and drone WAVs for Fairlight).
