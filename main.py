#!/usr/bin/env python3
"""Deterministic wordless cartoon: a proud guard dog helping a raccoon raid snacks."""
import os
from PIL import Image, ImageDraw

W = H = 1024
INK = (43, 32, 28)
img = Image.new("RGB", (W, H), (247, 213, 160))
d = ImageDraw.Draw(img, "RGBA")


def ell(box, fill, width=10):
    d.ellipse(box, fill=fill, outline=INK, width=width)


def rrect(box, rad, fill, width=10):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=INK, width=width)


def poly(pts, fill, width=10):
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=INK, width=width, joint="curve")


def line(pts, fill, width=14):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width // 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        import math
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    poly(pts, fill, 6)


# ---- kitchen background ----
d.rectangle([0, 0, W, 760], fill=(250, 220, 168))
for x in range(0, W, 128):  # wall tiles
    d.line([x, 0, x, 760], fill=(238, 199, 143), width=4)
for y in range(0, 760, 128):
    d.line([0, y, W, y], fill=(238, 199, 143), width=4)
d.rectangle([0, 760, W, H], fill=(176, 106, 58))
for i in range(7):
    d.line([0, 790 + i * 36, W, 790 + i * 36], fill=(146, 82, 42), width=5)
ell([90, 880, 950, 1010], (196, 74, 74), 8)          # rug
ell([170, 905, 870, 985], (222, 110, 96), 6)

# window with moon, top right
rrect([712, 52, 972, 330], 26, (38, 52, 92), 12)
d.line([842, 52, 842, 330], fill=INK, width=10)
d.line([712, 191, 972, 191], fill=INK, width=10)
ell([760, 86, 830, 156], (252, 230, 150), 6)
ell([788, 78, 842, 140], (38, 52, 92), 0)
for sx, sy in [(890, 100), (930, 150), (770, 250), (900, 260), (950, 90)]:
    star(sx, sy, 13, (255, 240, 170))

# cabinets and hanging pans, top left
rrect([36, 48, 430, 216], 18, (94, 150, 140), 10)
d.line([233, 48, 233, 216], fill=INK, width=8)
ell([196, 122, 222, 148], (250, 205, 90), 5)
ell([246, 122, 272, 148], (250, 205, 90), 5)
for px, pr in [(120, 44), (250, 36), (360, 48)]:
    line([(px, 216), (px, 252)], INK, 8)
    ell([px - pr, 250, px + pr, 250 + 2 * pr], (120, 128, 140), 8)
    ell([px - pr + 14, 264, px + pr - 14, 250 + 2 * pr - 14], (168, 176, 190), 5)

# fridge far right edge
rrect([918, 360, 1024, 800], 14, (196, 220, 226), 10)
line([(918, 500), (1024, 500)], INK, 8)

# ---- table ----
for lx in (470, 880):
    rrect([lx, 660, lx + 42, 930], 10, (122, 72, 38), 9)
rrect([420, 612, 980, 676], 18, (160, 94, 48), 11)
d.rectangle([420, 612, 980, 640], fill=(196, 128, 70))
# tablecloth corner the dog is helpfully lifting is added later

# snacks already on the table: cake, tipped cookie jar, sausages, cheese
rrect([452, 548, 612, 614], 12, (255, 240, 245), 9)       # cake base
d.rectangle([452, 548, 612, 580], fill=(244, 130, 170))
for cx in (486, 532, 578):
    ell([cx - 17, 516, cx + 17, 552], (220, 40, 70), 6)
    line([(cx, 520), (cx + 10, 498)], (70, 140, 70), 6)
ell([618, 500, 730, 612], (210, 235, 245, 190), 9)        # cookie jar
rrect([630, 478, 718, 512], 12, (220, 70, 70), 8)
for cx, cy in [(656, 548), (692, 576), (660, 590)]:
    ell([cx - 20, cy - 20, cx + 20, cy + 20], (196, 128, 62), 6)
    for dx, dy in [(-7, -4), (6, 3), (0, 9)]:
        ell([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4], (90, 52, 30), 0)
for i in range(3):                                        # sausage links, front edge clear of raccoon
    x = 856 + i * 40
    ell([x, 572, x + 56, 610], (190, 80, 70), 7)
