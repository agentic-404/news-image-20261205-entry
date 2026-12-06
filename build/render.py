#!/usr/bin/env python3
"""news-image-20261205 r4 — 'The World in One Day', Saturday 5 December 2026.
From-scratch Pillow render. NOT copied from r3: new layout, new geometry,
executed/launched/result heroes (not scheduled), stronger selection,
honest DATE CHECK (incl. two items r3 misdated as Dec 5).
Output: 1024x1024 entry.png, <= 1 MiB.
"""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---------- palette ----------
NAVY   = (16, 26, 51)
NAVY2  = (24, 38, 74)
PAPER  = (247, 242, 231)
INK    = (26, 26, 26)
GRAY   = (90, 90, 90)
LGRAY  = (150, 148, 140)
RED    = (178, 34, 34)
DRED   = (140, 22, 22)
AMBER  = (232, 163, 23)
GOLD   = (212, 160, 23)
TEAL   = (26, 122, 109)
GREEN  = (30, 125, 50)
GREENBG= (27, 94, 32)
BLUE   = (30, 90, 160)
SKY    = (135, 206, 235)
SKY2   = (168, 216, 238)
SEA    = (188, 216, 232)
LAND   = (232, 213, 168)
LANDLN = (184, 155, 98)
CARD   = (255, 255, 255)
CREAM  = (253, 248, 238)
LINE   = (216, 208, 189)
WHITE  = (255, 255, 255)
BLACK  = (0, 0, 0)

FDIR = "/usr/share/fonts/truetype/noto/"
def F(name, size):
    return ImageFont.truetype(FDIR + name, size)

f_black = lambda s: F("NotoSans-Black.ttf", s)
f_xbold = lambda s: F("NotoSans-ExtraBold.ttf", s)
f_bold  = lambda s: F("NotoSans-Bold.ttf", s)
f_med   = lambda s: F("NotoSans-Medium.ttf", s)
f_reg   = lambda s: F("NotoSans-Regular.ttf", s)

# ---------- text helpers ----------
def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = int(font.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def pill(draw, x, y, text, font, bg, fg=WHITE, pad_x=8, pad_y=3):
    w = int(draw.textlength(text, font=font)) + 2 * pad_x
    h = font.size + 2 * pad_y
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    draw.text((x + pad_x, y + pad_y - 1), text, font=font, fill=fg)
    return w

def kicker(draw, x, y, text, font):
    draw.text((x, y), text, font=font, fill=RED)

def badge(draw, cx, cy, n, r=13):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    t = str(n)
    f = f_black(15 if len(t) < 2 else 12)
    tw = draw.textlength(t, font=f)
    draw.text((cx - tw / 2, cy - (8 if len(t) < 2 else 7)), t, font=f, fill=WHITE)

# ---------- world map data (lon, lat) — simplified but recognisable ----------
NA = [(-168,66),(-165,60),(-158,58),(-152,60),(-140,60),(-135,58),(-130,54),
      (-125,49),(-124,42),(-120,34),(-114,29),(-110,24),(-105,20),(-97,16),
      (-94,17),(-90,14),(-86,12),(-83,9),(-80,8),(-79,9),(-81,13),(-84,16),
      (-87,21),(-90,21),(-91,19),(-96,19),(-97,22),(-97,26),(-93,30),(-89,30),
      (-84,30),(-81,25),(-80,32),(-76,35),(-74,40),(-70,42),(-68,45),(-65,44),
      (-60,47),(-55,52),(-60,55),(-65,60),(-68,58),(-72,62),(-78,62),(-85,66),
      (-92,66),(-95,69),(-110,68),(-125,70),(-140,70),(-155,71),(-165,68)]
GREENLAND = [(-45,60),(-40,64),(-32,68),(-22,70),(-20,74),(-25,78),(-35,80),
             (-50,80),(-58,76),(-55,70),(-50,64)]
SA = [(-80,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),
      (-72,-37),(-73,-44),(-70,-50),(-68,-55),(-66,-55),(-68,-50),(-65,-45),
      (-62,-40),(-58,-34),(-52,-32),(-48,-28),(-41,-23),(-39,-17),(-35,-9),
      (-35,-6),(-40,-3),(-44,-2),(-50,0),(-53,4),(-58,6),(-62,9),(-68,11),
      (-72,12),(-77,8)]
AFRICA = [(-6,35),(-10,31),(-15,27),(-17,21),(-17,15),(-15,11),(-12,8),(-8,5),
          (-4,5),(2,6),(6,4),(9,4),(9,-1),(12,-5),(13,-10),(12,-15),(14,-22),
          (16,-28),(19,-34),(26,-34),(32,-29),(35,-24),(40,-16),(40,-10),
          (42,-4),(46,-1),(51,2),(51,10),(48,11),(44,11),(40,15),(38,18),
          (37,22),(34,27),(32,31),(30,31),(25,32),(20,32),(15,32),(11,34),
          (10,37),(5,37),(0,36)]
# Eurasia: mainland outline, Mediterranean/Black/Caspian/Red Sea cut in afterwards.
EURASIA = [(-9,37),(-9,43),(-2,44),(-1,46),(-4,48),(-1,49),(2,51),(4,53),(7,54),
           (8,57),(10,59),(5,60),(5,62),(12,64),(18,69),(25,71),(30,70),(35,68),
           (40,68),(45,68),(50,69),(55,68),(60,69),(65,70),(70,71),(75,72),
           (80,73),(85,74),(90,75),(95,76),(100,77),(105,78),(110,76),(115,73),
           (120,73),(125,72),(130,72),(135,71),(140,72),(145,72),(150,70),
           (155,69),(160,69),(165,66),(170,66),(178,65),(178,62),(170,60),
           (162,58),(158,52),(156,50),(142,52),(141,46),(140,40),(135,35),
           (130,33),(127,35),(126,38),(122,39),(120,35),(122,31),(120,28),
           (118,25),(113,22),(110,20),(108,18),(106,10),(105,9),(103,7),
           (100,8),(98,12),(96,16),(94,17),(92,21),(91,22),(89,22),(86,20),
           (84,19),(80,16),(80,13),(77,8),(76,10),(73,16),(70,20),(68,22),
           (66,25),(61,25),(58,26),(56,27),(54,26),(52,25),(50,26),(48,29),
           (48,30),(44,29),(42,27),(40,25),(39,21),(38,18),(35,15),(32,12),
           (30,13),(28,15),(26,18),(24,20),(22,22),(20,24),(18,26),(16,28),
           (14,29),(12,30),(10,31),(10,33),(11,34),(10,37),(5,37),(0,36),
           (-6,35)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)]
