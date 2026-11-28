"""Rooms of Mochi & Toast's home. Each returns (bg, fg); SPOTS says where cats go.
spot = (x, y, u): x/y = cat's ground point in final px, u = cat size (smaller = further back)."""
import math, random
from world import (Room, rr, el, pg, wall_floor, window, curtains, plant, frame_pic, lamp, books, LW, squircle)

SPOTS = {
    "living": dict(couch=(525, 1000, 150), couch_l=(360, 1000, 150), couch_r=(700, 1000, 150), rug=(540, 1440, 165), rug_l=(400, 1440, 165), rug_r=(690, 1440, 165)),
    "bedroom": dict(bed=(300, 985, 165), bed2=(560, 985, 165), rug=(540, 1440, 165), rug_l=(400, 1440, 165), rug_r=(690, 1440, 165)),
    "kitchen": dict(counter=(300, 978, 150), counter_r=(560, 978, 150), floor=(540, 1440, 165), floor_l=(400, 1440, 165), floor_r=(690, 1440, 165)),
    "entry": dict(door=(720, 1330, 165), door_l=(600, 1330, 165), floor=(440, 1440, 165), floor_r=(760, 1440, 165)),
}
SPOTS["living_xmas"] = dict(SPOTS["living"])
for sky in ("day", "snow", "night", "sunset", "rain"):
    SPOTS[f"nook_{sky}"] = dict(seat=(540, 1235, 185), seat_l=(380, 1235, 185), seat_r=(700, 1235, 185), floor=(540, 1500, 165))
WINDOWS = {"living": (300, 220, 780, 760, "day"), "living_xmas": (300, 220, 780, 760, "snow"), "bedroom": (620, 200, 980, 700, "night"), "kitchen": (330, 330, 750, 720, "day")}
for sky in ("day", "snow", "night", "sunset", "rain"):
    WINDOWS[f"nook_{sky}"] = (150, 260, 930, 1110, sky)


def tree(R, x, base, h=640, w=420):
    """christmas tree: three tiers, star, ornaments, string of lights"""
    R.shadow(x, base+6, w*0.55, 20, 0.2)
    R.obj(lambda m: rr(m, x-34, base-90, x+34, base, 8), (150, 104, 82), lw=LW*0.8)
    g, gd = (110, 158, 120), (92, 136, 104)
    tiers = [(base-60, w, 0.42), (base-60-h*0.30, w*0.78, 0.40), (base-60-h*0.56, w*0.56, 0.42)]
    for yb, ww, hh in tiers:
        top = yb-h*hh
        R.obj(lambda m, yb=yb, ww=ww, top=top: pg(m, [(x, top), (x+ww/2, yb), (x-ww/2, yb)]), g,
              shade=(lambda m, yb=yb, ww=ww, top=top: pg(m, [(x+ww*0.1, top+(yb-top)*0.35), (x+ww/2, yb), (x+ww*0.12, yb)]), gd))
    rng = random.Random(4)
    cols = [(236, 120, 130), (250, 210, 110), (150, 190, 236), (246, 170, 200), (255, 246, 220)]
    for yb, ww, hh in tiers:
        for k in range(5):
            t = rng.uniform(0.25, 0.95); yy = yb-h*hh*(1-t)*0.9-10; half = ww/2*t*0.8
            xx = x+rng.uniform(-half, half)
            R.obj(lambda m, xx=xx, yy=yy: el(m, xx, yy, 15, 15), cols[k % len(cols)], lw=LW*0.55)
    sy = base-60-h*0.56-h*0.42
    R.obj(lambda m: pg(m, [(x+44*math.cos(a)*(1 if i % 2 == 0 else 0.45), sy+44*math.sin(a)*(1 if i % 2 == 0 else 0.45)) for i, a in enumerate([-math.pi/2+k*math.pi/5 for k in range(10)])]), (255, 214, 90), lw=LW*0.8)


