#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium dashboard, teal #2dd4bf accent,
slider hero on the left, KPI cards and condition curves on the right.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TEAL = (45, 212, 191); LIME = (163, 230, 53); ROSE = (251, 113, 133); AMBER = (250, 204, 21)

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()

def slider(d, x, y, w, frac, label, value):
    d.text((x, y), label, font=font(21, True), fill=(204, 251, 241))
    d.text((x + w - 150, y - 8), value, font=font(32, True), fill=TEAL)
    d.rounded_rectangle([x, y + 44, x + w, y + 58], 7, fill=(255, 255, 255, 36))
    d.rounded_rectangle([x, y + 44, x + w * frac, y + 58], 7, fill=TEAL + (255,))
    cx = x + w * frac
    d.ellipse([cx - 17, y + 34, cx + 17, y + 68], fill=(236, 254, 255), outline=TEAL, width=6)

def curve(d, box, start, end, color, t, dip=False):
    x0, y0, x1, y1 = box
    pts = []
    for i in range(31):
        f = i / 30
        cond = start + (end - start) * f
        if dip and f > 0.72:
            cond = 38 + (81 - 38) * ((f - 0.72) / 0.28) ** 0.5 if f > 0.74 else cond
        pts.append((x0 + (x1 - x0) * f, y1 - (y1 - y0) * cond / 100))
    n = max(2, int(len(pts) * (0.25 + 0.75 * t)))
    d.line(pts[:n], fill=color, width=5, joint="curve")
    cx, cy = pts[n - 1]
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=color, outline=(255, 255, 255), width=2)

def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (4, 20, 26)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(4 + int(6 * y / H), 20 + int(14 * y / H), 26 + int(16 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=TEAL + (48,))
    d.ellipse([840, 440, 1380, 920], fill=(34, 211, 238, 40))
    d.rounded_rectangle([48, 34, 520, 90], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((74, 48), "ARA 1074 · Road Lab", font=font(26, True), fill=(236, 254, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28, fill=TEAL if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 50), lab, font=font(20, True), fill=(4, 47, 46) if i == 0 else (204, 251, 241))
    d.text((52, 112), "Drag the sliders, project the road", font=font(32, True), fill=(240, 253, 250))
    # slider hero panel
    d.rounded_rectangle([48, 172, 640, 700], 32, fill=(255, 255, 255, 15), outline=(255, 255, 255, 48), width=2)
    wob = 0.06 * math.sin(t * math.pi * 2)
    slider(d, 88, 216, 512, 0.20 + wob, "TRAFFIC FLOW", "12,000")
    slider(d, 88, 348, 512, 0.30 + 0.10 * t, "MAINTENANCE $/KM/YR", "$45,000")
    slider(d, 88, 480, 512, 0.56, "SPEED LIMIT KM/H", "90")
    d.line([(88, 606), (600, 606)], fill=(255, 255, 255, 60), width=2)
    for i, (lab, val) in enumerate([("LENGTH", "120 km"), ("INITIAL", "78"), ("HORIZON", "15 yr")]):
        x = 88 + i * 178
        d.text((x, 622), lab, font=font(17, True), fill=(153, 246, 228))
        d.text((x, 646), val, font=font(27, True), fill=(255, 255, 255))
    # KPI cards
    cards = [("FINAL COND.", "69.0"), ("TOTAL COST", "$81.0M"), ("TRAVEL TIME", "94.0 min")]
    for i, (lab, val) in enumerate(cards):
        x = 676 + i * 160
        d.rounded_rectangle([x, 172, x + 148, 292], 24, fill=(255, 255, 255, 16), outline=(255, 255, 255, 45))
        d.text((x + 16, 190), lab, font=font(13, True), fill=TEAL)
        d.text((x + 16, 224), val, font=font(25, True), fill=(255, 255, 255))
    # curves panel
    d.rounded_rectangle([676, 316, 1152, 700], 32, fill=(255, 255, 255, 15), outline=(255, 255, 255, 48), width=2)
    d.text((706, 338), "CONDITION CURVES", font=font(19, True), fill=(204, 251, 241))
    box = (716, 396, 1112, 620)
    for c in (0, 50, 100):
        y = box[3] - (box[3] - box[1]) * c / 100
        d.line([(box[0], y), (box[2], y)], fill=(255, 255, 255, 34), width=1)
        d.text((box[0] - 2, y - 24), str(c), font=font(15), fill=(153, 246, 228))
    y = box[3] - (box[3] - box[1]) * 0.35
    for x in range(box[0], box[2], 16):
        d.line([(x, y), (x + 8, y)], fill=ROSE, width=2)
    curve(d, box, 78, 86.6, LIME, t)
    curve(d, box, 78, 69.0, TEAL, t)
    curve(d, box, 78, 40.7, ROSE, t)
    curve(d, box, 78, 81.1, AMBER, t, dip=True)
    for i, (lab, col) in enumerate([("base", TEAL), ("+maint", LIME), ("low", ROSE), ("traffic", AMBER)]):
        x = 706 + i * 112
        d.ellipse([x, 652, x + 14, 666], fill=col)
        d.text((x + 20, 648), lab, font=font(17, True), fill=(220, 252, 245))
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.55).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