JAPAN = [(130,31),(132,33),(134,34),(136,35),(138,35),(140,36),(141,39),(141,41),
         (142,44),(144,44),(142,42),(140,39)]
AUSTRALIA = [(113,-22),(114,-28),(115,-32),(118,-35),(124,-33),(129,-32),(132,-32),
             (135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),
             (150,-23),(146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),
             (130,-13),(126,-14),(122,-17),(118,-20)]
NZ = [(167,-45),(170,-42),(173,-40),(175,-38),(177,-38),(174,-41),(171,-44),(168,-46)]
MADAGASCAR = [(44,-16),(47,-15),(50,-16),(49,-20),(47,-24),(44,-25),(43,-21)]
BORNEO = [(109,1),(111,3),(113,4),(116,6),(118,2),(117,-1),(115,-3),(112,-3),(110,-2)]
SUMATRA = [(95,5),(98,3),(101,0),(104,-3),(106,-6),(104,-5),(101,-2),(98,2)]
JAVA = [(106,-6),(110,-7),(113,-7),(114,-8),(111,-8),(107,-7)]
NEWGUINEA = [(131,-1),(135,-2),(138,-4),(141,-6),(144,-7),(147,-8),(150,-9),
             (147,-8),(143,-7),(140,-8),(137,-6),(134,-4),(132,-2)]
# Sea cut-ins drawn over the land polygons (lon, lat).
MEDIT = [(-6,36),(0,36),(5,37),(10,37),(11,34),(15,32),(20,32),(25,32),(30,31),
         (33,31),(36,36),(30,36),(27,37),(23,36),(22,38),(19,40),(15,38),
         (12,38),(10,38),(8,39),(6,38),(3,38),(0,38),(-2,37)]
BLACKSEA = [(28,41),(31,41),(33,42),(36,43),(39,43),(41,42),(39,41),(36,41),
            (33,41),(30,41),(28,42)]
CASPIAN = [(47,37),(50,37),(52,38),(53,40),(52,42),(51,44),(50,46),(49,47),
           (48,46),(47,44),(47,40)]
REDSEA = [(32,29),(34,27),(36,24),(38,21),(40,18),(42,15),(43,13),(41,16),
          (39,20),(37,24),(35,27),(33,29)]
HUDSON = [(-78,55),(-80,58),(-82,60),(-85,62),(-88,63),(-92,64),(-94,62),
          (-92,58),(-88,56),(-84,55),(-80,55)]

