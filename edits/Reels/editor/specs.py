# Reel specs (Reel Editing System, section 7). Times in seconds of the source clip.
# segs: (src, in_point, beats, zoom, (focus_x, focus_y), src_shot_end)
#   zoom: "in" 1.00->1.15, "out" 1.15->1.00, "push" 1.00->1.30, "static"
SONGS = {
    "sleigh": {"path": "songs/Sleigh_Ride_1.mp3", "drop": 13.26},
    "lastxmas": {"path": "songs/Last_Christmas.mp3", "drop": 66.55},
    "bemybaby": {"path": "songs/Be_My_Baby.mp3", "drop": 130.26},
}
CTA = {"lines": ['Comment "DOG" if', "you want one! 🔥"]}
# "cta" = number of body segments shown BEFORE the CTA caption starts.
# House rules 10 Dec 2026: no zooms (use "static" everywhere), hook 4–5 s, CTA ~70 %.
# countdown voice: (file, [(word_in, word_out, place_at), ...]) "Three", "two", "one"
PIXIE = ("songs/vo_pixie.wav", [(0.42, 0.95, 0.30), (2.48, 3.02, 1.25), (4.92, 5.55, 2.20)])
ARCHIE = ("songs/vo_archie.wav", [(0.40, 0.98, 0.30), (2.30, 2.92, 1.25), (4.82, 5.40, 2.20)])

SPECS = {
    "R1": {"name": "Tree_DachshundMom", "src": "clips/tree_dachshund.mp4", "hook_end": 4.60, "song": "sleigh",
           "hook_focus": (0.5, 0.62), "voice": PIXIE,
           "texts": [{"lines": ["Every Dachshund Mom", "NEEDS this.. 🌭🎄"]}],
           "segs": [(None, 4.85, 6, "static", (0.5, 0.6), 7.93), (None, 6.80, 3, "static", (0.5, 0.6), 7.93),
                    (None, 8.00, 6, "static", (0.5, 0.55), 10.66), (None, 10.75, 4, "static", (0.5, 0.6), 14.76),
                    (None, 12.30, 7, "static", (0.5, 0.62), 14.76)],
           "cta": 3},
    "R2": {"name": "Grandma_PerfectGift", "src": "clips/grandma_golden.mp4", "hook_end": 4.60, "song": "lastxmas",
           "hook_focus": (0.5, 0.62), "voice": PIXIE,
           "texts": [{"lines": ["The perfect gift for", "Grandma doesn't exi- 🎄"]}],
           "segs": [(None, 4.85, 4, "static", (0.5, 0.6), 7.10), (None, 7.95, 4, "static", (0.5, 0.55), 11.73),
                    (None, 10.20, 2.5, "static", (0.5, 0.5), 11.73), (None, 11.85, 5, "static", (0.5, 0.45), 14.76)],
           "cta": 2},
    "R3": {"name": "Grandpa_GoldenDad", "src": "clips/grandpa_golden.mp4", "hook_end": 4.65, "song": "bemybaby",
           "hook_focus": (0.5, 0.62), "voice": ARCHIE,
           "texts": [{"lines": ["Don't show this to a", "Golden Retriever Dad.. 🥹"]}],
           "segs": [(None, 4.85, 5, "static", (0.5, 0.6), 7.33), (None, 7.45, 4, "static", (0.5, 0.55), 12.23),
                    (None, 9.60, 4, "static", (0.5, 0.5), 12.23), (None, 12.30, 5.5, "static", (0.45, 0.55), 14.76)],
           "cta": 2},
}

# ---------------- myHeatedGloves: 10 re-edits (10 Dec 2026) ----------------
SONGS.update({
    "alliwant": {"path": "songs/All_I_Want_for_Christmas_Is_You.mp3", "drop": 49.95},
    "mambo": {"path": "songs/Mambo_No_5.mp3", "drop": 55.12},
    "sleigh92": {"path": "songs/Sleigh_Ride.mp3", "drop": 14.14},
})
GCTA = {"lines": ['Comment "WARM" if', "you want a pair! 🔥"]}
def cd(voice, t1, t2, t3):  # countdown "Three.. two.. one!" placed at reel times t1, t2, t3
    f, w = voice; return (f, [(a, b, t) for (a, b, _), t in zip(w, (t1, t2, t3))])
