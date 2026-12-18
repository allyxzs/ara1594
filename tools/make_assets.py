#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, offline, deterministic).

Rich render faithful to the real UI: same dark glass panel, accent colour,
hero motif and the exact numbers/items of the offline demo.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H = 1200, 675
BG = (7, 11, 20); PANEL = (17, 24, 39); CARD = (255, 255, 255)
INK = (241, 245, 249); MUT = (148, 163, 184); LINE = (255, 255, 255)
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def font(sz, bold=True):
    names = ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf") if bold else ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf")
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        for name in names:
            p = base + name
            if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def canvas(accent):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA"); ac = rgb(accent)
    d.ellipse([-260, -300, 620, 300], fill=ac + (52,))
    d.ellipse([W - 420, H - 260, W + 260, H + 320], fill=ac + (30,))
    d.rounded_rectangle([34, 28, W - 34, H - 28], 30, fill=PANEL + (235,), outline=(255, 255, 255, 48), width=2)
    return im, d, ac
def header(d, ac, n, motif, name, tagline):
    d.rounded_rectangle([64, 52, 64 + 30 + len(motif) * 11 + 92, 94], 21, fill=(255, 255, 255, 20), outline=(255, 255, 255, 60), width=1)
    d.text((84, 62), f"ARA {n} \u00b7 {motif}", fill=INK, font=font(19))
    x = W - 64
    for lab in ("ES", "PT", "EN"):
        x -= 58
        on = lab == "EN"
        d.rounded_rectangle([x, 52, x + 50, 94], 21, fill=ac if on else (255, 255, 255, 22))
        d.text((x + 11, 62), lab, fill=(17, 24, 39) if on else INK, font=font(18))
    d.text((64, 108), name, fill=INK, font=font(42))
    d.text((64, 160), tagline, fill=MUT, font=font(21, False))
def footer(d, ac, n):
    d.text((64, H - 62), f"EN / PT / ES   \u00b7   127.0.0.1:{n}0   \u00b7   local & private   \u00b7   offline demo", fill=ac, font=font(18))
def card(d, box, ac=None, fill=18):
    d.rounded_rectangle(box, 20, fill=(255, 255, 255, fill), outline=(255, 255, 255, 42), width=1)
    if ac: d.rounded_rectangle([box[0], box[1], box[0] + 7, box[3]], 3, fill=ac)
def metric(d, x, y, w, value, label, ac):
    card(d, [x, y, x + w, y + 92])
    d.text((x + 20, y + 12), str(value), fill=ac, font=font(36 if len(str(value)) <= 6 else 25))
    d.text((x + 20, y + 56), label, fill=MUT, font=font(16, False))
def bar(d, x, y, w, frac, ac, h=12):
    d.rounded_rectangle([x, y, x + w, y + h], h // 2, fill=(255, 255, 255, 28))
    if frac > 0: d.rounded_rectangle([x, y, x + max(h, int(w * min(1.0, frac))), y + h], h // 2, fill=ac)
def reveal(frac, n): return max(1, math.ceil(frac * n))
def save(frame):
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame((i + 1) / 12).resize((960, 540)) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=160, loop=0)
    print("assets ok")

ACCENT = "#f59e0b"
# Real demo output: 6 statements, 3 witnesses, 5 signed, 83.3% complete,
# 1 conflict ("gate opened", 45-minute spread).
ITEMS = [("09:10", "Ana Ribeiro", "gate opened", True),
         ("09:55", "Bruno Costa", "gate opened", True),
         ("14:00", "Ana Ribeiro", "document delivered", True),
         ("11:30", "Carla Nunes", "meeting", False),
         ("16:20", "Bruno Costa", "photo taken", True),
         ("10:00", "Carla Nunes", "follow-up call", True)]
DATES = ["Mar 2", "Mar 2", "Mar 3", "Mar 5", "Mar 8", "Mar 12"]
def frame(frac):
    im, d, ac = canvas(ACCENT)
    header(d, ac, 1594, "statement timeline cards", "Witness Statement Organizer",
           "Every statement on one honest timeline.")
    # hero (left): completeness + metrics, accent left border like .hero
    card(d, [64, 210, 452, 452], ac=ac)
    d.text((92, 228), f"{83.3 * frac:.1f}%", fill=ac, font=font(76))
    d.text((92, 318), "statements signed", fill=MUT, font=font(20, False))
    bar(d, 92, 356, 330, 0.833 * frac, ac, 16)
    d.rounded_rectangle([92, 392, 422, 432], 20, fill=(239, 68, 68, 40), outline=(239, 68, 68, 190), width=1)
    d.text((104, 402), "!  1 conflict \u00b7 gate opened \u00b7 45 min spread", fill=(252, 165, 165), font=font(15))
    metric(d, 64, 466, 188, 6, "3 witnesses", ac)
    metric(d, 264, 466, 188, "5/6", "signed", ac)
    # statement timeline cards (right), alternating offsets like the UI board
    x0, spine = 500, 540
    d.line([spine, 222, spine, 592], fill=ac + (160,), width=4)
    for i, ((tm, who, ev, signed), dt) in enumerate(zip(ITEMS, DATES)):
        if i >= reveal(frac, len(ITEMS)): break
        y = 210 + i * 66; x = x0 + 64 + (26 if i % 2 else 0)
        card(d, [x, y, 1136, y + 56], ac=ac if signed else (239, 68, 68))
        d.ellipse([spine - 11, y + 17, spine + 11, y + 39], fill=ac if signed else PANEL, outline=ac, width=3)
        d.text((x + 24, y + 8), f"{dt} {tm}  \u00b7  {ev}", fill=INK, font=font(21))
        d.text((x + 24, y + 33), who, fill=MUT, font=font(16, False))
        lab = "\u2713 signed" if signed else "unsigned"
        d.text((1136 - 24 - d.textlength(lab, font=font(17)), y + 18), lab,
               fill=ac if signed else (252, 165, 165), font=font(17))
    footer(d, ac, 1594)
    return im
if __name__ == "__main__": save(frame)
