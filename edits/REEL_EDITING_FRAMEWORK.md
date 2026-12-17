# HoHoHound Reel Editing Framework

How every HoHoHound / Paw Projector Reel is planned, generated and edited.
Built from what actually worked:
- "The tree in our living room moved": 45.8K IG / 16.1K FB.
- "Wait for grandma's reaction" 3-2-1s: 1.2–1.6K.
- The Santa 3-2-1 Reels.

---

## 1. The structure (9:16, 11–14 s)

| Time | Beat | What's on screen | Text | Audio |
|---|---|---|---|---|
| **0–4 s** | **Hook: 3-2-1 tease** | Someone (Santa, mom, grandma) holds a blanket over the product. The pet stares at it. On **"Three!"** the blanket lifts a few inches and drops back. On **"Two!"** it lifts higher and drops back. On **"One!"** it whips off. Camera pushes in or orbits. | Hook text, 2 lines | Spoken "Three… two… one!" with big emphasis. Music is ducked under each shout. |
| **~4–5 s** | **Reveal + switch-on** | The product is revealed with its logo visible. Close-up of a finger pressing the button. The room lights go off and the projection appears. | none | **Music drop lands exactly on lights-off** (beat-snapped). |
| **5–11 s** | **Payoff: the pet loses it** | The pet chases the critters. The angle changes every ~2 s, low at pet height. A miss, a spin, then a catch ("pop"). One quick cut to the human laughing, e.g. Santa's "Ho ho HOUND!". | none | Game sounds (boing on each hop, pop on each catch), pet yips. Music at full level. |
| **11–14 s** | **Happy ending + CTA** | The pet flops down happy next to the product. One last critter hops in the foreground. | CTA, 2 lines | Music fades out over the last 0.6 s. |

**Rules**
- The first frame must already be moving or tense: the blanket in hand, the pet staring. Never open on a product-first shot, a gift bag or box, an outdoor shot or a window.
- The reveal and the drop happen at the same moment.
- Pets are always happy and relaxed: wagging tails, soft eyes, open-mouth smiles. Never stiff, scared or annoyed.
- Use US homes and settings: Christmas tree, fireplace, stockings, hardwood floors.
- Cut dead air. If a shot is blurry or broken, trim around it rather than paying to regenerate.

---

## 2. On-screen text

- **Plain white text only**: Inter Bold, no outline, no shadow, no box. Emojis are Apple emoji PNGs, never system font emojis.
- **Hook**: 2 short lines from frame 0 until the reveal (~3.8 s). Call out the ICP:
  - "Don't show this to a Corgi mom 🐶"
  - "Every OLD dog needs this! 😱🤣"
  - "Wait for my Golden's reaction 😳"
- **CTA**: the last ~1.5–2 s. "50% OFF today" plus "Comment "PAW" for the link 💬".
- **Placement**: put text on a calm, darker area: a red blanket, a dark floor or a wall. Never put it over Santa's white beard, bright tree lights or the product logo. Check every caption on a frame grab before export.
- No other text: no subtitles, no stickers, no extra labels.

Caption roles and their vertical centers (1080×1920 canvas), set in `caps.py`:

| Role | Center y | Use |
|---|---|---|
| `hooktop` | 230 | Hook at the top, when the top of the frame is dark or plain |
| `main` | 400 | Big text near the top |
| `mainbox` | 1480 | Hook on the lower third, e.g. on the blanket |
| `cta` | 330 | CTA at the top |
| `ctalow` | 1720 | CTA on the dark floor at the bottom |

---

## 3. Music and audio

- **A Christmas song plays from frame 1.** No silent intro.
- **Beat-snap**: start the song so its drop lands on the reveal or lights-off. `build.py` does this: `song_start = nearest_beat(drop) − drop_at`.
- **Ducking**: bring the music down to 0.18–0.25 under each spoken line (3-2-1 shouts, "Ho ho HOUND") so the voice cuts through.
- **Mix**: clip audio at 1.0 plus music at ~0.45, then `loudnorm I=-14 : TP=-1.5 : LRA=11`. The final file should measure about −13 to −15 LUFS.
- **Always export a NoMusic version** (`song_gain 0`, no duck) so an in-app licensed sound can go on top when posting. In-app sounds get better reach than baked-in commercial songs.
- Song library: `edits/Reels/songs/`. Each song has a `.beats.json` file.

