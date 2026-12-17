#!/usr/bin/env python3
"""A friendly robot trying to bake bread — one 1024x1024 image, code-drawn."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                      # render scale
W = 1024 * S
random.seed(17)
img = Image.new("RGB", (W, W), (255, 243, 219))
d = ImageDraw.Draw(img, "RGBA")
INK = (74, 44, 32, 255)
CREAM = (255, 248, 232, 255)
TEAL = (38, 166, 154, 255)
TEAL_D = (24, 116, 108, 255)
CORAL = (244, 114, 82, 255)
GOLD = (240, 178, 64, 255)
BREAD = (222, 144, 62, 255)
BREAD_D = (172, 96, 38, 255)

def sc(v): return int(v * S)
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def rr(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), sc(r), **kw)
def el(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def ln(pts, **kw): d.line([(sc(x), sc(y)) for x, y in pts], **kw)
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)
def font(size, bold=True):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in names:
        try: return ImageFont.truetype(n, sc(size))
        except OSError: pass
    return ImageFont.load_default()

# ---- wall: warm vertical gradient + soft polka dots ----
for y in range(W):
    t = y / W
    c = tuple(int(a + (b - a) * t) for a, b in
              zip((255, 240, 210), (255, 214, 170)))
    d.line([(0, y), (W, y)], fill=c + (255,))
for gx in range(40, 1024, 92):
    for gy in range(36, 760, 92):
        el(gx, gy, gx + 13, gy + 13, fill=(255, 255, 255, 70))

# ---- checkered floor ----
for row in range(4):
    y0 = 812 + row * 53
    for col in range(12):
        if (row + col) % 2 == 0:
            d.rectangle(box(col * 86 - 10, y0, col * 86 + 76, y0 + 53),
                        fill=(214, 120, 84, 255))
        else:
            d.rectangle(box(col * 86 - 10, y0, col * 86 + 76, y0 + 53),
                        fill=(255, 236, 205, 255))
d.rectangle(box(0, 804, 1024, 816), fill=INK)

# ---- arched window, morning sun (left) ----
rr(56, 120, 292, 470, 110, fill=(168, 220, 235, 255), outline=INK, width=sc(9))
el(96, 168, 196, 268, fill=(255, 205, 66, 255), outline=INK, width=sc(6))
for a in range(0, 360, 30):
    x1, y1 = 146 + 66 * math.cos(math.radians(a)), 218 + 66 * math.sin(math.radians(a))
    x2, y2 = 146 + 86 * math.cos(math.radians(a)), 218 + 86 * math.sin(math.radians(a))
    ln([(x1, y1), (x2, y2)], fill=GOLD, width=sc(9))
for cx, cy, cw in [(196, 330, 92), (110, 392, 76)]:
    el(cx, cy, cx + cw, cy + 40, fill=(255, 255, 255, 235))
    el(cx + 18, cy - 20, cx + cw - 8, cy + 26, fill=(255, 255, 255, 235))
ln([(174, 128), (174, 466)], fill=INK, width=sc(7))
ln([(62, 300), (286, 300)], fill=INK, width=sc(7))
rr(44, 462, 304, 492, 12, fill=CORAL, outline=INK, width=sc(6))
# flower pot on sill
poly([(128, 492), (220, 492), (206, 548), (142, 548)], fill=(196, 84, 52, 255), outline=INK)
for fx, fy in [(146, 452), (176, 432), (206, 454)]:
    for a in range(0, 360, 72):
        px, py = fx + 15 * math.cos(math.radians(a)), fy + 15 * math.sin(math.radians(a))
        el(px - 13, py - 13, px + 13, py + 13, fill=(244, 114, 150, 255), outline=INK, width=sc(3))
    el(fx - 9, fy - 9, fx + 9, fy + 9, fill=GOLD, outline=INK, width=sc(3))
    ln([(fx, fy + 12), (174, 496)], fill=(62, 140, 74, 255), width=sc(6))

# ---- shelf with jars (right) ----
for sy in (196, 330):
    rr(742, sy, 986, sy + 20, 8, fill=(150, 92, 54, 255), outline=INK, width=sc(5))
jar_cols = [(244, 114, 82), (240, 178, 64), (120, 190, 120), (150, 170, 235)]
for i, (jx, jy) in enumerate([(762, 112), (832, 100), (902, 116),
                              (766, 248), (840, 236), (908, 252)]):
    c = jar_cols[i % 4] + (255,)
    rr(jx, jy, jx + 56, jy + 84 if jy < 200 else jy + 82, 14,
       fill=(255, 252, 244, 255), outline=INK, width=sc(5))
    rr(jx + 6, jy + 34, jx + 50, jy + 78, 10, fill=c)
    rr(jx + 4, jy - 12, jx + 52, jy + 4, 6, fill=(150, 92, 54, 255), outline=INK, width=sc(4))

# ---- bunting + hanging lamps ----
for i in range(9):
    x = 330 + i * 46
    y = 66 + 26 * math.sin(i / 8 * math.pi)
    poly([(x, y), (x + 40, y + 4), (x + 20, y + 52)],
         fill=jar_cols[i % 4] + (255,), outline=INK)
ln([(322, 62), (520, 96), (724, 62)], fill=INK, width=sc(4))
for lx in (392, 640):
    ln([(lx, 0), (lx, 92)], fill=INK, width=sc(6))
    poly([(lx - 46, 148), (lx + 46, 148), (lx + 20, 92), (lx - 20, 92)],
         fill=CORAL, outline=INK)
    el(lx - 17, 140, lx + 17, 174, fill=(255, 224, 120, 255), outline=INK, width=sc(4))

# ---- big oven behind robot (right-centre) ----
rr(600, 430, 972, 812, 42, fill=(92, 84, 96, 255), outline=INK, width=sc(10))
rr(632, 470, 940, 700, 34, fill=(52, 36, 34, 255), outline=(30, 22, 22, 255), width=sc(8))
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(650, 500, 922, 700), fill=(255, 140, 40, 190))
img.paste(Image.alpha_composite(img.convert("RGBA"),
          glow.filter(ImageFilter.GaussianBlur(sc(28)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
for fx in range(676, 920, 34):                      # flames
    fh = 66 + 30 * math.sin(fx)
    poly([(fx, 692), (fx + 17, 692 - fh), (fx + 34, 692)],
         fill=(255, 150, 44, 255))
    poly([(fx + 8, 692), (fx + 17, 692 - fh * 0.55), (fx + 26, 692)],
         fill=(255, 214, 92, 255))
for bx in (672, 770, 862):                          # loaves inside oven
    el(bx, 586, bx + 82, 640, fill=BREAD, outline=BREAD_D, width=sc(5))
    for k in range(3):
        ln([(bx + 18 + k * 20, 598), (bx + 30 + k * 20, 614)],
           fill=(255, 226, 170, 255), width=sc(6))
for kx in (676, 786, 896):                          # knobs
    el(kx, 724, kx + 52, 776, fill=(210, 204, 220, 255), outline=INK, width=sc(6))
    ln([(kx + 26, 750), (kx + 26, 730)], fill=INK, width=sc(7))

# ---- counter (left) with spare loaves, flour sack, wheat ----
rr(36, 640, 356, 812, 18, fill=(168, 104, 62, 255), outline=INK, width=sc(8))
rr(24, 616, 368, 652, 14, fill=(120, 72, 40, 255), outline=INK, width=sc(7))
for bx, by, bw in [(58, 566, 128), (196, 578, 112)]:
    el(bx, by, bx + bw, by + 58, fill=BREAD, outline=BREAD_D, width=sc(6))
    for k in range(3):
        ln([(bx + 26 + k * 32, by + 14), (bx + 42 + k * 32, by + 34)],
           fill=(255, 226, 170, 255), width=sc(8))
rr(86, 690, 196, 796, 22, fill=CREAM, outline=INK, width=sc(6))   # flour sack
d.text((sc(141), sc(716)), "FLOUR", font=font(27), fill=INK, anchor="ma")
poly([(104, 690), (178, 690), (162, 664), (120, 664)], fill=(255, 255, 255, 255), outline=INK)
for wx in (252, 282, 312):                          # wheat stalks in jar
    ln([(wx, 700), (wx - 8, 596)], fill=(196, 150, 52, 255), width=sc(6))
    for k in range(5):
        gy = 596 + k * 20
        el(wx - 26, gy, wx - 2, gy + 24, fill=GOLD, outline=BREAD_D, width=sc(3))
        el(wx - 6, gy, wx + 18, gy + 24, fill=GOLD, outline=BREAD_D, width=sc(3))
rr(238, 696, 330, 798, 16, fill=TEAL, outline=INK, width=sc(6))

# ================= ROBOT (centre, hero) =================
CX = 512
el(CX - 210, 946, CX + 210, 996, fill=(120, 60, 30, 90))          # shadow
# legs + boots
for lx in (CX - 96, CX + 40):
    rr(lx, 856, lx + 56, 940, 18, fill=TEAL_D, outline=INK, width=sc(7))
    rr(lx - 14, 928, lx + 84, 968, 18, fill=CORAL, outline=INK, width=sc(7))
# body
rr(CX - 168, 540, CX + 168, 880, 92, fill=TEAL, outline=INK, width=sc(11))
rr(CX - 168, 540, CX + 168, 640, 92, fill=(92, 205, 192, 120))
# apron
poly([(CX - 118, 620), (CX + 118, 620), (CX + 140, 862), (CX - 140, 862)],
     fill=CREAM, outline=INK)
ln([(CX - 118, 620), (CX - 66, 548)], fill=INK, width=sc(8))
ln([(CX + 118, 620), (CX + 66, 548)], fill=INK, width=sc(8))
rr(CX - 74, 742, CX + 74, 832, 20, outline=CORAL, width=sc(7))    # pocket
# heart on apron
hx, hy = CX, 802
poly([(hx, hy + 52), (hx - 44, hy + 2), (hx + 44, hy + 2)], fill=CORAL, outline=INK)
el(hx - 46, hy - 30, hx - 2, hy + 14, fill=CORAL, outline=INK, width=sc(5))
el(hx + 2, hy - 30, hx + 46, hy + 14, fill=CORAL, outline=INK, width=sc(5))
d.rectangle(box(hx - 40, hy - 6, hx + 40, hy + 8), fill=CORAL)
# chest gauge + buttons above apron
el(CX - 30, 560, CX + 30, 620, fill=CREAM, outline=INK, width=sc(6))
ln([(CX, 590), (CX + 18, 574)], fill=CORAL, width=sc(7))
# arms reaching forward-down to tray
for side in (-1, 1):
    sx, sy = CX + side * 158, 610
    ex, ey = CX + side * 252, 716
    ln([(sx, sy), (ex, ey)], fill=TEAL_D, width=sc(64))
    ln([(sx, sy), (ex, ey)], fill=TEAL, width=sc(46))
    el(sx - 44, sy - 44, sx + 44, sy + 44, fill=TEAL_D, outline=INK, width=sc(7))
# neck + head
rr(CX - 44, 500, CX + 44, 556, 14, fill=(150, 160, 175, 255), outline=INK, width=sc(7))
rr(CX - 196, 238, CX + 196, 522, 120, fill=(240, 248, 250, 255), outline=INK, width=sc(12))
rr(CX - 196, 238, CX + 196, 330, 120, fill=(255, 255, 255, 130))
# ears / side dials
for side in (-1, 1):
    ex = CX + side * 196
    rr(min(ex, ex + side * 40), 356, max(ex, ex + side * 40), 442, 18,
       fill=CORAL, outline=INK, width=sc(7))
    el(ex + side * 20 - 15, 384, ex + side * 20 + 15, 414,
       fill=GOLD, outline=INK, width=sc(5))
# face screen
rr(CX - 152, 300, CX + 152, 492, 84, fill=(38, 48, 66, 255), outline=INK, width=sc(8))
# happy arc eyes
for side in (-1, 1):
    ex = CX + side * 74
    d.arc(box(ex - 40, 344, ex + 40, 424), 195, 345, fill=(140, 240, 220, 255), width=sc(15))
# rosy cheeks
for side in (-1, 1):
    ex = CX + side * 112
    el(ex - 30, 420, ex + 30, 456, fill=(255, 140, 140, 200))
# open smile
d.pieslice(box(CX - 46, 398, CX + 46, 486), 15, 165, fill=(255, 240, 230, 255), outline=INK, width=sc(5))
d.pieslice(box(CX - 26, 438, CX + 26, 486), 10, 170, fill=(244, 114, 130, 255))
# chef hat
rr(CX - 138, 196, CX + 138, 262, 26, fill=CREAM, outline=INK, width=sc(9))
for hx2, hy2, hr in [(CX - 108, 128, 76), (CX, 92, 92), (CX + 108, 128, 76),
                     (CX - 52, 108, 80), (CX + 52, 108, 80)]:
    el(hx2 - hr, hy2 - hr // 2, hx2 + hr, hy2 + hr, fill=(255, 255, 255, 255),
       outline=INK, width=sc(8))
d.rectangle(box(CX - 150, 150, CX + 150, 212), fill=(255, 255, 255, 255))
rr(CX - 138, 196, CX + 138, 262, 26, fill=CREAM, outline=INK, width=sc(9))
ln([(CX - 90, 228), (CX + 90, 228)], fill=(220, 200, 170, 255), width=sc(6))
# antenna heart peeking beside hat
ln([(CX + 168, 262), (CX + 206, 196)], fill=INK, width=sc(8))
hx, hy = CX + 212, 172
poly([(hx, hy + 34), (hx - 30, hy), (hx + 30, hy)], fill=CORAL, outline=INK)
el(hx - 32, hy - 22, hx - 1, hy + 10, fill=CORAL, outline=INK, width=sc(4))
el(hx + 1, hy - 22, hx + 32, hy + 10, fill=CORAL, outline=INK, width=sc(4))
d.rectangle(box(hx - 27, hy - 4, hx + 27, hy + 6), fill=CORAL)

# ---- tray with the hero loaf, thrust toward viewer ----
rr(CX - 286, 724, CX + 286, 772, 22, fill=(150, 160, 175, 255), outline=INK, width=sc(9))
rr(CX - 286, 724, CX + 286, 746, 22, fill=(205, 214, 226, 255))
# mitts gripping tray ends
for side in (-1, 1):
    mx = CX + side * 268
    el(mx - 52, 682, mx + 52, 778, fill=CORAL, outline=INK, width=sc(8))
    for k in range(3):
        ln([(mx - 30 + k * 30, 700), (mx - 30 + k * 30, 752)],
           fill=(255, 255, 255, 220), width=sc(7))
# hero loaf
el(CX - 178, 584, CX + 178, 744, fill=BREAD, outline=BREAD_D, width=sc(10))
el(CX - 178, 584, CX + 178, 686, fill=(238, 170, 84, 255))
for k in range(4):                                   # scored slashes
    sx = CX - 118 + k * 76
    ln([(sx, 626), (sx + 42, 666)], fill=(255, 232, 186, 255), width=sc(17))
    ln([(sx, 626), (sx + 42, 666)], fill=BREAD_D, width=sc(4))
for _ in range(46):                                  # flour dust on loaf
    fx = CX + random.randint(-152, 152)
    fy = 606 + random.randint(0, 66)
    el(fx, fy, fx + 7, fy + 7, fill=(255, 244, 214, 200))
# croissants flanking loaf
for side in (-1, 1):
    bx = CX + side * 222
    for k, (ox, oy, r) in enumerate([(-34, 26, 30), (0, 8, 38), (34, 26, 30)]):
        el(bx + ox - r, 668 + oy - r, bx + ox + r, 668 + oy + r,
           fill=(232, 158, 70, 255), outline=BREAD_D, width=sc(5))
# steam curls + sparkles
for sx, ph in [(CX - 150, 0), (CX + 150, 4.2)]:
    pts = [(sx + 18 * math.sin(ph + t / 22), 572 - t) for t in range(0, 74, 8)]
    ln(pts, fill=(255, 255, 255, 235), width=sc(12))
for sx, sy in [(300, 540), (724, 520), (352, 300), (688, 300), (262, 700), (778, 700)]:
    poly([(sx, sy - 26), (sx + 8, sy - 8), (sx + 26, sy), (sx + 8, sy + 8),
          (sx, sy + 26), (sx - 8, sy + 8), (sx - 26, sy), (sx - 8, sy - 8)],
         fill=GOLD, outline=INK)

# ---- caption banner ----
rr(172, 950, 852, 1012, 30, fill=INK)
d.text((sc(512), sc(981)), "FRESH BREAD, BAKED WITH LOVE",
       font=font(30), fill=(255, 232, 186, 255), anchor="mm")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png", out.size)