poly([(452, 612), (452, 556), (540, 612)], (252, 205, 80), 8)  # cheese wedge
for hx, hy, hr in [(478, 592, 10), (505, 600, 7)]:
    ell([hx - hr, hy - hr, hx + hr, hy + hr], (232, 172, 52), 4)

# ---- raccoon on the table (behind sack, in front of window) ----
# striped tail curling up right
line([(858, 560), (930, 520), (952, 430), (918, 356)], (110, 112, 122), 62)
line([(858, 560), (930, 520), (952, 430), (918, 356)], INK, 66)
line([(858, 560), (930, 520), (952, 430), (918, 356)], (128, 130, 142), 52)
for tx, ty in [(938, 478), (946, 412), (928, 362)]:
    line([(tx - 26, ty + 12), (tx + 24, ty - 14)], (62, 64, 76), 26)
ell([716, 430, 896, 640], (128, 130, 142), 11)            # body
ell([762, 500, 856, 628], (196, 198, 206), 7)             # belly
# feet on table
ell([716, 600, 792, 644], (84, 86, 98), 8)
ell([822, 600, 898, 644], (84, 86, 98), 8)
# head
poly([(724, 348), (742, 272), (792, 322)], (110, 112, 122), 9)   # ears
poly([(852, 322), (900, 272), (908, 356)], (110, 112, 122), 9)
poly([(740, 332), (750, 296), (776, 324)], (240, 180, 190), 5)
poly([(864, 324), (888, 296), (892, 338)], (240, 180, 190), 5)
ell([700, 300, 922, 500], (150, 152, 164), 11)
poly([(700, 392), (922, 392), (896, 470), (726, 470)], (58, 60, 72), 8)  # mask band
ell([742, 404, 800, 458], (250, 250, 250), 6)             # eye whites
ell([826, 404, 884, 458], (250, 250, 250), 6)
ell([762, 418, 788, 448], INK, 0)                         # pupils glancing left at dog
ell([842, 418, 868, 448], INK, 0)
ell([770, 422, 780, 434], (255, 255, 255), 0)
ell([850, 422, 860, 434], (255, 255, 255), 0)
ell([764, 448, 858, 522], (232, 232, 238), 8)             # muzzle
ell([792, 458, 832, 490], (40, 36, 40), 6)                # nose
d.arc([776, 478, 850, 528], start=15, end=150, fill=INK, width=8)  # sly grin
# other arm clutching a stolen sausage to its chest
line([(872, 520), (906, 576), (862, 606)], INK, 44)
line([(872, 520), (906, 576), (862, 606)], (128, 130, 142), 34)
ell([818, 548, 892, 592], (190, 80, 70), 7)
ell([842, 580, 896, 626], (84, 86, 98), 7)
# arm reaching down toward the sack the dog holds open
line([(742, 520), (668, 580), (622, 640)], INK, 46)
line([(742, 520), (668, 580), (622, 640)], (128, 130, 142), 36)
ell([592, 614, 652, 670], (84, 86, 98), 8)                # paw dropping a cookie
ell([596, 664, 656, 724], (196, 128, 62), 8)              # falling cookie
for dx, dy in [(-14, -8), (10, 2), (-2, 14)]:
    ell([626 + dx - 6, 694 + dy - 6, 626 + dx + 6, 694 + dy + 6], (90, 52, 30), 0)

# ---- big friendly guard dog, left, chest out with pride ----
# tail wagging
line([(150, 800), (66, 760), (52, 664)], INK, 58)
line([(150, 800), (66, 760), (52, 664)], (222, 164, 96), 44)
# sitting body
ell([96, 470, 500, 940], (232, 176, 104), 12)
ell([196, 590, 420, 920], (252, 228, 186), 8)             # belly
# hind paws
ell([104, 862, 268, 946], (222, 164, 96), 10)
ell([356, 862, 520, 946], (222, 164, 96), 10)
for tx in (160, 205, 412, 457):
    line([(tx, 892), (tx, 928)], INK, 7)