def gift(R, x, y, w, h, col, rib):
    R.obj(lambda m: rr(m, x-w/2, y-h, x+w/2, y, 8), col, details=[(lambda m: (rr(m, x-9, y-h, x+9, y, 2), rr(m, x-w/2, y-h*0.55-9, x+w/2, y-h*0.55+9, 2)), rib)])
    R.obj(lambda m: (el(m, x-20, y-h-12, 20, 13), el(m, x+20, y-h-12, 20, 13)), rib, lw=LW*0.6)


def fairy_lights(R, x0, x1, y, sag=40, n=14):
    pts = [(x0+(x1-x0)*i/40, y+sag*math.sin(math.pi*i/40*2) ** 2) for i in range(41)]
    R.line(pts, LW*0.5)
    cols = [(255, 214, 110), (240, 130, 140), (150, 200, 240), (180, 220, 150)]
    for i in range(n):
        t = (i+0.5)/n; px = x0+(x1-x0)*t; py = y+sag*math.sin(math.pi*t*2) ** 2+14
        R.flat(lambda m, px=px, py=py: el(m, px, py, 22, 22), cols[i % 4], 0.35, blur=6)
        R.obj(lambda m, px=px, py=py: el(m, px, py, 9, 13), cols[i % 4], lw=LW*0.45)


def stocking(R, x, y, col, cuff=(250, 246, 240)):
    R.obj(lambda m: pg(m, [(x-30, y), (x+30, y), (x+30, y+120), (x+70, y+150), (x+60, y+185), (x-10, y+180), (x-30, y+150)]), col)
    R.obj(lambda m: rr(m, x-40, y-20, x+40, y+22, 10), cuff, lw=LW*0.7)


def living(xmas=False):
    R = Room(10)
    wall_floor(R, (240, 208, 182), (196, 144, 108), (172, 122, 90), 1250, base=(250, 238, 222))
    window(R, 300, 220, 780, 760, "snow" if xmas else "day")
    curtains(R, 300, 220, 780, 760, (226, 150, 132), (204, 128, 114))
    if not xmas: frame_pic(R, 60, 300, 210, 460, (255, 236, 220), art="heart")
    frame_pic(R, 860, 250, 1010, 380, (220, 236, 226), art="hills")
    frame_pic(R, 880, 420, 990, 540, (236, 230, 250), art="fish")
    R.shadow(540, 1262, 470, 26, 0.18)
    sage, sage_d = (150, 180, 150), (128, 158, 130)
    R.obj(lambda m: rr(m, 120, 740, 960, 1060, 70), sage, shade=(lambda m: rr(m, 120, 990, 960, 1060, 30), sage_d))
    # seat: flat top the cats sit on, front face below
    R.obj(lambda m: rr(m, 150, 960, 930, 1180, 40), sage, lines=[[(540, 1010), (540, 1110)], [(175, 1004), (905, 1004)]],
          shade=(lambda m: rr(m, 150, 1110, 930, 1180, 30), sage_d))
    for x0 in (140, 900):
        R.obj(lambda m, x0=x0: rr(m, x0, 1200, x0+30, 1260, 6), (120, 92, 80), lw=LW*0.7)
    R.obj(lambda m: pg(m, squircle(215, 900, 70, 66, 3, 0, seed=2)), (252, 222, 150), lines=[[(185, 885), (245, 915)]])
    R.obj(lambda m: pg(m, squircle(870, 905, 66, 62, 3, 0, seed=4)), (236, 176, 186), details=[(lambda m: el(m, 870, 905, 20, 20), (252, 226, 230))])
    if xmas:
        tree(R, 965, 1300, 700, 440)
        gift(R, 830, 1300, 110, 90, (236, 130, 140), (255, 232, 160))
        gift(R, 1050, 1310, 90, 70, (150, 190, 236), (255, 246, 230))
        fairy_lights(R, 0, 1080, 120, 50, 16)
        R.obj(lambda m: rr(m, 30, 400, 250, 426, 8), (176, 132, 112))
        stocking(R, 85, 444, (196, 176, 236))
        stocking(R, 195, 444, (252, 222, 150))
        for k, xx in enumerate((300, 780)):
            R.obj(lambda m, xx=xx: el(m, xx, 200, 46, 30), (110, 158, 120), lw=LW*0.7, details=[(lambda m, xx=xx: el(m, xx, 200, 12, 12), (236, 120, 130))])
    else:
        plant(R, 1010, 1300, 1.0)
    lamp(R, 70, 1290, 560)
    R.obj(lambda m: el(m, 540, 1440, 440, 110), (238, 196, 164), details=[(lambda m: el(m, 540, 1440, 370, 86), (226, 172, 142))])
    R.obj(lambda m: el(m, 540, 1440, 300, 66), (246, 214, 186), lw=LW*0.6, outline=False)
    # front: armrests sit in front of the cats on the couch
    R.front()
    for x0 in (70, 860):
        R.obj(lambda m, x0=x0: rr(m, x0, 870, x0+150, 1220, 60), sage, shade=(lambda m, x0=x0: rr(m, x0, 1150, x0+150, 1220, 30), sage_d))
    return R.finish()