| Key in `build.py` | Song | Drop time (s) |
|---|---|---|
| `alliwant` | All I Want for Christmas Is You | 49.95 |
| `sleighmc` | Sleigh Ride (Mariah) | 19.5 |
| `sleigh` | Sleigh Ride (Ronettes) | 13.5 |
| `mambo` | Mambo No. 5 | 55.12 |

Also in the library, not yet added to `build.py`: Last Christmas (plus the Pudding Mix), Christmas (Baby Please Come Home), Be My Baby.

- **Don't reuse the same song** on back-to-back Reels on one page.
- **Always have a human listen to the final audio.** The automated checks only measure levels.

---

## 4. Look

- Every segment gets the same treatment: 30 fps, 1080×1920 (scaled up and cropped, Lanczos), then a slight boost:
  - `eq=saturation=1.08`
  - `colorbalance=rm=0.02:bm=-0.02` (slightly warmer)
- For HoHoHound costumes, grade a little more saturated and warmer (rich emerald, cherry red, gold).
- Export: H.264 CRF 17, yuv420p, AAC 192k at 48 kHz, `+faststart`.

---

## 4b. Motion edits: visual hook, riser, zoom-out, transitions (added 15 Dec 2026)

Every 3-2-1 now gets these. Reference build: `edits/hohohound/flag321/build.sh`.

**User feedback, v3 (15 Dec 2026). This overrides the table below where they conflict:**
- Use ONE constant, very subtle zoom-out across the whole hook (1.05× → 1.00×). No punch-ins and no zoom bumps on the counts. Keep the reveal flash and the transition.
- Let the hook breathe: use the full tease (about 4.8 s to the reveal). Don't cut the pauses.
- The CTA comes in at **70 % of the video** and holds to the end.
- Target 13–14 s with no extra generations. Stretch the b-roll with slow motion, using `setpts=PTS/0.68` plus `minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1` (smooth, but slow to render: about 4 min per export).

| Effect | When | How (ffmpeg) |
|---|---|---|
| **Visual hook (punch-in)** | Frame 1 to 0.3 s | The zoom starts at 1.18× and eases to the base level, so the first frame already moves. Hook text is fully visible on frame 1 (no fade-in). |
| **Count bumps** | On "Three", "Two" and "One" | A 0.12 s +3–4 % zoom bump on each spoken word, so the cuts feel punchy without real cuts. |
| **Subtle zoom-out** | 0 s → reveal | The base zoom goes 1.06× → 1.00× across the whole 3-2-1 (slow, barely visible, builds tension). The b-roll also gets 1.05× → 1.00× over its length. |
| **Reveal flash + punch** | The reveal frame | A white flash at 55 % for 2 frames, then 25 % for 2 frames, plus a 1.08× → 1.0 punch over 0.3 s. |
| **Riser** | 0 s → the drop | A synthesized riser (rising sine sweep plus growing filtered noise, made with `aevalsrc`, so there is no licence issue). It peaks just before the drop and stops hard on it. Keep the riser peak about 40 % quieter than the drop (gain ~0.28), or the drop feels weaker. |
| **Transition hook → b-roll** | Right after the reveal | `xfade=transition=zoomin:duration=0.3`: it zooms through the product into the payoff scene. |

Zoom technique: `scale=w='2*trunc(1080*(Z)/2)':h=-2:eval=frame,crop=1080:1920`. Z is an expression of `t` (base zoom-out plus `max(0,1-|t-T|/0.12)` bumps).

**Music levels with a riser:** song 0.22 before the drop, 0.8 after, then `loudnorm -14`. Check the RMS envelope: the drop must clearly be louder than the end of the riser.

