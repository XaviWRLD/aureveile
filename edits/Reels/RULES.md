# Reel Editing System – house rules (HoHoHound)

Source: the user's "Reel Editing System" document (shared 10 Dec 2026), adjusted by the reference study (refs/STUDY.md) and AGREED with the user on 10 Dec 2026:
- Hooks stay 4–5 s, median 4.0 (user's call; refs had ~3.3 s).
- NO zooms: steady handheld footage only (refs had none).
- CTA appears at ~70 % of the reel (66–74 %), on a cut.
- Captions: thin outline (refs), not the heavy 5×size/67.5 outline.
- CTA wording from refs: `Comment "DOG" if` / `you want one! 🔥` (or `you need this ❤️👇`).

## Workflow
1. Intake → 2. Setup (done 10 Dec 2026) → 3. Study refs (refs/STUDY.md, confirm ~8-line summary with user) → 4. Style → 5. Edit → 6. 720p preview (codes R1, R2…), apply feedback exactly, final 1080x1920 60 fps → 7. editor/edit_reel.py + editor/specs.py.

## 4.1 Shape
- Hook 4–5 s (median 4.0): ONE clip with its own sound, ends right after its payoff.
- Body 6–8 s: 4–6 short shots, middle shots ~1.3 s (0.6–2.1).
- Last shot ~2 s (1.4–2.5): the money shot.
- Total 13–15 s (median 13.2), never < 11 s or > 15.5 s.
- Hard cuts only, ~6 cuts (4–9). Hook→body cut lands EXACTLY on the song drop. Every other cut on a beat.

## 4.2 Clips
- One product setup per reel, same people/dog throughout; every body shot from ONE end clip.
- A shot never runs across a cut inside the clip. Start each shot on the frame its action starts.
- Speed never below 0.8x. Best-quality hook copy (4K60). Never a shot where the product looks wrong.

## 4.3 Song
- Fits the feeling (cozy/giftable: crooner or Christmas classic; "wait, what?": punchy).
- Clean original recordings only, no sped-up remixes or ripped audio; no song on > ~40 % of one product's reels.
- songs/songs.json: {"song1": {"path": "songs/song1.wav", "drop": 14.77, "bpm": 126, "min_off": 0}}
- song_start = drop − hook_end. Never start in a quiet intro.
- No song file → export with no song and give the exact start second for the in-app picker.

## 4.4 Beats
- librosa beat_track; half-time fix if median gap > 1.5x BPM period; extend grid if tracker stops early.
- Snap drop to nearest beat. Cuts within ±1.5 frames of a beat at 60 fps (aim ±0.5).
- Body shots whole beats (halves allowed): middle 2–3 beats, last 4–5 beats.

## 4.5 CORE RULE
Text changes only on the exact frame of a cut, and that cut is on a beat. Move the CUT, never the text. Text from frame 0 to the last frame, zero blank frames.

## 4.6 Captions
- 2 per standard reel: hook line from frame 0, then CTA to the last frame. CTA starts at ~70 % (66–74 %) of the reel, on a cut (agreed 10 Dec 2026; system default was 57–60 %).
- Font: Proxima Nova Semibold → fallback Montserrat SemiBold (fonts/Montserrat-SemiBold.ttf). 73 px, white #FFFFFF, outline #191919 THIN (2.2×size/67.5, round joins, stroke then fill; agreed 10 Dec 2026), line height size×79.5/67.5, block centred at y=379, each line centred.
- Max 2 lines, ~22 chars / ~6 words per line, no line wider than 92 %. 1–2 native emoji at end of last line.
- Never: shadow, box, animation, fade-in, word-by-word, text mid-screen.
- Hooks: in-store ("RUN don't walk to..", "SPRINT to for this..") or at-home ("Don't show this to a..", "Every NEEDS this..", "The perfect gift for a doesn't exi-"). Never invent store verbs.
- CTA: `Comment "KEYWORD" if` / `you want one! 🔥` (or `you need this ❤️👇`). Never say "link".
- Render with editor/caption.py (headless Chromium canvas), one at a time.

## 4.7 Zooms
- NONE (agreed 10 Dec 2026, refs use steady handheld shots). Every shot is static (scale 1.00).

## 4.8 Audio
- Hook keeps its own sound at 60 %; song ducks only while the hook makes sound (sidechain), full level from the drop; hook sound fades out over 40 ms at the cut.
- Level sources loudnorm I=-16:TP=-2; final mix −14 LUFS, peaks < −1 dB; 0.25 s fade-out at the end. Sound from frame 1.
- No extra sound effects, no second music track, never loop a song.

## 4.9 Formats
- Standard hook: Hook → CTA.
- 3-2-1 reveal: Hook → CTA; countdown heard and exact ("Three, two, one"), hook ends right after the reveal.
- In-store: hook ends on the payoff.
- Problem vs solution v1: "The problem.." → "VS.." on drop → "The solution.." on the cut where it visibly works → CTA. v2: one hook line → CTA.
- Concept vs: "The prototype.." → "VS.." on drop → "The product.." on full reveal → CTA over last 2 shots (CTA ~80 %).

## 6. Ship
- Preview 720p crf 18; final 1080x1920 60 fps crf 16 -preset slow, AAC 256k, -map_metadata -1, faststart.
- Verify final vs preview (same cut frames, audio offset, length).
- finished/<product>_<reel>_EDIT.mp4 (never overwrite; version suffix) + log in finished/MANIFEST.md. Move shipped raw clips to archive/.

## 8–9. Split tests / languages
- Split-test only after ~10K views: 3–5 versions changing ONE thing, each with a different caption; judge at 48 h.
- Foreign versions: native casual phrasing; cut must differ (change ≥ 2 of: small jump cut in hook, bridge clip, end clip/order). Ship as _EDIT_<LANG>.mp4.

## 10. Never
Change a caption mid-shot · blank frame between captions · animate/fade text · any zoom · crop the product / push it under text · mix setups or people · slow below 0.8x · loop a song · say "link" · invent store verbs · ship a final not approved as preview · overwrite a finished file · re-edit approved reels unasked · log into the user's accounts or use their cookies.

## HoHoHound-specific (from CLAUDE.md)
- US audience, US English. Comment keyword: DOG (confirm per product).
- No engagement bait ("tag someone", "vote 1 or 2", "wrong answers only"). Never mention Target.
- Never recycle already-posted footage. Max 1–2 Reels/day per page. Prefer in-app licensed sounds.
- Costume must look premium; dogs always happy and relaxed.