# ---------- map ----------
def draw_map(draw, x0, y0, w, h, pins):
    """Equirectangular world map, lon -180..180, lat 75..-55."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA)
    # faint grid every 30 lon / 30 lat
    for lon in range(-150, 181, 30):
        gx = x0 + (lon + 180) / 360 * w
        draw.line([(gx, y0), (gx, y0 + h)], fill=(170, 205, 225), width=1)
    for lat in range(-30, 76, 30):
        gy = y0 + (75 - lat) / 130 * h
        draw.line([(x0, gy), (x0 + w, gy)], fill=(170, 205, 225), width=1)

    def proj(lon, lat):
        return (x0 + (lon + 180) / 360 * w, y0 + (75 - lat) / 130 * h)

    def poly(coords, fill=LAND, outline=LANDLN):
        pts = [proj(lo, la) for lo, la in coords]
        draw.polygon(pts, fill=fill, outline=outline)

    for c in (NA, GREENLAND, SA, AFRICA, EURASIA, UK, JAPAN, AUSTRALIA, NZ,
              MADAGASCAR, BORNEO, SUMATRA, JAVA, NEWGUINEA):
        poly(c)
    # sea cut-ins
    for c in (MEDIT, BLACKSEA, CASPIAN, REDSEA, HUDSON):
        pts = [proj(lo, la) for lo, la in c]
        draw.polygon(pts, fill=SEA)
    # pins: (lon, lat, n)
    for lon, lat, n in pins:
        px, py = proj(lon, lat)
        r = 7
        draw.ellipse([px - r - 1, py - r - 1, px + r + 1, py + r + 1], fill=WHITE)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED)
        t = str(n)
        f = f_black(11)
        tw = draw.textlength(t, font=f)
        draw.text((px - tw / 2, py - 7.5), t, font=f, fill=WHITE)

# ---------- hero scenes ----------
def scene_bitcoin(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(12, 14, 38))
    # stars
    for sx, sy in [(18, 22), (60, 12), (120, 28), (180, 14), (240, 30), (290, 18),
                   (40, 60), (150, 52), (210, 66), (270, 50)]:
        draw.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=(200, 200, 220))
    # skyline
    for bx, bw, bh in [(0, 34, 46), (38, 26, 62), (68, 30, 40), (102, 22, 54),
                       (128, 36, 70), (168, 26, 44), (198, 30, 60), (232, 26, 38),
                       (262, 34, 52), (296, 24, 44)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(24, 30, 66))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 5, x + bx + bw - 4, 10):
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(232, 183, 43))
    # big coin
    cx, cy, r = x + 92, y + h - 78, 52
    draw.ellipse([cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4], fill=(146, 104, 10))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 183, 43))
    draw.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
                 outline=(255, 220, 120), width=2)
    bf = f_black(62)
    t = "₿"
    tw = draw.textlength(t, font=bf)
    draw.text((cx - tw / 2, cy - 36), t, font=bf, fill=(146, 104, 10))
    # crash line
    pts = [(x + 150, y + 26), (x + 185, y + 42), (x + 215, y + 34),
           (x + 250, y + 58), (x + 280, y + 52), (x + 312, y + 88)]
    draw.line(pts, fill=(220, 40, 40), width=5, joint="curve")
    # arrow head
    draw.polygon([(x + 312, y + 88), (x + 300, y + 80), (x + 304, y + 96)],
                 fill=(220, 40, 40))
    # labels
    pill(draw, x + 10, y + 10, "$41,541 LOW", f_bold(14), BLACK)
    pill(draw, x + 140, y + 10, "-17%", f_black(15), RED)
    pill(draw, x + w - 118, y + h - 30, "FEAR 9/100", f_bold(13), BLACK)

def scene_forthood(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY2)
    # sun + clouds
    draw.ellipse([x + w - 62, y + 14, x + w - 22, y + 54], fill=(255, 214, 90))
    for cx, cy in [(30, 26), (150, 20), (230, 34)]:
        draw.ellipse([x + cx, y + cy, x + cx + 44, y + cy + 16], fill=WHITE)
        draw.ellipse([x + cx + 10, y + cy - 7, x + cx + 34, y + cy + 8], fill=WHITE)
    # ground
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(110, 160, 90))
    draw.rectangle([x, y + h - 34, x + w, y + h - 30], fill=(90, 130, 70))
    # courthouse block
    draw.rectangle([x + 22, y + 62, x + 198, y + h - 34], fill=(198, 168, 120))
    draw.rectangle([x + 22, y + 62, x + 198, y + 72], fill=(168, 134, 88))
    for wx in range(x + 36, x + 190, 26):
        draw.rectangle([wx, y + 82, wx + 14, y + 104], fill=(70, 60, 44))
        draw.rectangle([wx, y + 112, wx + 14, y + 134], fill=(70, 60, 44))
    # door
    draw.rectangle([x + 100, y + h - 72, x + 122, y + h - 34], fill=(70, 52, 34))
    # clock tower
    draw.rectangle([x + 206, y + 30, x + 252, y + h - 34], fill=(214, 186, 138))
    draw.rectangle([x + 200, y + 22, x + 258, y + 32], fill=(140, 60, 40))
    draw.ellipse([x + 212, y + 42, x + 246, y + 76], fill=WHITE, outline=INK, width=2)
    # hands at 1:17
    draw.line([(x + 229, y + 59), (x + 238, y + 48)], fill=INK, width=3)
    draw.line([(x + 229, y + 59), (x + 233, y + 70)], fill=INK, width=3)
    draw.ellipse([x + 226, y + 56, x + 232, y + 62], fill=INK)
    # US flag
    draw.rectangle([x + 268, y + 44, x + 268 + 3, y + h - 34], fill=(90, 70, 40))
    for i in range(7):
        draw.rectangle([x + 271, y + 44 + i * 6, x + 313, y + 44 + i * 6 + 3],
                       fill=RED if i % 2 == 0 else WHITE)
    draw.rectangle([x + 271, y + 44, x + 288, y + 44 + 21], fill=NAVY)
    for fy in range(y + 48, y + 62, 5):
        for fx in range(x + 273, x + 287, 5):
            draw.ellipse([fx, fy, fx + 2, fy + 2], fill=WHITE)
    # banner + ribbon
    pill(draw, x + 10, y + 10, "1:17 P.M. CT", f_black(15), BLACK)
    pill(draw, x + 10, y + h - 28, "FIRST IN 65 YEARS", f_bold(12), DRED)

def scene_cuba(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 96, y + 12, x + w - 56, y + 52], fill=(255, 214, 90))
    for cx, cy in [(20, 30), (130, 22), (220, 40)]:
        draw.ellipse([x + cx, y + cy, x + cx + 40, y + cy + 14], fill=WHITE)
        draw.ellipse([x + cx + 9, y + cy - 6, x + cx + 31, y + cy + 7], fill=WHITE)
    # sea
    draw.rectangle([x, y + h - 58, x + w, y + h], fill=(38, 130, 170))
    for wy in (y + h - 44, y + h - 26):
        for wx in range(x + 8, x + w - 20, 34):
            draw.arc([wx, wy, wx + 22, wy + 10], 180, 360, fill=(220, 240, 250), width=2)
    # Capitol dome (clean, centred, no overlap with plane)
    draw.rectangle([x + 96, y + h - 118, x + 232, y + h - 58], fill=(240, 236, 224))
    draw.rectangle([x + 96, y + h - 118, x + 232, y + h - 110], fill=(200, 192, 172))
    for cx in range(x + 108, x + 226, 20):
        draw.rectangle([cx, y + h - 104, cx + 10, y + h - 82], fill=(120, 110, 90))
    draw.rectangle([x + 88, y + h - 66, x + 240, y + h - 58], fill=(214, 206, 188))
    # dome
    draw.pieslice([x + 132, y + h - 158, x + 196, y + h - 104], 180, 360,
                  fill=(250, 246, 236), outline=(150, 140, 118), width=2)
    draw.rectangle([x + 160, y + h - 166, x + 168, y + h - 158], fill=(212, 160, 23))
    # small houses left/right
    for hx, hc in [(14, (214, 90, 90)), (52, (90, 160, 110))]:
        draw.rectangle([x + hx, y + h - 92, x + hx + 30, y + h - 58], fill=hc)
        draw.polygon([(x + hx - 3, y + h - 92), (x + hx + 15, y + h - 106),
                      (x + hx + 33, y + h - 92)], fill=(140, 60, 40))
    for hx, hc in [(248, (240, 190, 90)), (286, (120, 140, 200))]:
        draw.rectangle([x + hx, y + h - 92, x + hx + 30, y + h - 58], fill=hc)
        draw.polygon([(x + hx - 3, y + h - 92), (x + hx + 15, y + h - 106),
                      (x + hx + 33, y + h - 92)], fill=(140, 60, 40))
    # plane HIGH in the sky, right side, clear of the dome, leaflets trailing
    px, py = x + 190, y + 58
    draw.polygon([(px, py), (px + 86, py + 11), (px + 80, py + 20), (px + 6, py + 17)],
                 fill=(240, 240, 240), outline=(120, 120, 120))
    draw.polygon([(px + 46, py - 11), (px + 60, py + 11), (px + 48, py + 14)],
                 fill=(200, 200, 200), outline=(120, 120, 120))
    draw.polygon([(px + 10, py + 17), (px + 18, py + 30), (px + 8, py + 28)],
                 fill=(200, 200, 200), outline=(120, 120, 120))
    for lx, ly in [(px + 96, py + 34), (px + 112, py + 50),
                   (px + 90, py + 64), (px + 120, py + 76)]:
        draw.rectangle([lx - 5, ly - 3, lx + 5, ly + 3], fill=WHITE,
                       outline=(150, 150, 150))
    draw.text((px - 8, py - 22), "C-ILYU", font=f_bold(13), fill=INK)
    pill(draw, x + 10, y + 10, "OPERATION MEATSTICK", f_bold(12), (24, 90, 160))

# ---------- medium mini-scenes (h ~ 62) ----------
def m_falcon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 44, 88))
    for sx, sy in [(12, 10), (40, 20), (90, 8), (130, 16), (150, 26)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # rocket
    rx = x + 34
    draw.polygon([(rx, y + 8), (rx + 8, y + 2), (rx + 16, y + 8)], fill=RED)
    draw.rectangle([rx, y + 8, rx + 16, y + 38], fill=WHITE)
    draw.rectangle([rx, y + 20, rx + 16, y + 24], fill=NAVY)
    draw.polygon([(rx - 5, y + 38), (rx, y + 30), (rx, y + 40)], fill=RED)
    draw.polygon([(rx + 21, y + 38), (rx + 16, y + 30), (rx + 16, y + 40)], fill=RED)
    # flame
    draw.polygon([(rx + 3, y + 40), (rx + 13, y + 40), (rx + 8, y + 54)],
                 fill=(255, 170, 40))
    # droneship
    draw.rectangle([x + 78, y + h - 14, x + w - 8, y + h - 6], fill=(90, 90, 90))
    draw.text((x + 84, y + h - 26), "OCISLY", font=f_bold(9), fill=(200, 200, 200))
    pill(draw, x + 6, y + 6, "21ST FLIGHT", f_bold(9), BLACK)

def m_reko(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(222, 190, 140))
    draw.polygon([(x, y + h), (x + 52, y + 8), (x + 104, y + h)], fill=(160, 110, 60))
    draw.polygon([(x + 52, y + 8), (x + 66, y + 22), (x + 40, y + 22)], fill=(250, 244, 230))
    draw.polygon([(x + 104, y + h), (x + 140, y + 26), (x + w, y + h)], fill=(140, 95, 50))
    # mine entrance + headlamps
    draw.rectangle([x + 62, y + h - 26, x + 92, y + h], fill=(40, 28, 18))
    for hx, hy in [(x + 30, y + 44), (x + 118, y + 48), (x + 142, y + 40)]:
        draw.ellipse([hx, hy, hx + 4, hy + 4], fill=(255, 220, 80))
    pill(draw, x + 6, y + 6, "COPPER · GOLD", f_bold(9), BLACK)

def m_saudi(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
    for bx, bw, bh in [(0, 22, 30), (26, 18, 40), (48, 24, 26), (76, 20, 36),
                       (100, 22, 30), (126, 18, 42)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(16, 24, 48))
        for wy in range(y + h - bh + 6, y + h - 4, 10):
            draw.rectangle([x + bx + 5, wy, x + bx + 9, wy + 4], fill=(255, 210, 90))
    # missile streak + interceptor
    draw.line([(x + 10, y + 12), (x + 60, y + 30)], fill=(255, 120, 60), width=3)
    draw.line([(x + w - 12, y + 10), (x + w - 52, y + 32)], fill=(120, 220, 255), width=3)
    draw.ellipse([x + 58, y + 28, x + 64, y + 34], fill=(255, 120, 60))
    draw.ellipse([x + w - 54, y + 30, x + w - 48, y + 36], fill=(120, 220, 255))
    pill(draw, x + 6, y + 6, "3RD NIGHT", f_bold(9), RED)

def m_barca(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 130, 60))
    for i in range(5):
        draw.rectangle([x + i * (w // 5), y, x + (i + 1) * (w // 5), y + h],
                       fill=(28, 140, 66) if i % 2 else (24, 130, 60))
    draw.ellipse([x + w // 2 - 34, y + h // 2 - 22, x + w // 2 + 34, y + h // 2 + 22],
                 outline=WHITE, width=2)
    draw.line([(x + w // 2, y), (x + w // 2, y + h)], fill=WHITE, width=2)
    # ball
    bx, by = x + 34, y + 40
    draw.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=WHITE, outline=INK, width=1)
    draw.polygon([(bx, by - 4), (bx + 4, by), (bx, by + 4), (bx - 4, by)], fill=INK)
    # scoreboard
    pill(draw, x + 6, y + 6, "BAR 4–1 CEL", f_black(11), BLACK)

def m_tianwen(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(8, 10, 28))
    for sx, sy in [(10, 8), (30, 22), (60, 10), (100, 18), (130, 8), (150, 24),
                   (20, 40), (80, 44), (120, 40)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # asteroid (irregular grey rock)
    draw.polygon([(x + 96, y + 22), (x + 116, y + 14), (x + 138, y + 22),
                  (x + 142, y + 40), (x + 128, y + 50), (x + 106, y + 48),
                  (x + 94, y + 36)], fill=(150, 148, 140))
    draw.ellipse([x + 108, y + 26, x + 116, y + 32], fill=(110, 108, 100))
    draw.ellipse([x + 124, y + 34, x + 130, y + 40], fill=(110, 108, 100))
    # probe + sampling arm
    draw.rectangle([x + 18, y + 18, x + 42, y + 34], fill=(220, 220, 220))
    draw.rectangle([x + 10, y + 22, x + 18, y + 30], fill=(60, 120, 200))
    draw.line([(x + 42, y + 26), (x + 92, y + 30)], fill=(220, 220, 220), width=2)
    draw.ellipse([x + 90, y + 28, x + 96, y + 34], fill=GOLD)
    pill(draw, x + 6, y + h - 20, "03:59 UTC", f_bold(9), BLACK)

def m_spicejet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    draw.rectangle([x, y + h - 16, x + w, y + h], fill=(120, 120, 115))
    # grounded plane, side view
    px, py = x + 30, y + 26
    draw.ellipse([px, py, px + 96, py + 16], fill=(200, 30, 30))
    draw.polygon([(px + 88, py + 4), (px + 106, py + 8), (px + 88, py + 12)], fill=(200, 30, 30))
    draw.polygon([(px + 8, py + 8), (px - 8, py + 2), (px - 2, py + 12)], fill=(160, 20, 20))
    draw.rectangle([px + 40, py - 8, px + 52, py + 6], fill=(200, 30, 30))
    draw.rectangle([px + 46, py + 16, px + 50, py + 24], fill=(60, 60, 60))
    draw.rectangle([px + 78, py + 16, px + 82, py + 24], fill=(60, 60, 60))
    for wx in range(px + 14, px + 84, 10):
        draw.rectangle([wx, py + 5, wx + 5, py + 9], fill=WHITE)
    # barrier tape
    draw.rectangle([x, y + 6, x + w, y + 20], fill=AMBER)
    draw.text((x + 8, y + 7), "GROUNDED  DEC 5–10", font=f_black(11), fill=BLACK)

def m_tunisia(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(20, 30, 70))
    draw.ellipse([x + w - 40, y + 8, x + w - 16, y + 32], fill=(240, 230, 190))
    for sx, sy in [(14, 12), (40, 20), (70, 10), (100, 22)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # sea
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(30, 80, 130))
    for wy in (y + h - 22, y + h - 10):
        for wx in range(x + 4, x + w - 14, 26):
            draw.arc([wx, wy, wx + 18, wy + 8], 180, 360, fill=(180, 220, 240), width=2)
    # boat
    draw.polygon([(x + 52, y + h - 38), (x + 108, y + h - 38), (x + 98, y + h - 24),
                  (x + 62, y + h - 24)], fill=(150, 90, 40))
    draw.line([(x + 80, y + h - 38), (x + 80, y + h - 56)], fill=(90, 60, 30), width=2)
    draw.polygon([(x + 80, y + h - 56), (x + 80, y + h - 38), (x + 96, y + h - 38)],
                 fill=(240, 240, 230))
    # life ring
    draw.ellipse([x + 116, y + h - 30, x + 132, y + h - 14], fill=(255, 120, 40))
    draw.ellipse([x + 121, y + h - 25, x + 127, y + h - 19], fill=(30, 80, 130))
    pill(draw, x + 6, y + 6, "23 DEAD", f_black(10), RED)

def m_fiji(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    draw.rectangle([x, y, x + w, y + h], outline=(200, 190, 170), width=1)
    # seismograph paper + jagged line
    pts = [(x + 8, y + 34), (x + 22, y + 34), (x + 30, y + 18), (x + 38, y + 46),
           (x + 46, y + 26), (x + 54, y + 40), (x + 62, y + 12), (x + 70, y + 50),
           (x + 78, y + 30), (x + 88, y + 44), (x + 98, y + 22), (x + 108, y + 38),
           (x + 120, y + 34), (x + 136, y + 34), (x + w - 8, y + 34)]
    draw.line(pts, fill=RED, width=2, joint="curve")
    for gy in (y + 16, y + 34, y + 52):
        draw.line([(x + 6, gy), (x + w - 6, gy)], fill=(220, 210, 190), width=1)
    pill(draw, x + 6, y + 6, "M6.4", f_black(12), BLACK)
    draw.text((x + 8, y + h - 16), "FIJI REGION · DEEP", font=f_bold(9), fill=GRAY)

def m_gaza(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(90, 100, 120))
    # rain
    for rx, ry in [(12, 8), (34, 16), (58, 6), (84, 14), (110, 8), (136, 18),
                   (22, 30), (70, 28), (118, 30)]:
        draw.line([(x + rx, y + ry), (x + rx - 3, y + ry + 8)], fill=(180, 200, 220), width=2)
    # flooded street + tents
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(50, 90, 130))
    for tx, tc in [(14, (220, 200, 160)), (64, (200, 180, 140)), (114, (210, 190, 150))]:
        draw.polygon([(x + tx, y + h - 18), (x + tx + 16, y + h - 36),
                      (x + tx + 32, y + h - 18)], fill=tc)
    pill(draw, x + 6, y + 6, "FLOODING", f_bold(9), (24, 90, 160))

def m_nkorea(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 40, 60))
    for sx, sy in [(12, 10), (46, 16), (90, 8), (130, 14)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(180, 200, 220))
    # sea
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(20, 70, 100))
    for wx in range(x + 6, x + w - 14, 28):
        draw.arc([wx, y + h - 20, wx + 20, y + h - 12], 180, 360,
                 fill=(140, 200, 230), width=2)
    # submarine
    draw.rounded_rectangle([x + 26, y + 22, x + 134, y + 42], radius=10, fill=(60, 70, 80))
    draw.rectangle([x + 66, y + 12, x + 92, y + 24], fill=(60, 70, 80))
    draw.polygon([(x + 134, y + 22), (x + 148, y + 32), (x + 134, y + 42)], fill=(60, 70, 80))
    draw.ellipse([x + 36, y + 29, x + 42, y + 35], fill=(140, 200, 230))
    pill(draw, x + 6, y + 6, "NEARLY DONE", f_bold(9), BLACK)

def m_wong(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(200, 190, 170))
    # court building
    draw.rectangle([x + 34, y + 18, x + w - 34, y + h], fill=(240, 236, 224))
    draw.polygon([(x + 26, y + 18), (x + w // 2, y + 4), (x + w - 26, y + 18)],
                 fill=(150, 60, 50))
    for cx in range(x + 44, x + w - 44, 18):
        draw.rectangle([cx, y + 28, cx + 10, y + h - 8], fill=(180, 170, 150))
    # bars
    for bx in range(x + 8, x + w - 8, 14):
        draw.line([(bx, y + 4), (bx, y + h - 4)], fill=(70, 70, 70), width=3)
    pill(draw, x + 6, y + 6, "10-YEAR TERM", f_bold(9), BLACK)

# ---------- content (all verified 5 Dec 2026; see build report for sources) ----------
REGIONS = ("USA · CUBA · PAKISTAN · SAUDI ARABIA · YEMEN · SPAIN · CHINA · INDIA · "
           "TUNISIA · FIJI · GAZA · N. KOREA · HONG KONG · SYRIA · FRANCE · UK · "
           "LEBANON · JAPAN · RUSSIA · VENEZUELA")

TIMELINE = [
    ("OVERNIGHT", "Bitcoin crashes", "to $41,541"),
    ("MORNING", "Cuba names pilot", "Steven Mylrea"),
    ("1:17 P.M. CT", "Fort Hood executed", "by firing squad"),
    ("21:00 UTC", "Falcon 9 lifts off", "NROL-132"),
    ("TONIGHT", "Barça 4–1 Celta", "Raphinha's 100th"),
]

NUMBERS = [
    ("$41,541", "Bitcoin low"),
    ("-30%", "in 45 hours"),
    ("$3.7B", "bets liquidated"),
    ("510K", "traders wiped out"),
    ("65 yrs", "since last execution"),
    ("30", "hostages at Reko Diq"),
]

HEROES = [
    dict(n=1, scene=scene_bitcoin, kick="WORLD · MARKETS",
         head="Bitcoin crashes to $41,541 overnight",
         body="Bitcoin plunged to $41,541 early Saturday, its lowest since "
              "January 2024, down 17% in a day.",
         why="30% gone in 45 hours.",
         src="BITKAN · COINGLASS · FINNHUB", status="CONFIRMED"),
    dict(n=2, scene=scene_forthood, kick="USA · JUSTICE",
         head="Fort Hood executed at 1:17 p.m. CT",
         body="Nidal Hasan, who killed 13 at Fort Hood in 2009, dies by firing "
              "squad as 55 victims' families watch.",
         why="SCOTUS refused a stay twice.",
         src="USA TODAY · CNN", status="CONFIRMED"),
    dict(n=3, scene=scene_cuba, kick="CUBA · CARIBBEAN",
         head="Cuba names pilot — and his dog",
         body="Steven Mylrea, 37, of Canada, flew over Havana with his dog "
              "Mexicali, dropping freedom leaflets.",
         why="U.S. denies any role.",
         src="AP · REUTERS · WSJ", status="CONFIRMED"),
]

MEDIUMS = [
    # row 1 (6)
    dict(n=4, scene=m_falcon, kick="USA · SPACE",
         head="Falcon 9 launches NROL-132", body="B1088 lands on OCISLY.",
         src="SPACEX · VC STAR", status="CONFIRMED"),
    dict(n=5, scene=m_reko, kick="PAKISTAN · CRISIS",
         head="Reko Diq siege: 8 hostages executed", body="Gunmen storm Barrick mine.",
         src="REUTERS · AP", status="CONFIRMED"),
    dict(n=6, scene=m_saudi, kick="SAUDI ARABIA · CONFLICT",
         head="Saudi coalition strikes back", body="Missile hits Farasan port.",
         src="REUTERS", status="CONFIRMED"),
    dict(n=7, scene=m_barca, kick="SPAIN · SPORT",
         head="Barça 4–1 Celta: Raphinha's 100th", body="8th straight win; 9 clear.",
         src="REUTERS · FLASHSCORE", status="CONFIRMED"),
    dict(n=8, scene=m_tianwen, kick="CHINA · SPACE",
         head="Tianwen-2 samples Kamo'oalewa", body="Samples return Nov 2027.",
         src="XINHUA · CNSA", status="CONFIRMED"),
    dict(n=9, scene=m_spicejet, kick="INDIA · AVIATION",
         head="SpiceJet grounds all flights Dec 5–10", body="$129M UK lease claim.",
         src="PTI · BUSINESSLINE", status="CONFIRMED"),
    # row 2 (5)
    dict(n=10, scene=m_tunisia, kick="TUNISIA · MIGRATION",
         head="Boat sinks off Tunisia: 23 dead", body="15 rescued from the sea.",
         src="AGENCIES", status="REPORTED"),
    dict(n=11, scene=m_fiji, kick="FIJI · DISASTER",
         head="M6.4 quake hits Fiji region", body="No tsunami alert issued.",
         src="USGS", status="REPORTED"),
    dict(n=12, scene=m_gaza, kick="GAZA · CRISIS",
         head="UN alarms over Gaza flooding", body="Winter worsens the crisis.",
         src="UN", status="REPORTED"),
    dict(n=13, scene=m_nkorea, kick="N. KOREA · DEFENCE",
         head="N. Korea nears first nuclear sub", body="Seoul: build nearly done.",
         src="AGENCIES", status="REPORTED"),
    dict(n=14, scene=m_wong, kick="HONG KONG · JUSTICE",
         head="Joshua Wong appeals 10-year term", body="Activist challenges sentence.",
         src="AGENCIES", status="REPORTED"),
]

LINERS = [
    (15, "Huang said 'I don't remember' 138×"),
    (16, "Trump seeks $1.5T defence budget"),
    (17, "MI6 chief warns AI could reshape war"),
    (18, "Mike Waltz named press secretary"),
    (19, "Lagarde tapped to lead World Forum"),
    (20, "John Bolton sentenced to 6 months"),
    (21, "France, UK denounce fake Macron call"),
    (22, "Trump pardons Billie Holiday"),
    (23, "Pakistan offers to host US–Iran talks"),
    (24, "Japan scrambles jets near Senkaku"),
    (25, "ICE agent shoots man in San Antonio"),
    (26, "China jails US researcher Min Zin"),
    (27, "Syria won't pay Assad-era debts"),
    (28, "Kuno cheetah cubs born, total now 66"),
    (29, "Gagan Narang heads Indian Olympic body"),
    (30, "Ladakh polls: 71.85% turnout"),
    (31, "Estonia shuts border with Russia"),
    (32, "Cognition raises $3B at $78B"),
]

DATECHECK = [
    "F-16 down off Oman; pilot rescued · 4 Dec",
    "Fujian tunnel fire kills 26 · 4 Dec",
    "Kyiv mall strike kills 4 · 4 Dec",
    "González returns from exile · 3 Dec",
    "India passes delimitation + women's quota · 3 Dec",
    "US jobs fall 6,000 · 4 Dec",
]

SOURCES_LINE = ("SOURCES: AP · REUTERS · CNN · USA TODAY · WSJ · XINHUA · CNSA · "
                "FLASHSCORE · BITKAN · COINGLASS · FINNHUB · PTI · BUSINESSLINE · "
                "USGS · UN · AGENCIES · UKMTO · SPACEX · VC STAR · HORIZON")

PINS = [(-98.0, 31.0, 2), (-82.4, 23.1, 3), (-120.6, 34.7, 4), (62.3, 29.1, 5),
        (42.0, 16.7, 6), (0.0, 43.0, 7), (110.0, 42.0, 8), (77.2, 28.6, 9),
        (12.0, 35.0, 10), (175.0, -17.7, 11), (34.5, 31.5, 12),
        (129.0, 37.0, 13), (114.2, 22.3, 14)]

# ---------- layout ----------
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # header 0–84
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.text((12, 8), "THE WORLD IN ONE DAY", font=f_bold(12), fill=AMBER)
    d.text((12, 24), "Saturday 5 December 2026", font=f_black(42), fill=WHITE)
    d.text((1012, 20), "32 STORIES · 20 REGIONS", font=f_bold(15),
           fill=AMBER, anchor="ra")
    d.text((1012, 44), "14 DRAWN · 20 SOURCES", font=f_bold(15),
           fill=WHITE, anchor="ra")

    # region ticker 84–102
    tw = d.textlength(REGIONS, font=f_reg(10))
    d.text(((W - tw) / 2, 87), REGIONS, font=f_reg(10), fill=GRAY)
    d.line([(0, 102), (W, 102)], fill=LINE, width=1)

    # timeline 102–150
    col_w = 200
    for i, (t, l1, l2) in enumerate(TIMELINE):
        x = 12 + i * (col_w + 4)
        d.text((x, 107), t, font=f_bold(12), fill=RED)
        d.text((x, 122), l1, font=f_bold(13), fill=INK)
        d.text((x, 137), l2, font=f_reg(12), fill=INK)
        if i < 4:
            d.line([(x + col_w + 1, 108), (x + col_w + 1, 146)], fill=LINE, width=1)
    d.line([(0, 150), (W, 150)], fill=LINE, width=1)

    # numbers band 150–196
    d.rectangle([0, 150, W, 196], fill=NAVY)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 12 + i * 170 + 85
        nw = d.textlength(num, font=f_black(26))
        d.text((cx - nw / 2, 154), num, font=f_black(26), fill=AMBER)
        lw = d.textlength(lab, font=f_reg(11))
        d.text((cx - lw / 2, 181), lab, font=f_reg(11), fill=WHITE)
        if i < 5:
            d.line([(12 + (i + 1) * 170, 158), (12 + (i + 1) * 170, 188)],
                   fill=(60, 72, 110), width=1)

    # heroes 196–504
    hw, gap = 328, 8
    for i, hro in enumerate(HEROES):
        x = 12 + i * (hw + gap)
        hro["scene"](d, x, 196, hw, 184)
        badge(d, x + hw - 16, 196 + 16, hro["n"])
        d.text((x, 386), hro["kick"], font=f_bold(12), fill=RED)
        hl = wrap(d, hro["head"], f_xbold(22), hw)
        assert len(hl) <= 2, f"hero {hro['n']} headline wraps to {len(hl)} lines"
        text_block(d, x, 400, hl, f_xbold(22), INK, leading=26)
        bl = wrap(d, hro["body"], f_reg(12), hw)
        assert len(bl) <= 2, f"hero {hro['n']} body wraps to {len(bl)} lines"
        text_block(d, x, 454, bl, f_reg(12), INK, leading=13)
        d.text((x, 477), "WHY IT MATTERS  " + hro["why"], font=f_bold(11), fill=INK)
        d.text((x, 494), hro["src"], font=f_reg(9), fill=GRAY)
        pw = int(d.textlength(hro["status"], font=f_bold(9))) + 14
        pill(d, x + hw - pw, 489, hro["status"], f_bold(9),
             GREENBG if hro["status"] == "CONFIRMED" else BLUE, pad_x=7, pad_y=2)

    # mediums 504–766, rows of 131
    rows = [MEDIUMS[:6], MEDIUMS[6:]]
    for ri, row in enumerate(rows):
        ry = 504 + ri * 131
        n = len(row)
        cw = (1000 - (n - 1) * 8) // n
        for i, m in enumerate(row):
            x = 12 + i * (cw + 8)
            d.rectangle([x, ry, x + cw, ry + 131], fill=CARD, outline=LINE, width=1)
            m["scene"](d, x + 1, ry + 1, cw - 2, 52)
            badge(d, x + cw - 14, ry + 14, m["n"], r=11)
            # status pill bottom-right of scene
            st = m["status"]
            bg = GREENBG if st == "CONFIRMED" else BLUE
            sw = int(d.textlength(st, font=f_bold(8))) + 12
            pill(d, x + cw - sw - 4, ry + 52 - 16, st, f_bold(8), bg, pad_x=6, pad_y=2)
            d.text((x + 8, ry + 58), m["kick"], font=f_bold(10), fill=RED)
            hl = wrap(d, m["head"], f_bold(14), cw - 16)
            assert len(hl) <= 2, f"medium {m['n']} headline wraps to {len(hl)}: {hl}"
            text_block(d, x + 8, ry + 72, hl, f_bold(14), INK, leading=16)
            d.text((x + 8, ry + 106), m["body"], font=f_reg(11), fill=INK)
            d.text((x + 8, ry + 120), m["src"], font=f_reg(9), fill=GRAY)

    # map + list 766–936
    d.text((12, 772), "WHERE IT HAPPENED", font=f_bold(12), fill=RED)
    d.text((524, 772), "AND ALSO — STORIES 15–32", font=f_bold(12), fill=RED)
    draw_map(d, 12, 788, 500, 144, PINS)
    d.rectangle([12, 788, 512, 932], outline=LANDLN, width=1)
    d.text((16, 916), "pins 2–14 are drawn above; 1 is a global story",
           font=f_bold(9), fill=(40, 60, 80))
    # list in 2 columns x 9 rows
    for ci in range(2):
        lx = 524 + ci * 246
        for ri in range(9):
            n, txt = LINERS[ci * 9 + ri]
            yy = 788 + ri * 16
            d.text((lx, yy), str(n), font=f_bold(11), fill=RED)
            d.text((lx + 20, yy), txt, font=f_reg(11), fill=INK)

    # date check 936–980
    d.rectangle([12, 936, 1012, 980], outline=RED, width=2)
    d.text((20, 940), "DATE CHECK — NOT 5 DECEMBER", font=f_bold(11), fill=RED)
    d.text((20, 953), "  •  ".join(DATECHECK[:3]), font=f_reg(11), fill=INK)
    d.text((20, 966), "  •  ".join(DATECHECK[3:]), font=f_reg(11), fill=INK)

    # footer 980–1024
    d.text((12, 988),
           "HOW SURE:  OFFICIAL = by authority's word  ·  CONFIRMED = 2+ outlets  ·  "
           "REPORTED = 1 outlet  ·  CLAIM = one side's word  ·  SCHEDULED = yet to happen",
           font=f_reg(10), fill=GRAY)
    d.text((1012, 988), "32 stories · 20 regions · 20 sources", font=f_bold(10),
           fill=INK, anchor="ra")
    d.text((12, 1006), SOURCES_LINE, font=f_reg(10), fill=GRAY)

    return img

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    im = build()
    assert im.size == (1024, 1024)
    im.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    print(f"{out}: {len(data)} bytes  sha256={hashlib.sha256(data).hexdigest()}")
