#!/usr/bin/env python3
"""caption.py "Every Dog Mom" "NEEDS this.. 🐶✨" out.png  ->  1080x1920 transparent PNG (Reel Editing System 4.6)"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("CAPTION_FONT", os.path.join(HERE, "..", "fonts", "Montserrat-SemiBold.ttf"))
CHROME = os.environ.get("CHROME", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
W, H = 1080, 1920
SIZE = float(os.environ.get("CAPTION_PX", 73)); CENTER_Y = float(os.environ.get("CAPTION_Y", 379))
OUTLINE = float(os.environ.get("CAPTION_OUTLINE_K", 2.2)) * SIZE / 67.5  # thin outline (agreed 10 Dec 2026); LINE_H = SIZE * 79.5 / 67.5
PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: "Cap"; src: url("file://%(font)s"); font-weight: 600; }
html,body { margin:0; background: transparent; } canvas { display:block; }
</style></head><body><canvas id="c" width="%(w)d" height="%(h)d"></canvas><script>
(async () => {
  await document.fonts.load('600 %(size)fpx "Cap"');
  const lines = %(lines)s, c = document.getElementById("c"), ctx = c.getContext("2d");
  ctx.font = '600 %(size)fpx "Cap", "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji"';
  ctx.textBaseline = "middle"; ctx.textAlign = "left";
  const lh = %(lh)f, top = %(cy)f - (lines.length * lh) / 2;
  const ys = lines.map((_, i) => top + lh * i + lh / 2);
  const xs = lines.map(t => %(w)d / 2 - ctx.measureText(t).width / 2);
  ctx.strokeStyle = "#191919"; ctx.lineWidth = 2 * %(outline)f; ctx.lineJoin = "round";
  lines.forEach((t, i) => ctx.strokeText(t, xs[i], ys[i]));
  ctx.fillStyle = "#ffffff"; lines.forEach((t, i) => ctx.fillText(t, xs[i], ys[i]));
  document.title = JSON.stringify(lines.map(t => ctx.measureText(t).width));
})();
</script></body></html>"""
def render(lines, out_png):
    with tempfile.TemporaryDirectory() as t:
        html = os.path.join(t, "c.html")
        open(html, "w").write(PAGE % {"font": os.path.abspath(FONT), "w": W, "h": H, "size": SIZE,
              "lines": json.dumps(lines, ensure_ascii=False), "lh": LINE_H, "cy": CENTER_Y, "outline": OUTLINE})
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--default-background-color=00000000",
                        "--virtual-time-budget=3000", "--allow-file-access-from-files",
                        f"--window-size={W},{H}", f"--screenshot={os.path.abspath(out_png)}", "file://" + html],
                       check=True, capture_output=True)
if __name__ == "__main__":
    *lines, out = sys.argv[1:]; render(lines, out)
