#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint.

One original picture, drawn entirely with Pillow primitives:
a very focused Shiba Inu barista pouring a heart into a ceramic cup.
No downloaded or embedded imagery -- every shape is authored code.
Writes /output/entry.png at 1024x1024 (supersampled 2x, then reduced).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersample factor for smooth edges
W = H = 1024
img = Image.new("RGB", (W * SS, H * SS), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")

# Palette -----------------------------------------------------------------
INK = (74, 42, 28)          # warm outline brown
CREAM = (255, 246, 226)
PAPER = (250, 231, 199)
WALL = (247, 214, 170)
WALL_D = (238, 192, 138)
WOOD = (154, 96, 58)
WOOD_D = (116, 68, 40)
WOOD_L = (188, 128, 80)
ORANGE = (222, 133, 55)     # shiba coat
ORANGE_D = (193, 103, 38)
ORANGE_L = (240, 165, 84)
MUZZLE = (255, 240, 214)
PINK = (244, 150, 140)
TEAL = (38, 110, 104)       # apron
TEAL_D = (27, 84, 80)
TEAL_L = (74, 150, 140)
RED = (196, 62, 52)         # neckerchief
GOLD = (238, 178, 72)
STEEL = (198, 206, 212)
STEEL_D = (140, 152, 160)
STEEL_L = (238, 244, 247)
COFFEE = (146, 90, 48)
COFFEE_D = (110, 64, 34)
MILK = (255, 248, 232)
GREEN = (72, 122, 78)
BOARD = (52, 74, 66)


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(seq):
    return [(s(x), s(y)) for x, y in seq]


def E(x0, y0, x1, y1, fill, outline=None, width=4):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=s(width) if outline else 1)


def R(x0, y0, x1, y1, fill, outline=None, width=4, radius=0):
    if radius:
        d.rounded_rectangle(box(x0, y0, x1, y1), radius=s(radius), fill=fill,
                            outline=outline, width=s(width) if outline else 1)
    else:
        d.rectangle(box(x0, y0, x1, y1), fill=fill,
                    outline=outline, width=s(width) if outline else 1)


def P(seq, fill, outline=None, width=4):
    d.polygon(pts(seq), fill=fill)
    if outline:
        d.line(pts(seq + [seq[0]]), fill=outline, width=s(width), joint="curve")


def L(seq, fill, width=5):
    d.line(pts(seq), fill=fill, width=s(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width=5):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=s(width))


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, s(size))
    try:
        return ImageFont.load_default(size=s(size))
    except TypeError:
        return ImageFont.load_default()


def text(x, y, msg, size, fill, anchor="mm", bold=True):
    d.text((s(x), s(y)), msg, font=font(size, bold), fill=fill, anchor=anchor)


def heart(cx, cy, r, fill, outline=None, width=3):
    """A plump heart from two circles and a tapered body."""
    E(cx - r, cy - r * 0.85, cx, cy + r * 0.15, fill)
    E(cx, cy - r * 0.85, cx + r, cy + r * 0.15, fill)
    P([(cx - r * 0.98, cy - r * 0.25), (cx + r * 0.98, cy - r * 0.25),
       (cx, cy + r * 1.15)], fill)
    if outline:
        arc(cx - r, cy - r * 0.85, cx, cy + r * 0.15, 90, 330, outline, width)
        arc(cx, cy - r * 0.85, cx + r, cy + r * 0.15, 210, 90, outline, width)
        L([(cx - r * 0.95, cy - r * 0.1), (cx, cy + r * 1.12),
           (cx + r * 0.95, cy - r * 0.1)], outline, width)


def bean(cx, cy, r, ang=0.6):
    E(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72, (122, 74, 42), INK, 3)
    L([(cx - r * math.cos(ang), cy - r * math.sin(ang)),
       (cx, cy + r * 0.15),
       (cx + r * math.cos(ang), cy + r * math.sin(ang))], (84, 48, 28), 4)