def bedroom():
    R = Room(20)
    wall_floor(R, (150, 160, 200), (150, 118, 120), (128, 98, 104), 1250, base=(196, 196, 226), wall2=(162, 172, 212))
    window(R, 620, 200, 980, 700, "night", frame=(232, 228, 244))
    curtains(R, 620, 200, 980, 700, (236, 214, 150), (214, 190, 130))
    frame_pic(R, 230, 300, 410, 460, (236, 230, 250), art="heart")
    R.shadow(400, 1268, 400, 26, 0.22)
    # headboard + mattress + pillows (behind the cats)
    R.obj(lambda m: rr(m, 30, 700, 180, 1250, 50), (176, 132, 112), shade=(lambda m: rr(m, 30, 1170, 180, 1250, 20), (156, 114, 98)))
    R.obj(lambda m: rr(m, 90, 960, 770, 1236, 36), (250, 244, 236))
    R.obj(lambda m: pg(m, squircle(270, 958, 130, 60, 3, 0, seed=5)), (255, 250, 244), lines=[[(190, 950), (240, 940)]])
    R.obj(lambda m: pg(m, squircle(490, 962, 120, 56, 3, 0, seed=6)), (240, 236, 250), lines=[[(430, 955), (470, 946)]])
    # nightstand + lamp
    R.shadow(900, 1262, 120, 18)
    R.obj(lambda m: rr(m, 800, 1010, 1000, 1250, 14), (196, 150, 124), lines=[[(820, 1120), (980, 1120)]],
          details=[(lambda m: el(m, 900, 1070, 10, 10), (120, 92, 80)), (lambda m: el(m, 900, 1180, 10, 10), (120, 92, 80))])
    R.obj(lambda m: rr(m, 880, 900, 920, 1012, 8), (236, 214, 150))
    R.obj(lambda m: pg(m, [(840, 800), (960, 800), (990, 905), (810, 905)]), (255, 226, 170))
    R.obj(lambda m: rr(m, 940, 970, 985, 1010, 6), (240, 240, 250), lw=LW*0.6)  # phone on the stand
    R.obj(lambda m: el(m, 540, 1440, 430, 110), (150, 186, 190), details=[(lambda m: el(m, 540, 1440, 350, 84), (138, 172, 178))])
    # front: the quilt covers whoever is in bed
    R.front()
    quilt, qd = (226, 176, 196), (206, 152, 176)
    def qshape(m):
        pts = [(110, 1012)]+[(110+i*11, 1004+6*math.sin(i*0.35)) for i in range(61)]+[(800, 1020), (800, 1246), (110, 1246)]
        pg(m, pts)
    R.obj(qshape, quilt,
          details=[(lambda m: [el(m, 170+i*120+(60 if j % 2 else 0), 1095+j*55, 9, 9) for i in range(6) for j in range(3)], (246, 212, 224)),
                   (lambda m: pg(m, [(110, 1000)]+[(110+i*11, 1002+6*math.sin(i*0.35)) for i in range(61)]+[(800, 1052), (110, 1052)]), (250, 244, 236))],
          shade=(lambda m: rr(m, 110, 1206, 800, 1246, 16), qd),
          lines=[[(118, 1054), (792, 1054)], [(330, 1140), (420, 1236)], [(620, 1120), (690, 1236)]])
    R.back()
    R.tint_all((40, 40, 90), 0.16)
    R.light(900, 860, 700, (255, 214, 150), 0.6)
    return R.finish(vignette=0.18)


