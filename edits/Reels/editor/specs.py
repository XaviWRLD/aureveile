# Reel specs (Reel Editing System, section 7). Times in seconds of the source clip.
# segs: (src, in_point, beats, zoom, (focus_x, focus_y), src_shot_end)
#   zoom: "in" 1.00->1.15, "out" 1.15->1.00, "push" 1.00->1.30, "static"
SONGS = {
    "sleigh": {"path": "songs/Sleigh_Ride_1.mp3", "drop": 13.26},
    "lastxmas": {"path": "songs/Last_Christmas.mp3", "drop": 66.55},
    "bemybaby": {"path": "songs/Be_My_Baby.mp3", "drop": 130.26},
}
CTA = {"lines": ['Comment "DOG" if', "you want one! 🔥"]}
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