def sparkle(cx, cy, r, fill=GOLD):
    P([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
       (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
       (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
       (cx - r * 0.28, cy - r * 0.28)], fill)


def steam(cx, cy, h=90, col=(255, 255, 255, 190)):
    seq = [(cx + 16 * math.sin(t / 22.0), cy - t) for t in range(0, h, 6)]
    L(seq, col, 9)


# Cafe backdrop -----------------------------------------------------------
def backdrop():
    for i in range(64):                      # soft vertical wall gradient
        t = i / 63
        col = tuple(int(WALL[j] + (WALL_D[j] - WALL[j]) * t) for j in range(3))
        R(0, i * 12, W, i * 12 + 13, col)
    # wainscot line + floor of the counter zone
    R(0, 700, W, 716, WOOD_L)
    # arched window, left, with morning sky and a tiny skyline
    R(52, 120, 300, 560, (190, 224, 232), INK, 6, radius=110)
    E(92, 168, 168, 244, (255, 214, 110))
    for bx, bh in [(76, 90), (128, 130), (188, 76), (232, 116)]:
        R(bx, 548 - bh, bx + 42, 548, (150, 176, 188))
    L([(176, 126), (176, 556)], INK, 6)
    L([(58, 340), (294, 340)], INK, 6)
    R(52, 120, 300, 560, None, INK, 6, radius=110)
    # hanging lamps
    for lx in (640, 862):
        L([(lx, 0), (lx, 92)], INK, 5)
        P([(lx - 52, 150), (lx + 52, 150), (lx + 24, 92), (lx - 24, 92)],
          TEAL_D, INK, 5)
        E(lx - 20, 140, lx + 20, 176, (255, 222, 130), INK, 4)
        E(lx - 78, 128, lx + 78, 220, (255, 226, 140, 46))
    # menu board, top right
    R(742, 196, 978, 430, BOARD, WOOD_D, 10, radius=16)
    text(860, 238, "SHIBA CAFÉ", 34, CREAM)
    L([(782, 268), (938, 268)], GOLD, 4)
    text(860, 302, "latte art", 30, (255, 226, 170), bold=False)
    text(860, 342, "puppuccino", 27, (214, 232, 220), bold=False)
    text(860, 380, "today:  HEART", 25, GOLD)
    heart(792, 302, 13, PINK)
    # bunting across the top-left
    cols = [RED, GOLD, TEAL_L, PINK, ORANGE_L]
    for i in range(7):
        bx = 330 + i * 58
        by = 44 + int(20 * math.sin(i / 6 * math.pi))
        P([(bx, by), (bx + 44, by + 6), (bx + 22, by + 48)], cols[i % 5], INK, 3)
    L([(322, 40), (742, 66)], INK, 4)
    # shelf with cups and jars behind the counter, right
    R(700, 470, 986, 488, WOOD, INK, 4)
    for jx, jc in [(724, RED), (776, GOLD), (828, TEAL_L)]:
        R(jx, 414, jx + 40, 470, CREAM, INK, 4, radius=8)
        R(jx, 438, jx + 40, 470, jc)
        R(jx - 3, 404, jx + 43, 418, WOOD_D, INK, 3, radius=6)
    for cx in (902, 946):
        R(cx, 428, cx + 34, 462, CREAM, INK, 4, radius=7)
        arc(cx + 28, 434, cx + 50, 458, -70, 70, INK, 4)


# The barista -------------------------------------------------------------
def shiba():
    # (tail stays tucked behind the counter -- this is a serious workplace)
    # torso: cream shirt, then the teal apron over it
    P([(250, 1010), (268, 640), (340, 552), (560, 552), (636, 640),
       (652, 1010)], CREAM, INK, 6)
    P([(318, 1010), (330, 668), (396, 596), (520, 596), (584, 668),
       (594, 1010)], TEAL, INK, 6)
    P([(396, 596), (520, 596), (500, 700), (416, 700)], TEAL_L)
    L([(330, 668), (584, 668)], TEAL_D, 6)                 # apron waist seam
    R(404, 800, 512, 910, TEAL_D, INK, 5, radius=14)       # pocket
    bean(458, 852, 26)
    L([(396, 596), (352, 520)], TEAL_D, 16)                # straps
    L([(520, 596), (566, 520)], TEAL_D, 16)
    # name tag
    R(496, 716, 592, 758, CREAM, INK, 4, radius=10)
    text(544, 737, "MISO", 26, TEAL_D)
    # neckerchief knot
    P([(396, 548), (522, 548), (459, 640)], RED, INK, 5)
    E(432, 540, 486, 594, RED, INK, 5)
    heart(459, 566, 11, CREAM)
    # left arm resting on the counter (viewer left)
    P([(286, 640), (196, 800), (178, 902), (292, 902), (330, 760)],
      ORANGE, INK, 6)
    E(168, 868, 300, 946, ORANGE, INK, 6)                  # paw
    for fx in (206, 240, 272):
        L([(fx, 884), (fx - 4, 920)], ORANGE_D, 5)
    # ears (behind head) with pink inners
    P([(268, 300), (300, 108), (428, 218)], ORANGE, INK, 7)
    P([(592, 300), (566, 108), (440, 218)], ORANGE, INK, 7)
    P([(302, 272), (322, 160), (396, 224)], PINK)
    P([(560, 272), (544, 160), (472, 224)], PINK)
    # head
    E(238, 176, 626, 580, ORANGE, INK, 7)
    E(238, 176, 626, 420, ORANGE_L)                        # lit crown
    E(238, 176, 626, 580, None, INK, 7)
    # cream cheeks / muzzle mask
    E(292, 360, 576, 584, MUZZLE)
    E(238, 330, 400, 520, MUZZLE)
    E(466, 330, 626, 520, MUZZLE)
    E(238, 176, 626, 580, None, INK, 7)
    # barista cap, tilted with professional seriousness
    P([(300, 238), (330, 142), (540, 132), (576, 228), (438, 262)],
      TEAL_D, INK, 6)
    P([(330, 142), (540, 132), (528, 178), (344, 186)], TEAL_L)
    E(404, 168, 472, 224, CREAM, INK, 4)
    bean(438, 196, 17)
    # focused brows, angled down toward the pour (to the right)
    L([(322, 318), (398, 344)], INK, 13)
    L([(548, 318), (472, 344)], INK, 13)
    # eyes: narrow, locked downward-right on the cup
    E(330, 352, 402, 402, (255, 255, 255), INK, 5)
    E(470, 352, 542, 402, (255, 255, 255), INK, 5)
    E(356, 362, 398, 404, (46, 28, 20))
    E(496, 362, 538, 404, (46, 28, 20))
    E(366, 366, 380, 380, (255, 255, 255))
    E(506, 366, 520, 380, (255, 255, 255))
    L([(326, 360), (406, 354)], INK, 8)                    # heavy lids
    L([(466, 360), (546, 354)], INK, 8)
    # blush + concentration sweat drop
    E(286, 424, 356, 466, (248, 170, 150, 170))
    E(516, 424, 586, 466, (248, 170, 150, 170))
    P([(612, 300), (640, 356), (584, 356)], (150, 205, 235), INK, 4)
    E(584, 330, 640, 384, (150, 205, 235), INK, 4)
    E(600, 342, 618, 366, (225, 244, 252))
    # nose, mouth, tongue-tip of total concentration
    E(404, 438, 470, 492, (52, 34, 30), INK, 4)
    E(418, 446, 444, 464, (140, 110, 104))
    L([(437, 492), (437, 516)], INK, 6)
    arc(382, 486, 437, 540, 10, 110, INK, 6)
    arc(437, 486, 492, 540, 70, 170, INK, 6)
    P([(452, 522), (492, 522), (486, 566), (458, 566)], PINK, INK, 4)
    L([(472, 528), (472, 556)], (214, 110, 104), 4)


def pour():
    # right arm reaching out to the pitcher
    P([(596, 648), (726, 560), (792, 600), (676, 736), (604, 740)],
      ORANGE, INK, 6)
    # milk pitcher, tilted, spout low over the cup
    P([(700, 556), (852, 516), (836, 676), (716, 700)], STEEL, INK, 6)
    P([(700, 556), (852, 516), (846, 574), (706, 612)], STEEL_L)
    P([(852, 516), (902, 556), (850, 584)], STEEL, INK, 6)  # spout lip
    arc(716, 540, 830, 610, 180, 360, STEEL_D, 7)           # rim shadow
    E(716, 522, 856, 574, MILK, INK, 5)                     # milk surface
    arc(646, 540, 724, 668, 90, 300, STEEL_D, 16)           # handle
    arc(646, 540, 724, 668, 90, 300, INK, 4)
    # paw gripping the handle
    E(648, 556, 736, 640, ORANGE, INK, 6)
    for fy in (580, 604, 626):
        L([(676, fy), (716, fy - 6)], ORANGE_D, 5)
    # the pour: one thin, brave stream of milk
    L([(888, 566), (884, 640), (876, 724)], MILK, 10)
    L([(888, 566), (884, 640), (876, 724)], (232, 214, 188), 3)
    E(862, 716, 892, 738, MILK)
    sparkle(918, 620, 20)
    sparkle(828, 470, 15)
    sparkle(946, 700, 13)


def counter_and_cup():
    # wooden counter across the bottom
    R(0, 884, W, H, WOOD, INK, 6)
    R(0, 884, W, 922, WOOD_L)
    for gy in (946, 982):
        L([(0, gy), (W, gy)], WOOD_D, 4)
    for gx in (150, 420, 700, 920):
        L([(gx, 930), (gx + 60, 930)], WOOD_D, 4)
    # croissant on a plate, left (a colleague's order, waiting)
    E(66, 838, 286, 902, CREAM, INK, 5)
    E(96, 852, 256, 890, (226, 226, 214))
    for cx, r in [(128, 30), (176, 40), (224, 30)]:
        E(cx - r, 838 - r // 2, cx + r, 884, (216, 150, 76), INK, 5)
        arc(cx - r + 8, 846, cx + r - 8, 884, 200, 340, (170, 108, 48), 5)
    # scattered beans + a tiny plant
    bean(340, 946, 20, 0.4)
    bean(396, 966, 17, 1.1)
    bean(700, 958, 18, 0.9)
    P([(66, 700), (142, 700), (132, 776), (76, 776)], RED, INK, 5)
    R(60, 684, 148, 706, (164, 48, 40), INK, 4, radius=6)
    for ang in (-0.9, -0.45, 0.0, 0.45, 0.9):
        ex, ey = 104 + 62 * math.sin(ang), 684 - 74 * math.cos(ang)
        L([(104, 688), (ex, ey)], GREEN, 9)
        E(ex - 17, ey - 17, ex + 17, ey + 17, GREEN, INK, 3)
    # saucer, then the big ceramic cup in the foreground
    E(646, 884, 986, 952, CREAM, INK, 6)
    E(690, 896, 942, 940, (228, 220, 202))
    P([(672, 742), (960, 742), (928, 902), (704, 902)], (250, 252, 250),
      INK, 7)
    P([(672, 742), (960, 742), (952, 800), (680, 800)], TEAL_L)
    arc(928, 764, 1022, 872, -78, 78, INK, 20)              # handle
    arc(928, 764, 1022, 872, -78, 78, (250, 252, 250), 11)
    bean(816, 848, 30)                                      # cup logo
    # latte surface with a cream heart, ripples where the stream lands
    E(664, 706, 968, 782, COFFEE, INK, 7)
    E(688, 716, 944, 772, COFFEE_D)
    E(706, 720, 926, 768, COFFEE)
    heart(810, 734, 34, MILK)
    heart(810, 736, 19, (250, 232, 204))
    arc(838, 718, 918, 754, 300, 120, MILK, 6)              # rosetta wings
    arc(714, 718, 794, 754, 60, 240, MILK, 6)
    for rr in (16, 30, 46):
        arc(876 - rr, 730 - rr // 3, 876 + rr, 730 + rr // 3,
            15, 165, (255, 248, 232, 200), 4)
    steam(760, 690, 96)
    steam(868, 684, 118)
    # little counter sign: the house philosophy
    R(428, 928, 664, 986, BOARD, WOOD_D, 5, radius=10)
    text(546, 957, "NO RUSH. ART.", 24, CREAM)


def main():
    backdrop()
    shiba()
    counter_and_cup()
    pour()          # pitcher + stream land in front of the cup rim
    # gentle vignette to seat the scene
    for i in range(26):
        a = int(70 * (1 - i / 26))
        R(i * 3, i * 3, W - i * 3, H - i * 3, None,
          (90, 52, 30, a), 3, radius=40)
    out = img.resize((W, H), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)
    print("wrote /output/entry.png", out.size,
          os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