def kitchen():
    R = Room(30)
    wall_floor(R, (246, 228, 200), (226, 196, 170), (206, 174, 150), 1250)
    # checker floor accents
    for j in range(6):
        for i in range(-1, 12):
            if (i+j) % 2: continue
            y0 = 1250+sum(40+k*22 for k in range(j)); h = 40+j*22
            R.flat(lambda m, i=i, y0=y0, h=h: rr(m, i*100, y0, i*100+100, y0+h, 1), (240, 222, 200), 0.9)
    # backsplash tiles
    R.flat(lambda m: rr(m, 0, 740, 1080, 960, 1), (250, 244, 236))
    for x in range(0, 1081, 72): R.line([(x, 742), (x, 958)], 2.4, (214, 200, 190))
    for y in range(740, 961, 54): R.line([(0, y), (1080, y)], 2.4, (214, 200, 190))
    window(R, 330, 330, 750, 720, "day", frame=(250, 244, 232))
    sage, sage_d = (156, 186, 160), (134, 164, 140)
    for x0, x1 in ((-20, 260), (820, 1100)):  # upper cabinets
        R.obj(lambda m, x0=x0, x1=x1: rr(m, x0, 120, x1, 560, 14), sage, lines=[[((x0+x1)/2, 140), ((x0+x1)/2, 540)]],
              details=[(lambda m, x0=x0, x1=x1: (el(m, (x0+x1)/2-24, 470, 9, 9), el(m, (x0+x1)/2+24, 470, 9, 9)), (120, 96, 90))])
    # counter top (cats sit here) + base cabinets
    R.shadow(540, 1262, 520, 22, 0.16)
    R.obj(lambda m: rr(m, -20, 1000, 1100, 1250, 10), sage, lines=[[(270, 1020), (270, 1240)], [(540, 1020), (540, 1240)], [(810, 1020), (810, 1240)]],
          details=[(lambda m: [rr(m, x-40, 1060, x+40, 1074, 6) for x in (135, 405, 675, 945)], (120, 96, 90))],
          shade=(lambda m: rr(m, -20, 1200, 1100, 1250, 4), sage_d))
    R.obj(lambda m: rr(m, -30, 960, 1110, 1004, 10), (236, 222, 204))
    # things on the counter
    R.obj(lambda m: rr(m, 760, 880, 900, 962, 24), (236, 150, 140), lines=[[(790, 880), (790, 866)], [(840, 880), (840, 866)]])  # toaster
    R.obj(lambda m: rr(m, 940, 900, 1000, 962, 10), (250, 244, 236), details=[(lambda m: el(m, 970, 930, 12, 12), (255, 150, 170))])  # mug
    R.obj(lambda m: rr(m, 90, 820, 170, 962, 10), (232, 208, 150), lines=[[(100, 860), (160, 860)]])  # cookie jar
    R.obj(lambda m: el(m, 130, 815, 46, 14), (214, 180, 120), lw=LW*0.7)
    # floor mat
    R.obj(lambda m: el(m, 540, 1440, 420, 100), (236, 196, 178), details=[(lambda m: el(m, 540, 1440, 340, 76), (244, 212, 196))])
    return R.finish()