**Hook text proven by competitors:** "Do NOT let a dog mommy see this 😍" (a Leap-store competitor got big views with "Do NOT let a Dog Mom see this").

**CTA (clear version):** 2 separate lines that pop in 0.3 s apart. "50% OFF today only 🎄" (84 px), then "Comment “PAW” for the link 💬" (72 px). Hold both for the last ~4.5 s, on the dark floor (y 1520 / 1640).

---

## 5. Post caption (100–150 characters including hashtags)

```
Line 1: hook with emojis (story or ICP)
Line 2: Comment "PAW" for the link 🐾
Line 3: exactly 3 relevant hashtags
```
Example (122 characters):
```
Ho ho HOUND 🎅 Santa just made my Corgi's whole Christmas 🐿️
Comment "PAW" for the link 🐾
#corgi #corgisofinstagram #dogmom
```
- US spelling (mom, color, favorite).
- No engagement bait: no "vote 1 or 2", "tag someone" or "wrong answers only".
- No TikTok tags on Facebook. Never claim HoHoHound is sold at Target.

---

## 6. QA before anything is sent

1. **Contact sheet** (2 fps): check the product shape and logo, critter count and quality, stray beams or lines, extra people or animals, and the pet's mood.
2. **Frame grabs** at the hook, the reveal, mid-chase and the CTA: is the text readable, and is the logo or a face covered?
3. **freezedetect**: no frozen stretches longer than 0.5 s.
4. **ebur128**: integrated loudness around −14 LUFS.
5. **RMS envelope** of the clip audio: confirm the 3 shouts land where the blanket lifts.
6. Duration 11–14 s; caption 100–150 characters.
7. Tell the user what is not perfect (faces soft, a line visible, and so on), and ask them to listen.

---

## 7. Posting

- **Max 1–2 Reels per day per page.** Never recycle already-posted footage into a "new" Reel.
- **US prime time**: 7–10 pm ET (01:00–04:00 Malta, scheduled) or 12–2 pm ET (18:00–20:00 Malta).
- **Don't judge Facebook Reels before day 3.** FB re-pushes slow starters. Don't delete or repost them.

---

## 8. Generating the clip without wasting credits

**Order of work:** reference images (2 credits each) → one video at 720p → edit. Use 1080p only for a proven winner. Generate one thing at a time and check each step before paying for the next.

**Prices** (Seedance 2.5, per second):

| Resolution | Credits per second | 14 s clip |
|---|---|---|
| 480p | 3 | 42 |
| 720p | 7 | 98 |
| 1080p | 16 | 224 |

A 480p draft followed by a 720p finish costs more than going straight to 720p.

**Hard rules**
- No start-frame images. No frames taken from our earlier videos.
- Product, logo and projection reference images are fine as `image_references`.
- Leave out the competitor video reference unless the remake truly needs its timing. It makes the model copy their props (their orange projector, their 14-ring layout).

**Prompt anatomy** (this is what stopped the hallucinations):
1. **Setting**: "Realistic handheld iPhone video, cozy American living room at night…"
2. **Cast lock**: "ONE Santa… ONE Corgi… same in every shot, nobody else appears."
3. **Reference roles, one per image**:
   - "IMAGE 1 is the ONLY projector… keep its exact shape and logo."
   - "IMAGE 2 is exactly what it projects."
4. **Projection rules**:
   - EXACTLY N rings, never more.
   - Floor plain before switch-on.
   - No beam, laser or line from the projector.
   - Critters always full, detailed and large in frame.
   - Each critter leaps into the NEXT ring, never back into the same one.
5. **Timed beats**: "0–1.3 s: …, 1.3–2.6 s: …". Quote every spoken line exactly ("THREE!", "Ho! Ho! HOUND!").
6. **Sound list**: voice character, game SFX, pet sounds. End with "No music, no on-screen text."

**Check the driving/source video's sharpness first** (17 Dec 2026). Genjutsu Object Swap / Motion Transfer keep the source's detail and blur. The McDonald's Happy Meal hook stayed soft even after a 1080p upscale because the competitor source was only 712×1276 and already compressed. Use a source that is at least 1080p and sharp (download the original post in top quality, or film your own clip on an iPhone) before paying for 720p/1080p.

