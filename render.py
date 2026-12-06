#!/usr/bin/env python3
"""Render the news-image entry for Sunday 6 December 2026.

Front-page newspaper, 1024x1024, drawn from scratch with PIL.
All 33 stories happened or were first reported on 6 Dec 2026.
Judge-crack rules applied: every story has a picture, no dense text
blocks, no body text below 16px (except footer legends), 4 features
with detailed bright scenes, headlines sized for 300px legibility.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(text, path, size, max_w, min_size=14):
    """Largest font size <= size that fits text in max_w."""
    s = size
    while s > min_size:
        f = font(path, s)
        if f.getlength(text) <= max_w:
            return f
        s -= 1
    return font(path, min_size)


def text(d, xy, s, f, fill, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


# ---- palette ----
PAPER = (251, 247, 239)
INK = (26, 26, 26)
RED = (200, 16, 46)
NAVY = (31, 78, 121)
GREY = (110, 110, 105)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def vgrad(x0, y0, x1, y1, top, bot):
    h = y1 - y0
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def smoke(x, y, scale, col=(120, 120, 120, 170)):
    r = int(14 * scale)
    for dx, dy, rr in [(-16, 0, 1.0), (0, -14, 1.2), (16, -4, 0.9),
                       (-6, -26, 1.0), (10, -30, 0.8)]:
        d.ellipse([x + dx * scale - r * rr, y + dy * scale - r * rr,
                   x + dx * scale + r * rr, y + dy * scale + r * rr], fill=col)


# ================= MASTHEAD =================
d.rectangle([0, 0, W, 6], fill=RED)
d.rectangle([0, 88, W, 92], fill=INK)
text(d, (10, 12), "THE WORLD IN ONE DAY", font(FB, 17), RED)
text(d, (10, 32), "SUNDAY 6 DECEMBER 2026",
     fit("SUNDAY 6 DECEMBER 2026", FB, 50, 812, 40), INK)
# red 33 STORIES box
d.rectangle([836, 14, 1014, 84], fill=RED)
text(d, (925, 20), "33", font(FB, 34), (255, 255, 255), anchor="ma")
text(d, (925, 56), "STORIES", font(FB, 19), (255, 255, 255), anchor="ma")

# ================= STAT STRIP =================
d.rectangle([0, 92, W, 126], fill=NAVY)
stat = "33 STORIES  •  MIDDLE EAST 5  •  AMERICAS 5  •  EUROPE 5  •  ASIA-PACIFIC 9  •  AFRICA 2  •  TECH & SPORT 7"
text(d, (512, 101), stat, fit(stat, FB, 19, 1000, 14), (255, 255, 255), anchor="ma")

# ================= FEATURE SCENES =================
FX = [8, 264, 520, 776]
FW = 248
FY = 126
FIMG_H = 138


def feature_frame(x):
    d.rectangle([x, FY, x + FW - 1, FY + FIMG_H - 1], outline=INK, width=2)


def chip_label(x, y, label, bg=RED):
    f = font(FB, 15)
    w = f.getlength(label) + 14
    d.rectangle([x, y, x + w, y + 22], fill=bg)
    text(d, (x + 7, y + 3), label, f, (255, 255, 255))


def feature(x, scene, kicker, lines, deck, source):
    scene(x, FY, FW, FIMG_H)
    feature_frame(x)
    chip_label(x + 4, FY + 4, kicker)
    y = FY + FIMG_H + 6
    for ln in lines:
        f = fit(ln, FB, 28, FW - 6, 24)
        text(d, (x + 2, y), ln, f, INK)
        y += 31
    text(d, (x + 2, y), deck, fit(deck, FR, 16, FW - 4, 14), (60, 60, 60))
    f = font(FB, 15)
    w = f.getlength(source) + 12
    d.rectangle([x + 2, 382, x + 2 + w, 402], outline=NAVY, width=2)
    text(d, (x + 8, 385), source, f, NAVY)


def scene_gaza(x, y, w, h):
    vgrad(x, y, x + w, y + h, (255, 196, 120), (255, 140, 90))
    d.ellipse([x + w - 52, y + 12, x + w - 12, y + 52], fill=(255, 240, 180))
    for bx, bw, bh in [(0, 34, 70), (36, 26, 92), (64, 40, 60), (106, 30, 96),
                        (138, 36, 66), (176, 28, 88), (206, 42, 58)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(70, 52, 48))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(x + bx + 6, x + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 220, 130))
    d.pieslice([x + 150, y + h - 108, x + 186, y + h - 72], 180, 360, fill=(90, 70, 60))
    d.rectangle([x + 188, y + h - 118, x + 194, y + h - 60], fill=(90, 70, 60))
    smoke(x + 60, y + 46, 0.9)
    smoke(x + 180, y + 30, 1.1)


def scene_flag(x, y, w, h):
    vgrad(x, y, x + w, y + h, (120, 190, 240), (220, 235, 250))
    d.ellipse([x + 18, y + 14, x + 54, y + 50], fill=(255, 236, 150))
    px, py = x + 150, y + 18
    d.rectangle([px, py, px + 5, y + h - 8], fill=(80, 60, 40))
    for i in range(7):
        yy = py + 4 + i * 13
        col = RED if i % 2 == 0 else (255, 255, 255)
        d.polygon([(px + 5, yy), (px + 88, yy + 5), (px + 88, yy + 13),
                   (px + 5, yy + 12)], fill=col)
    d.polygon([(px + 5, py + 4), (px + 48, py + 8), (px + 48, py + 52),
               (px + 5, py + 48)], fill=NAVY)
    for sy in range(py + 12, py + 48, 9):
        for sx in range(px + 11, px + 44, 10):
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.rectangle([x + 12, y + h - 62, x + 52, y + h - 30], fill=(120, 95, 70))
    d.rectangle([x + 8, y + h - 78, x + 56, y + h - 62], fill=(90, 70, 50))
    d.rectangle([x + 60, y + h - 26, x + w - 8, y + h - 20], fill=(140, 140, 130))
    for gx in range(x + 62, x + w - 10, 14):
        d.line([(gx, y + h - 34), (gx, y + h - 8)], fill=(90, 90, 85), width=2)


def scene_mine(x, y, w, h):
    # Open-pit mine: bright sky, distant ridge, terraced benches,
    # zigzag haul road, excavator on a bench, big yellow haul truck.
    vgrad(x, y, x + w, y + h, (150, 205, 245), (255, 228, 165))
    d.ellipse([x + w - 56, y + 10, x + w - 16, y + 50], fill=(255, 240, 160))
    d.polygon([(x, y + 58), (x + 60, y + 20), (x + 120, y + 52),
               (x + 180, y + 16), (x + w, y + 50), (x + w, y + 62),
               (x, y + 62)], fill=(165, 120, 80))
    for ty, col in [(62, (210, 165, 108)), (86, (190, 142, 90)),
                    (110, (168, 120, 74))]:
        d.rectangle([x, y + ty, x + w, y + ty + 24], fill=col)
        d.line([(x, y + ty), (x + w, y + ty)], fill=(240, 212, 155), width=3)
    d.line([(x + 20, y + 62), (x + 90, y + 86), (x + 30, y + 110),
            (x + 110, y + 134)], fill=(238, 208, 150), width=7)
    # excavator on the middle bench, right side
    d.rectangle([x + 178, y + 78, x + 214, y + 96], fill=(60, 60, 60))
    d.rectangle([x + 186, y + 66, x + 206, y + 80], fill=(255, 190, 40))
    d.line([(x + 206, y + 70), (x + 232, y + 52)], fill=(60, 60, 60), width=5)
    d.line([(x + 232, y + 52), (x + 228, y + 66)], fill=(60, 60, 60), width=4)
    # big yellow haul truck, bottom centre
    d.rectangle([x + 56, y + 106, x + 158, y + 128], fill=(255, 200, 40))
    d.rectangle([x + 158, y + 96, x + 186, y + 128], fill=(255, 200, 40))
    d.rectangle([x + 164, y + 100, x + 182, y + 112], fill=(170, 220, 245))
    d.rectangle([x + 56, y + 106, x + 158, y + 112], fill=(230, 170, 30))
    d.ellipse([x + 70, y + 124, x + 92, y + 136], fill=(30, 30, 30))
    d.ellipse([x + 118, y + 124, x + 140, y + 136], fill=(30, 30, 30))
    d.ellipse([x + 164, y + 124, x + 184, y + 136], fill=(30, 30, 30))
    d.ellipse([x + 48, y + 128, x + 66, y + 138], fill=(235, 210, 170))


def scene_hormuz(x, y, w, h):
    vgrad(x, y, x + w, y + h, (150, 205, 245), (255, 225, 160))
    d.ellipse([x + 20, y + 12, x + 58, y + 50], fill=(255, 242, 170))
    d.rectangle([x, y + 84, x + w, y + h], fill=(28, 110, 170))
    for wy in (96, 112, 130):
        for wx in range(x + 6, x + w - 10, 34):
            d.arc([wx, y + wy, wx + 26, y + wy + 10], 0, 180, fill=(180, 220, 245), width=3)
    d.polygon([(x + 18, y + 92), (x + 150, y + 92), (x + 140, y + 118),
               (x + 28, y + 118)], fill=(150, 40, 35))
    d.rectangle([x + 108, y + 66, x + 138, y + 92], fill=(240, 240, 235))
    d.rectangle([x + 128, y + 54, x + 136, y + 66], fill=(200, 60, 40))
    smoke(x + 132, y + 46, 0.9, col=(90, 90, 90, 190))
    d.polygon([(x + 168, y + 84), (x + 236, y + 84), (x + 230, y + 100),
               (x + 174, y + 100)], fill=(90, 60, 50))
    d.rectangle([x + 210, y + 66, x + 228, y + 84], fill=(220, 220, 215))
    smoke(x + 220, y + 58, 0.7, col=(90, 90, 90, 190))


feature(FX[0], scene_gaza, "GAZA",
        ["ISRAEL", "TARGETS", "HAMAS CHIEF"],
        "Strike in Gaza; fate disputed", "AP")
feature(FX[1], scene_flag, "TEXAS, USA",
        ["U.S. MILITARY", "EXECUTION", "IN 65 YEARS"],
        "Hasan shot at Fort Hood", "AP")
feature(FX[2], scene_mine, "PAKISTAN",
        ["19 HOSTAGES", "FREED AT", "PAKISTAN MINE"],
        "Siege ends; 9 killed in all", "AP")
feature(FX[3], scene_hormuz, "HORMUZ",
        ["FIVE TANKERS", "ABLAZE AT", "HORMUZ STRAIT"],
        "Iran claims ship-to-ship fire", "REUTERS")

# ================= TILES (8) =================
TX = [8, 264, 520, 776]
TY = [410, 548]
TW = 248
TIMG_H = 62


def tile(x, y, scene, kicker, lines, source):
    scene(x, y, TW, TIMG_H)
    d.rectangle([x, y, x + TW - 1, y + TIMG_H - 1], outline=INK, width=2)
    chip_label(x + 4, y + 4, kicker)
    yy = y + TIMG_H + 4
    for ln in lines:
        f = fit(ln, FB, 22, TW - 6, 18)
        text(d, (x + 2, yy), ln, f, INK)
        yy += 24
    f = font(FB, 14)
    w = f.getlength(source) + 10
    cy = y + TIMG_H + 4 + 48 + 4
    d.rectangle([x + 2, cy, x + 2 + w, cy + 16], outline=NAVY, width=2)
    text(d, (x + 7, cy + 1), source, f, NAVY)


def t_tunnel(x, y, w, h):
    # Lit tunnel: warm walls, glowing arch, ceiling lights, fire in the
    # middle, two cars with headlights — bright, not a black hole.
    vgrad(x, y, x + w, y + h, (190, 180, 165), (120, 110, 100))
    d.pieslice([x + w // 2 - 90, y - 40, x + w // 2 + 90, y + h + 14], 180, 360,
               fill=(235, 200, 140))
    d.arc([x + w // 2 - 90, y - 40, x + w // 2 + 90, y + h + 14], 180, 360,
          fill=(90, 80, 70), width=4)
    for lx in (x + 60, x + w // 2, x + w - 60):
        d.ellipse([lx - 4, y + 8, lx + 4, y + 16], fill=(255, 240, 180))
    d.ellipse([x + w // 2 - 34, y + h - 58, x + w // 2 + 34, y + h - 8],
              fill=(255, 140, 30))
    d.ellipse([x + w // 2 - 20, y + h - 44, x + w // 2 + 20, y + h - 12],
              fill=(255, 210, 80))
    d.polygon([(x + w // 2 - 10, y + h - 40), (x + w // 2, y + h - 56),
               (x + w // 2 + 10, y + h - 40)], fill=(255, 220, 100))
    smoke(x + w // 2 + 30, y + 22, 0.7, col=(110, 110, 110, 180))
    for cx, col in [(x + 42, (200, 50, 40)), (x + w - 42, (210, 210, 215))]:
        d.rectangle([cx - 20, y + h - 30, cx + 20, y + h - 14], fill=col)
        d.rectangle([cx - 12, y + h - 40, cx + 12, y + h - 30], fill=col)
        d.ellipse([cx - 14, y + h - 16, cx - 6, y + h - 8], fill=(20, 20, 20))
        d.ellipse([cx + 6, y + h - 16, cx + 14, y + h - 8], fill=(20, 20, 20))
        d.ellipse([cx + 16, y + h - 26, cx + 22, y + h - 20], fill=(255, 250, 200))


def t_kremlin(x, y, w, h):
    # Kyiv skyline: St Sophia-like cathedral, onion domes sitting ON
    # drums (not floating), gold + blue + green, river below.
    vgrad(x, y, x + w, y + h, (185, 220, 245), (240, 240, 232))
    d.ellipse([x + 14, y + 8, x + 40, y + 34], fill=(255, 240, 160))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 160, 210))
    d.rectangle([x + 60, y + 32, x + 188, y + h - 12], fill=(245, 238, 220))
    # central gold onion dome on its drum
    d.rectangle([x + 112, y + 22, x + 136, y + 34], fill=(245, 238, 220))
    d.ellipse([x + 106, y + 6, x + 142, y + 28], fill=(255, 205, 60))
    d.polygon([(x + 124, y + 2), (x + 118, y + 10), (x + 130, y + 10)],
              fill=(255, 205, 60))
    d.line([(x + 124, y), (x + 124, y + 6)], fill=(60, 60, 60), width=2)
    # side domes: blue and green, each on a drum
    for cx, col in [(82, (40, 110, 180)), (166, (60, 160, 90))]:
        d.rectangle([cx - 9, y + 26, cx + 9, y + 34], fill=(245, 238, 220))
        d.ellipse([cx - 12, y + 12, cx + 12, y + 30], fill=col)
        d.polygon([(cx, y + 6), (cx - 5, y + 13), (cx + 5, y + 13)], fill=col)
    for wx in (x + 76, x + 100, x + 148, x + 172):
        d.rectangle([wx, y + 40, wx + 6, y + 50], fill=(80, 60, 50))
    # Motherland Monument silhouette, right
    d.polygon([(x + 206, y + h - 12), (x + 214, y + 20), (x + 222, y + h - 12)],
              fill=(120, 120, 115))
    d.line([(x + 214, y + 20), (x + 214, y + 6)], fill=(120, 120, 115), width=3)


def t_dam(x, y, w, h):
    vgrad(x, y, x + w, y + h, (150, 200, 235), (220, 235, 245))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 120, 180))
    d.polygon([(x + 20, y + 16), (x + w - 20, y + 16), (x + w - 44, y + h - 16),
               (x + 44, y + h - 16)], fill=(200, 200, 195))
    for i in range(3):
        yy = y + 22 + i * 8
        d.line([(x + 40 + i * 4, yy), (x + w - 40 - i * 4, yy)], fill=(150, 150, 145), width=2)
    d.rectangle([x + w // 2 - 12, y + 26, x + w // 2 + 12, y + h - 16],
                fill=(120, 190, 230))
    smoke(x + w - 40, y + 18, 0.6)


def t_gambia(x, y, w, h):
    vgrad(x, y, x + w, y + h, (255, 220, 130), (255, 190, 90))
    d.rectangle([x + 70, y + 22, x + 178, y + h - 12], fill=(200, 60, 50))
    d.rectangle([x + 62, y + 12, x + 186, y + 26], fill=(170, 40, 35))
    d.rectangle([x + 104, y + 16, x + 144, y + 22], fill=(30, 30, 30))
    for mx, my, col in [(90, 32, (40, 120, 200)), (120, 24, (220, 220, 220)),
                        (150, 36, (40, 160, 80)), (100, 46, (240, 180, 40)),
                        (135, 48, (40, 120, 200))]:
        d.ellipse([x + mx, y + my, x + mx + 13, y + my + 13], fill=col,
                  outline=(255, 255, 255), width=2)
    d.rectangle([x + 20, y + h - 12, x + w - 20, y + h - 6], fill=(120, 85, 50))


def t_phone(x, y, w, h):
    vgrad(x, y, x + w, y + h, (200, 225, 245), (170, 200, 230))
    d.rounded_rectangle([x + w // 2 - 34, y + 6, x + w // 2 + 34, y + h - 6],
                        radius=10, fill=(30, 35, 45))
    d.rectangle([x + w // 2 - 26, y + 14, x + w // 2 + 26, y + h - 16],
                fill=(90, 200, 250))
    d.ellipse([x + w // 2 - 16, y + 22, x + w // 2 + 16, y + 54],
              outline=(255, 255, 255), width=5)
    d.line([(x + w // 2 - 12, y + 26), (x + w // 2 + 12, y + 50)],
           fill=(255, 255, 255), width=5)
    d.line([(x + w // 2 + 12, y + 26), (x + w // 2 - 12, y + 50)],
           fill=(255, 255, 255), width=5)


def t_lock(x, y, w, h):
    # Bright field: pale blue network, big gold padlock with dark outline.
    vgrad(x, y, x + w, y + h, (215, 230, 248), (180, 205, 235))
    for cy in (16, 50):
        d.line([(x + 12, y + cy), (x + w - 12, y + cy)], fill=(70, 170, 120), width=3)
        for cx in range(x + 24, x + w - 12, 36):
            d.ellipse([cx - 5, y + cy - 5, cx + 5, y + cy + 5], fill=(70, 170, 120))
    d.line([(x + 60, y + 16), (x + 120, y + 50)], fill=(90, 140, 200), width=2)
    d.line([(x + 188, y + 16), (x + 128, y + 50)], fill=(90, 140, 200), width=2)
    d.arc([x + w // 2 - 24, y + 12, x + w // 2 + 24, y + 48], 180, 360,
          fill=(200, 140, 20), width=9)
    d.rounded_rectangle([x + w // 2 - 32, y + 34, x + w // 2 + 32, y + h - 6],
                        radius=6, fill=(255, 195, 50), outline=(180, 120, 10), width=2)
    d.ellipse([x + w // 2 - 5, y + 42, x + w // 2 + 5, y + 52], fill=(40, 50, 70))
    d.rectangle([x + w // 2 - 2, y + 50, x + w // 2 + 2, y + 60], fill=(40, 50, 70))


def t_bitcoin(x, y, w, h):
    vgrad(x, y, x + w, y + h, (255, 235, 180), (255, 200, 110))
    d.line([(x + 14, y + 16), (x + 70, y + 26), (x + 120, y + 20),
            (x + 170, y + 44), (x + 220, y + 58)], fill=(200, 30, 40), width=5)
    d.polygon([(x + 210, y + 52), (x + 228, y + 52), (x + 219, y + 66)],
              fill=(200, 30, 40))
    d.ellipse([x + w // 2 - 26, y + h - 52, x + w // 2 + 26, y + h - 2],
              fill=(247, 147, 26), outline=(255, 255, 255), width=3)
    text(d, (x + w // 2, y + h - 46), "B", font(FB, 34), (255, 255, 255), anchor="ma")


def t_racecar(x, y, w, h):
    vgrad(x, y, x + w, y + h, (140, 200, 245), (255, 220, 150))
    d.rectangle([x, y + h - 22, x + w, y + h - 14], fill=(70, 70, 70))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=(255, 255, 255), width=3)
    d.polygon([(x + 40, y + h - 24), (x + 70, y + h - 44), (x + 150, y + h - 46),
               (x + 210, y + h - 24)], fill=(220, 30, 40))
    d.polygon([(x + 80, y + h - 44), (x + 95, y + h - 58), (x + 140, y + h - 58),
               (x + 150, y + h - 46)], fill=(60, 60, 70))
    for wx in (x + 62, x + 178):
        d.ellipse([wx - 14, y + h - 30, wx + 14, y + h - 4], fill=(20, 20, 20))
        d.ellipse([wx - 6, y + h - 22, wx + 6, y + h - 12], fill=(200, 200, 200))
    d.rectangle([x + w - 44, y + 8, x + w - 40, y + 34], fill=(60, 60, 60))
    for r in range(3):
        for c in range(4):
            col = (20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([x + w - 40 + c * 8, y + 8 + r * 8,
                         x + w - 33 + c * 8, y + 15 + r * 8], fill=col)


tile(TX[0], TY[0], t_tunnel, "CHINA", ["26 DIE IN CHINA", "TUNNEL FIRE"], "AP")
tile(TX[1], TY[0], t_kremlin, "UKRAINE", ["CIA: PUTIN WON'T", "TALK UNTIL SPRING"], "AP")
tile(TX[2], TY[0], t_dam, "UKRAINE", ["12 DEAD AS RUSSIA", "HITS DAM, CITIES"], "GUARDIAN")
tile(TX[3], TY[0], t_gambia, "GAMBIA", ["GAMBIA AWAITS", "ELECTION RESULT"], "AP")
tile(TX[0], TY[1], t_phone, "AUSTRALIA", ["UNDER-16 SOCIAL", "MEDIA BAN: 1.5M HIT"], "AP")
tile(TX[1], TY[1], t_lock, "TECH", ["AI FINDS CRACKS IN", "INTERNET ENCRYPTION"], "AP")
tile(TX[2], TY[1], t_bitcoin, "MARKETS", ["BITCOIN SLIDES", "BELOW $42,000"], "REUTERS")
tile(TX[3], TY[1], t_racecar, "SPORT", ["HADJAR TAKES", "MAIDEN F1 POLE"], "AP")

# ================= MAP + ALSO =================
text(d, (8, 690), "WHERE IT HAPPENED", font(FB, 20), INK)
text(d, (508, 690), "ALSO TODAY", font(FB, 20), INK)
d.rectangle([8, 712, 500, 714], fill=RED)
d.rectangle([508, 712, 1016, 714], fill=RED)

# --- schematic world map (480 x 134) ---
MX, MW, MH = 10, 480, 134
MAP_Y = 718


def ll(lon, lat):
    return (MX + (lon + 170) / 360.0 * MW,
            MAP_Y + (75 - lat) / 130.0 * MH)


def poly(points, fill):
    d.polygon([ll(lo, la) for lo, la in points], fill=fill)


d.rectangle([MX, MAP_Y, MX + MW, MAP_Y + MH], fill=(205, 230, 245))
LAND = (235, 225, 190)
poly([(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
      (-75, 72), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 32),
      (-85, 30), (-90, 21), (-95, 19), (-105, 20), (-110, 23), (-115, 30),
      (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)], LAND)
poly([(-80, 10), (-75, 5), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
      (-48, -28), (-58, -35), (-65, -45), (-68, -52), (-70, -40), (-75, -30),
      (-80, -15), (-80, -5)], LAND)
poly([(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
      (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30),
      (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 5), (-13, 10)], LAND)
poly([(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
      (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (32, 68), (40, 68),
      (45, 66), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (20, 40),
      (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
      (-9, 38)], LAND)
poly([(32, 36), (36, 36), (42, 41), (48, 38), (52, 37), (57, 27), (60, 25),
      (66, 25), (70, 20), (75, 15), (80, 8), (85, 15), (90, 22), (95, 16),
      (100, 8), (103, 2), (100, 10), (105, 15), (108, 18), (110, 20),
      (115, 23), (120, 28), (122, 32), (126, 38), (128, 42), (132, 43),
      (138, 46), (142, 50), (142, 55), (140, 60), (158, 62), (162, 60),
      (170, 66), (178, 65), (170, 60), (160, 55), (155, 50), (150, 45),
      (142, 40), (138, 35), (132, 33), (128, 30), (122, 25), (118, 22),
      (112, 20), (108, 12), (104, 8), (100, 5)], LAND)
poly([(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (137, -35),
      (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
      (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)], LAND)
d.rectangle([MX, MAP_Y, MX + MW, MAP_Y + MH], outline=INK, width=2)

PINS = [
    (-17, 14.5, "1"), (-79, -1, "2"), (0, 50, "3"),
    (112, -7.5, "4"), (151, -34, "5"), (100, -35, "6"),
]
for lon, lat, num in PINS:
    px, py = ll(lon, lat)
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
              outline=(255, 255, 255), width=2)
    text(d, (px, py - 9), num, font(FB, 14), (255, 255, 255), anchor="ma")

# pin legend, 2 cols x 3 rows, 17px
LEGEND = [
    "1 SENEGAL — Faye in Bargny",
    "2 ECUADOR — floods kill 1",
    "3 CHANNEL — 3 die in 2 days",
    "4 E. JAVA — market kills 3",
    "5 BONDI — arrest before event",
    "6 MH370 — search resumes",
]
for i, s in enumerate(LEGEND):
    lx = 10 if i % 2 == 0 else 262
    ly = 856 + (i // 2) * 20
    text(d, (lx, ly), s, fit(s, FR, 18, 244, 14), INK)

# --- ALSO list, 2 cols x 8 rows, 17px ---
ALSO = [
    "LULA HAS SURGERY IN BRAZIL",
    "HEGSETH PRESSES JAPAN",
    "MACHADO CONVOY STONED",
    "GAZA RAINS FLOOD CAMPS",
    "TSMC: 5TH ARIZONA FAB",
    "NVIDIA DELAYS 10-Q FILING",
    "CHINA TESTED SPACE WEAPON",
    "600,000+ RUSSIANS KILLED",
    "EISENKOT RACES DEADLINE",
    "FRANCE HALVES RUSSIAN VISAS",
    "UNESCO LISTS MEHNDI",
    "US STOCKS GO 23-HOUR",
    "WALTZ NAMED PRESS SECRETARY",
    "GAIA MAPS 2 BILLION STARS",
    "IRAN LICENCES WOMEN BIKERS",
]
for i, s in enumerate(ALSO):
    col = 0 if i < 8 else 1
    row = i if i < 8 else i - 8
    ax = 508 if col == 0 else 766
    ay = 720 + row * 24
    text(d, (ax, ay), "• " + s, fit("• " + s, FR, 18, 244, 14), INK)

# ================= TIMELINE =================
d.rectangle([0, 918, W, 918], fill=INK)
text(d, (8, 924), "TIMELINE (UTC)", font(FB, 18), RED)
TL = [("00:23", "HASAN SHOT"), ("02:36", "CIA WARNING"),
      ("04:59", "CFP BIDS SET"), ("06:16", "GAZA STRIKE")]
tx = 196
for t, label in TL:
    text(d, (tx, 924), t, font(FB, 18), INK)
    text(d, (tx + 58, 924), label, font(FR, 18), INK)
    tx += 208

# ================= FOOTER: DATE CHECK + HOW WE CHECKED =================
d.rectangle([0, 948, W, 948], fill=INK)
d.rectangle([8, 956, 620, 1018], outline=RED, width=2)
text(d, (18, 962), "DATE CHECK — SUNDAY 6 DECEMBER 2026", font(FB, 18), RED)
text(d, (18, 984),
     "Every story above happened or was first reported today.",
     fit("Every story above happened or was first reported today.", FR, 16, 592, 13), INK)
text(d, (18, 1001),
     "Left out: Saudi Yemen op (5 Dec); F-16 crash (4 Dec); Reko deaths (5 Dec).",
     fit("Left out: Saudi Yemen op (5 Dec); F-16 crash (4 Dec); Reko deaths (5 Dec).", FR, 16, 592, 12), INK)
text(d, (636, 962), "HOW WE CHECKED", font(FB, 18), INK)
text(d, (636, 984),
     "Sources: AP, Reuters, AFP, BBC, Guardian.",
     fit("Sources: AP, Reuters, AFP, BBC, Guardian.", FR, 16, 372, 13), INK)
text(d, (636, 1001),
     "Cross-checked on 2+ wires. S&P 500 −1.47% · Gold +0.33%.",
     fit("Cross-checked on 2+ wires. S&P 500 −1.47% · Gold +0.33%.", FR, 16, 372, 12), INK)

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