# front leg planted, other paw raised holding the sack open (drawn after sack neck)
line([(210, 700), (196, 880)], INK, 76)
line([(210, 700), (196, 880)], (232, 176, 104), 60)
ell([140, 856, 262, 932], (252, 228, 186), 9)
# collar with star badge
d.arc([150, 452, 470, 640], start=18, end=162, fill=(52, 84, 150), width=44)
star(310, 618, 40, (252, 205, 70))
# head, big and goofy
poly([(150, 300), (104, 520), (206, 560), (238, 360)], (150, 96, 54), 10)   # floppy ears
poly([(448, 330), (512, 540), (414, 574), (380, 380)], (150, 96, 54), 10)
ell([140, 196, 492, 560], (238, 188, 116), 12)
ell([196, 392, 452, 566], (252, 228, 186), 9)             # muzzle
ell([282, 404, 376, 470], (48, 38, 36), 8)                # nose
ell([306, 414, 340, 436], (255, 255, 255), 0)
d.arc([218, 440, 440, 580], start=18, end=162, fill=INK, width=11)  # huge grin
rrect([294, 518, 370, 612], 34, (244, 128, 150), 8)  # rounded tongue lolling out
line([(332, 540), (332, 588)], (214, 92, 120), 6)
# blissfully proud closed happy eyes, raised brows
d.arc([196, 300, 282, 372], start=200, end=340, fill=INK, width=13)
d.arc([362, 300, 448, 372], start=200, end=340, fill=INK, width=13)
d.arc([200, 262, 286, 316], start=205, end=335, fill=(150, 96, 54), width=12)
d.arc([358, 262, 444, 316], start=205, end=335, fill=(150, 96, 54), width=12)
ell([176, 408, 232, 452], (246, 160, 140), 0)             # blush
ell([416, 408, 472, 452], (246, 160, 140), 0)
# guard cap perched proudly
d.pieslice([176, 96, 470, 330], start=180, end=360, fill=(52, 84, 150), outline=INK, width=10)
rrect([296, 196, 496, 242], 22, (36, 60, 112), 9)         # brim
star(322, 168, 34, (252, 205, 70))

# raised paw holding the loot sack open under the raccoon's cookie
line([(430, 660), (540, 706), (596, 742)], INK, 74)
line([(430, 660), (540, 706), (596, 742)], (232, 176, 104), 58)
# loot sack bulging with snacks
poly([(540, 742), (716, 742), (762, 880), (724, 972), (536, 972), (498, 880)],
     (168, 128, 82), 11)
ell([528, 716, 728, 776], (120, 88, 52), 10)             # sack mouth
ell([556, 728, 700, 766], (74, 52, 32), 6)
for cx, cy in [(576, 842), (648, 884), (600, 922)]:
    ell([cx - 30, cy - 30, cx + 30, cy + 30], (196, 128, 62), 7)
    for dx, dy in [(-10, -6), (9, 4), (0, 13)]:
        ell([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6], (90, 52, 30), 0)
poly([(668, 800), (668, 742), (742, 800)], (252, 205, 80), 7)  # cheese poking out
ell([548, 692, 642, 772], (238, 188, 116), 9)             # dog paw gripping sack rim
for tx in (580, 608):
    line([(tx, 714), (tx, 750)], INK, 7)
# cookie drop motion arcs between raccoon paw and sack mouth
for r in (26, 44):
    d.arc([626 - r, 694 - r, 626 + r, 694 + r], start=300, end=60, fill=(150, 96, 54), width=6)
# snack plate on the near table edge, in front of everything, so the raid target reads
ell([428, 576, 586, 634], (240, 248, 252), 8)
for cx, cy in [(472, 592), (516, 580), (548, 598)]:
    ell([cx - 24, cy - 24, cx + 24, cy + 24], (196, 128, 62), 7)
    for dx, dy in [(-8, -5), (8, 3), (0, 11)]:
        ell([cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5], (90, 52, 30), 0)

# crumb trail and sparkle of pride
for cx, cy, r in [(500, 962, 12), (452, 930, 9), (780, 958, 11), (838, 924, 8)]:
    ell([cx - r, cy - r, cx + r, cy + r], (196, 128, 62), 5)
for sx, sy in [(96, 150), (560, 300), (648, 180)]:
    star(sx, sy, 20, (252, 205, 70))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