**The model copies the reference image's layout.** If the projection image has 11 small rings, the video will have 11+ small rings with blob critters. Fix the reference image first (5 big rings, one critter mid-leap), then animate. That fix took the squirrels from blobs to real squirrels in one generation.

---

## 9. Technical recipe (`build.py` + `caps.py` + `plan.json`)

**Folder layout** for each Reel:
```
reel_x/
  clips/        generated clips (v720.mp4 …)
  cap/          caption PNGs + emoji PNGs (1f436.png …)
  out/          final mp4s, CAPTION.txt, check sheets
  work/         temp segments
  build.py      cut → grade → concat → captions → music mix
  caps.py       renders caption PNGs (edit the C = [...] list)
  plan.json     the edit decision list
```

**plan.json**
```json
{"song":"sleighmc","drop_at":4.83,"total":14.0,
 "amb_gain":1.0,"song_gain":0.45,"music_gap":[0,0],
 "capdir":"cap","out":"out/Santa321_Corgi_PawProjector.mp4",
 "segs":[{"clip":"clips/v720.mp4","in":0.0,"start":0.0,"end":14.0}],
 "caps":[["hook",0,3.8],["cta",12.0,14.0]],
 "duck":[[0.6,1.6,0.18],[2.1,3.1,0.18],[3.6,4.6,0.18],[8.4,9.8,0.25]]}
```

Fields:
- `segs` lists the cuts: `in` is the source time; `start` and `end` are positions in the Reel; `speed` is optional.
- `caps` entries are `[png_name, from, to]`.
- `duck` entries are `[from, to, music_gain]`.
- `music_gap` mutes the music completely over `[from, to]`.
- `drop_at` is the Reel time where the song's drop should land.

**Commands**
```bash
python3 caps.py                    # render caption PNGs into cap/
python3 build.py                   # music version
# NoMusic version
sed -e 's/"song_gain":[0-9.]*/"song_gain":0/' -e 's#\("out":"[^"]*\)\.mp4"#\1_NoMusic.mp4"#' \
    -e 's/"duck":\[.*\]\]/"duck":[]/' plan.json > plan_m.json
cp plan.json plan_main.json && cp plan_m.json plan.json && python3 build.py && cp plan_main.json plan.json
```

**Finding cut points and checking the result**
```bash
# shot changes
ffmpeg -i clip.mp4 -vf "select='gt(scene,0.15)',showinfo" -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'
# lights-off moment (brightness per frame)
ffmpeg -i clip.mp4 -vf "fps=8,signalstats,metadata=mode=print:key=lavfi.signalstats.YAVG:file=-" -f null -
# contact sheet
ffmpeg -i clip.mp4 -vf "fps=2,scale=200:-1,tile=7x4" -frames:v 1 sheet.jpg
# frozen frames + loudness
ffmpeg -i out.mp4 -vf freezedetect=n=0.003:d=0.5 -af ebur128 -f null - 2>&1 | grep -E "freeze_start|^    I:"
```

**Other tools**, in `edits/tools/`:
- `join321_1080.sh` joins a Genjutsu 3-2-1 opening (removing the dead pause from 2.35–3.25 s) to a Seedance middle.
- `finish321_card.sh` adds the hook, an end card, music and a voice-over to a finished 1080p 3-2-1.

---

## 10. What works and what flops (results log)

**Works**
- 3-2-1 blanket tease with a spoken countdown and the reveal on the drop.
- Mystery-object openers ("The tree in our living room moved").
- "Wait for [grandma's / her] reaction."
- Family or Santa reactions.
- Fresh footage every time.

**Flops** (100–200 views)
- Gift bag or box openers and product-first openers.
- Statement or irony hooks ("Grandpa said NO").
- Outdoor or window starts.
- A straight repost of the winner.
- Re-cut, already-posted footage.
- Hourly posting.
- Engagement-bait hooks.