def entry():
    R = Room(40)
    wall_floor(R, (232, 210, 170), (180, 136, 106), (160, 118, 92), 1250, base=(246, 232, 206))
    # door
    R.shadow(740, 1256, 200, 14)
    R.obj(lambda m: rr(m, 560, 420, 920, 1252, 12), (250, 238, 220))
    R.obj(lambda m: rr(m, 595, 455, 885, 1250, 8), (172, 116, 92),
          details=[(lambda m: (rr(m, 630, 760, 850, 980, 10), rr(m, 630, 1010, 850, 1210, 10)), (156, 104, 84))],
          lines=[])
    R.obj(lambda m: rr(m, 650, 500, 830, 700, 70), (190, 214, 236), lines=[[(740, 505), (740, 695)]])  # door window
    R.obj(lambda m: el(m, 850, 880, 20, 20), (236, 200, 120), lw=LW*0.7)
    # coat hooks + scarf + mirror
    R.obj(lambda m: rr(m, 90, 520, 420, 556, 10), (176, 132, 112))
    for x in (140, 250, 360): R.obj(lambda m, x=x: el(m, x, 580, 14, 14), (120, 96, 90), lw=LW*0.6)
    R.obj(lambda m: pg(m, [(110, 570), (190, 570), (200, 900), (160, 880), (120, 900)]), (226, 120, 120),
          details=[(lambda m: [rr(m, 105, y, 205, y+14, 2) for y in (650, 720, 790)], (246, 214, 200))])
    R.obj(lambda m: pg(m, [(300, 570), (420, 570), (440, 880), (280, 880)]), (150, 172, 210), lines=[[(360, 600), (360, 860)]])
    R.obj(lambda m: el(m, 250, 330, 100, 120), (230, 200, 150), details=[(lambda m: el(m, 250, 330, 78, 98), (214, 232, 240))])
    # shoe bench
    R.shadow(250, 1258, 210, 16)
    R.obj(lambda m: rr(m, 60, 1080, 440, 1250, 12), (196, 150, 124), lines=[[(70, 1165), (430, 1165)]])
    for x, c in ((110, (236, 150, 140)), (230, (150, 180, 150)), (330, (240, 230, 220))):
        R.obj(lambda m, x=x: (rr(m, x, 1120, x+80, 1160, 18), rr(m, x, 1100, x+36, 1160, 12)), c, lw=LW*0.6)
    plant(R, 1010, 1300, 0.9, pot=(150, 172, 210))
    R.obj(lambda m: rr(m, 560, 1290, 920, 1380, 30), (206, 170, 120), details=[(lambda m: rr(m, 585, 1308, 895, 1362, 20), (220, 190, 140))])  # doormat
    return R.finish()


def nook(sky):
    def f():
        R = Room(50)
        dark = sky in ("night",)
        wall_floor(R, (232, 214, 196), (190, 146, 114), (170, 126, 98), 1420)
        window(R, 150, 260, 930, 1110, sky)
        curtains(R, 150, 260, 930, 1110, (196, 184, 220), (176, 164, 204))
        plant(R, 1000, 1150, 0.7, pot=(240, 220, 190))
        # window seat: cushion on top (cats sit), bench face below
        R.shadow(540, 1430, 520, 20, 0.2)
        R.obj(lambda m: rr(m, 30, 1250, 1050, 1424, 10), (196, 150, 124), lines=[[(370, 1270), (370, 1410)], [(710, 1270), (710, 1410)]])
        R.obj(lambda m: rr(m, 40, 1190, 1040, 1262, 34), (244, 186, 190), shade=(lambda m: rr(m, 40, 1236, 1040, 1262, 14), (226, 166, 172)))
        R.obj(lambda m: pg(m, squircle(110, 1150, 70, 60, 3, 0, seed=8)), (252, 222, 150), lines=[[(80, 1140), (135, 1165)]])
        R.obj(lambda m: el(m, 540, 1520, 420, 100), (232, 220, 200), details=[(lambda m: el(m, 540, 1520, 340, 76), (240, 230, 214))])
        if dark:
            R.tint_all((40, 40, 90), 0.2)
            R.light(540, 700, 800, (200, 210, 255), 0.25)
        if sky == "sunset":
            R.light(540, 1000, 900, (255, 190, 140), 0.45)
        return R.finish(vignette=0.15)
    return f


ROOMS = {"living": living, "living_xmas": lambda: living(True), "bedroom": bedroom, "kitchen": kitchen, "entry": entry}
for sky in ("day", "snow", "night", "sunset", "rain"):
    ROOMS[f"nook_{sky}"] = nook(sky)