S_ = "static"
SPECS.update({
    "G1": {"name": "Gloves_AlwaysCold", "src": "clips/gl_alwayscold.mp4", "hook_end": 4.60, "song": "alliwant",
           "voice": cd(PIXIE, 1.0, 1.95, 2.9), "cta_caption": GCTA,
           "texts": [{"lines": ["Don't show this to a girl", "who's ALWAYS cold.. 🥶"]}],
           "segs": [(None, 5.12, 3.5, S_, (.5, .5), 7.92), (None, 7.95, 2, S_, (.5, .5), 11.88),
                    (None, 9.60, 2, S_, (.5, .5), 11.88), (None, 11.92, 2.5, S_, (.5, .5), 14.03)], "cta": 2},
    "G2": {"name": "Gloves_GrandmaGift", "src": "clips/gl_grandma.mp4", "hook_end": 4.30, "song": "lastxmas",
           "voice": cd(ARCHIE, 0.6, 1.55, 2.5), "cta_caption": GCTA,
           "texts": [{"lines": ["The perfect gift for", "Grandma doesn't exi- 🧤"]}],
           "segs": [(None, 4.35, 4, S_, (.5, .5), 6.54), (None, 6.56, 3, S_, (.5, .5), 8.25),
                    (None, 8.30, 3, S_, (.5, .5), 11.75), (None, 10.00, 3, S_, (.5, .5), 11.75)], "cta": 2},
    "G3": {"name": "Gloves_OutdoorWorker", "src": "clips/gl_worker.mp4", "hook_end": 4.90, "song": "mambo",
           "voice": cd(ARCHIE, 1.2, 2.15, 3.1), "cta_caption": GCTA,
           "texts": [{"lines": ["Don't show this to a guy", "who works outside.. 🥶"]}],
           "segs": [(None, 5.00, 9, S_, (.5, .5), 8.75), (None, 7.95, 2, S_, (.5, .5), 8.75),
                    (None, 11.62, 6, S_, (.5, .5), 14.03), (None, 8.90, 8, S_, (.5, .5), 11.58)], "cta": 2},
    "G4": {"name": "Gloves_HockeyMom_Gift", "src": "clips/gl_hockeymom_b.mp4", "hook_in": 0.60, "hook_end": 5.00, "song": "mambo",
           "voice": cd(PIXIE, 1.6, 2.55, 3.5), "cta_caption": GCTA,
           "texts": [{"lines": ["Every hockey mom", "NEEDS these.. 🏒🥶"]}],
           "segs": [(None, 5.65, 6, S_, (.5, .5), 8.20), (None, 8.25, 4, S_, (.5, .5), 9.62),
                    (None, 9.65, 2, S_, (.5, .5), 10.41), (None, 10.45, 6, S_, (.5, .5), 12.49),
                    (None, 12.55, 5, S_, (.5, .5), 14.03)], "cta": 3},
    "G5": {"name": "Gloves_POV_GiftHer", "src": "clips/gl_pov_gift.mp4", "hook_in": 2.30, "hook_end": 5.00, "song": "alliwant",
           "voice": None, "cta_caption": GCTA,
           "texts": [{"lines": ["The perfect gift for her", "doesn't exi- 🎁🧤"]}],
           "segs": [(None, 7.35, 2, S_, (.5, .5), 8.95), (None, 9.00, 2.5, S_, (.5, .5), 11.03),
                    (None, 11.10, 2, S_, (.5, .5), 15.15), (None, 12.80, 3, S_, (.5, .5), 15.15)], "cta": 2},
    "G6": {"name": "Gloves_POV_ColdHandsFriend", "src": "clips/gl_pov_coldhands.mp4", "hook_in": 2.00, "hook_end": 4.80, "song": "bemybaby",
           "voice": None, "cta_caption": GCTA,
           "texts": [{"lines": ["Don't show this to your", "cold-hands friend.. 🥶"]}],
           "segs": [(None, 6.85, 2.5, S_, (.5, .5), 8.07), (None, 8.10, 2.5, S_, (.5, .5), 9.28),
                    (None, 9.30, 4, S_, (.5, .5), 11.24), (None, 11.27, 2.5, S_, (.5, .5), 12.45),
                    (None, 12.48, 3, S_, (.5, .5), 14.03), (None, 14.05, 2.5, S_, (.5, .5), 15.15)], "cta": 3},
    "G7": {"name": "Gloves_POV_CoffeeWalk", "src": "clips/gl_pov_heatup.mp4", "hook_in": 1.85, "hook_end": 4.60, "song": "bemybaby",
           "voice": None, "cta_caption": GCTA,
           "texts": [{"lines": ["Every coffee-walk girl", "NEEDS these.. ☕🧤"]}],
           "segs": [(None, 7.40, 4.5, S_, (.5, .5), 11.66), (None, 9.50, 4.5, S_, (.5, .5), 11.66),
                    (None, 11.70, 3.5, S_, (.5, .5), 13.45), (None, 13.50, 3.5, S_, (.5, .5), 15.15)], "cta": 2},
    "G8": {"name": "Gloves_ColdGirlfriend", "src": "clips/gl_storecouple.mp4", "hook_end": 4.90, "song": "sleigh92",
           "voice": None, "cta_caption": GCTA,
           "texts": [{"lines": ["Don't show this to your", "cold girlfriend.. 🥶❤️"]}],
           "segs": [(None, 4.95, 1, S_, (.5, .5), 5.78), (None, 5.82, 2, S_, (.5, .5), 8.74),
                    (None, 7.15, 2, S_, (.5, .5), 8.74), (None, 8.80, 2.5, S_, (.5, .5), 12.03),
                    (None, 10.45, 2.5, S_, (.5, .5), 12.03)], "cta": 3},
    "G9": {"name": "Gloves_HorseGirl", "src": "clips/gl_horse.mp4", "hook_end": 4.10, "hook_speed": 0.9, "song": "sleigh92",
           "voice": None, "cta_caption": GCTA,
           "texts": [{"lines": ["Every horse girl", "NEEDS these.. 🐴🧤"]}],
           "segs": [(None, 3.72, 3.5, S_, (.5, .5), 5.87), (None, 5.90, 3.5, S_, (.5, .5), 7.87),
                    (None, 7.90, 4, S_, (.5, .5), 10.03)], "cta": 2},
    "G10": {"name": "Gloves_HockeyMom_Rink", "src": "clips/gl_hockeymom.mp4", "hook_end": 4.50, "song": "lastxmas",
            "voice": None, "cta_caption": GCTA,
            "texts": [{"lines": ["Don't show this to a", "hockey mom.. 🏒🥶"]}],
            "segs": [(None, 5.60, 3, S_, (.5, .5), 7.90), (None, 8.10, 3, S_, (.5, .5), 10.20),
                     (None, 10.30, 3, S_, (.5, .5), 12.10), (None, 12.20, 3, S_, (.5, .5), 14.03)], "cta": 2},
})

# ---------------- HoHoHound Squirrel Chase Ball (12 Dec 2026) ----------------
SPECS.update({
    "S1": {"name": "Squirrel_Husky_EveryHuskyOwner", "src": "clips/sq_husky.mp4", "hook_end": 4.55, "song": "alliwant",
           "voice": cd(PIXIE, 1.2, 2.15, 3.1),
           "texts": [{"lines": ["Every Husky Mom", "NEEDS this.. 🐺🐿️"]}],
           "cap_y": 250, "hook_duck": 0.7,   # user 12 Dec: text higher; song only -30 % under "3-2-1"
           "segs": [(None, 4.75, 3, S_, (.5, .5), 8.0),
                    ("clips/sq_aussie.mp4", 4.0, 1.25, S_, (.5, .5), 5.6),   # user: swap 7-8 s for the hallway clip
                    (None, 8.02, 2.5, S_, (.5, .5), 10.58), (None, 10.62, 3, S_, (.5, .5), 13.05),
                    ("clips/sq_frenchie_shake.mp4", 3.70, 2.5, S_, (.5, .5), 5.95)], "cta": 3},  # last clip: grab + shake
})