---

## Appendix: build.py (current version)

```python
"""Paw Projector 3-2-1 unboxing Reel. usage: python3 build.py [song_key]
Segments: (clip, in, out_reel_start, out_reel_end). Captions: (png, start, end)."""
import json, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SONGS = {"mambo": ("/home/user/aureveile/edits/Reels/songs/Mambo_No_5.mp3", 55.12),
         "alliwant": ("/home/user/aureveile/edits/Reels/songs/All_I_Want_for_Christmas_Is_You.mp3", 49.95),
         "sleigh": ("/home/user/aureveile/edits/Reels/songs/Sleigh_Ride_1.mp3", 13.5),
         "sleighmc": ("/home/user/aureveile/edits/Reels/songs/Sleigh_Ride.mp3", 19.5)}
P = json.load(open("plan.json"))
song_key = sys.argv[1] if len(sys.argv) > 1 else P.get("song", "mambo")
song, drop = SONGS[song_key]
DROP_AT = P["drop_at"]; T = P["total"]
# beat-snap the drop
beats = json.load(open(os.path.splitext(song)[0] + ".beats.json"))["beats"]
drop = min(beats, key=lambda b: abs(b - drop))
ss = drop - DROP_AT
def sh(c): subprocess.run(c, check=True)
parts = []
for i, s in enumerate(P["segs"]):
    out = f"work/v{i}.mp4"; os.makedirs("work", exist_ok=True)
    dur = s["end"] - s["start"]; spd = s.get("speed", 1.0)
    vf = f"setpts=(PTS-STARTPTS)/{spd},fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02,format=yuv420p"
    af = f"atempo={spd}" if spd != 1.0 else "anull"
    sh(["ffmpeg","-nostdin","-v","error","-y","-ss",str(s["in"]),"-i",s["clip"],"-t",str(dur*spd),"-vf",vf,"-af",af+",aresample=48000","-t",str(dur),
        "-c:v","libx264","-crf","16","-preset","medium","-c:a","pcm_s16le","-ac","2",out.replace(".mp4",".mov")])
    parts.append(out.replace(".mp4",".mov"))
open("work/list.txt","w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
sh(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i","work/list.txt","-c","copy","work/joined.mov"])
# captions overlay
inputs = ["-i","work/joined.mov"]; fc = []; last = "0:v"
for k, (png, a, b) in enumerate(P["caps"]):
    inputs += ["-i", f"{P.get('capdir','cap')}/{png}.png"]
    fc.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a},{b})'[o{k}]"); last = f"o{k}"
n = len(P["caps"]) + 1
inputs += ["-ss", f"{ss:.3f}", "-t", str(T + 0.5), "-i", song]
# audio: clip ambience (natural sound) under the song; music dips at the steal
mute_a, mute_b = P["music_gap"]
fc.append(f"[0:a]volume={P['amb_gain']}[amb]")
expr = str(P['song_gain'])
for a_, b_, g_ in P.get("duck", []): expr = f"if(between(t,{a_},{b_}),{g_},{expr})"
expr = f"if(between(t,{mute_a},{mute_b}),0,{expr})" if mute_b > mute_a else expr
fc.append(f"[{n}:a]volume='{expr}':eval=frame,afade=t=out:st={T-0.6}:d=0.6[mus]")
vo = P.get("vo", [])
for j, (src, a, b_, at) in enumerate(vo):
    inputs += ["-i", src]
    fc.append(f"[{n+1+j}:a]atrim={a}:{b_},asetpts=PTS-STARTPTS,volume={P.get('vo_gain',1.5)},adelay={int(at*1000)}|{int(at*1000)}[w{j}]")
fc.append(f"[amb][mus]{''.join(f'[w{j}]' for j in range(len(vo)))}amix=inputs={2+len(vo)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{T}[aout]")
out = P["out"]
sh(["ffmpeg","-nostdin","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[{last}]","-map","[aout]","-t",str(T),
    "-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out])
print("built", out, "song", song_key, "start", round(ss, 2))
```
