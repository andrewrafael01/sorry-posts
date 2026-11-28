"""Mochi & Toast's home: full illustrated rooms for the 'world' reels.
Flat warm colors, thick ink outlines (same ink + stroke engine as the cats), soft cel shade.
room(name) -> RGBA 1080x1920 background (cached PNG). FLOOR_Y = where the cats sit.
"""
import os, random, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from soft import Art, stroke, poly, ell, dot, squircle, blob, INK, FONTS

S = 2                       # supersample
RW, RH = 1080, 1920
CACHE = "/tmp/claude-0/cats/mochi/world"; os.makedirs(CACHE, exist_ok=True)
INKC = (42, 34, 50)
LW = 7                      # outline width at final px
FLOOR_Y = 1560              # cats' ground line


def _m(): return np.zeros((RH*S, RW*S), np.uint8)
def _s(pts): return np.asarray(pts, float)*S


def rr(m, x0, y0, x1, y1, r=18):
    """rounded rect, final px"""
    r = min(r, (x1-x0)/2, (y1-y0)/2)
    t = np.linspace(0, np.pi/2, 12)
    pts = []
    for cx, cy, a0 in ((x1-r, y1-r, 0), (x0+r, y1-r, np.pi/2), (x0+r, y0+r, np.pi), (x1-r, y0+r, 1.5*np.pi)):
        pts += [(cx+r*np.cos(a0+tt), cy+r*np.sin(a0+tt)) for tt in t]
    poly(m, _s(pts))


def el(m, cx, cy, rx, ry): ell(m, (cx*S, cy*S), rx*S, ry*S)
def pg(m, pts): poly(m, _s(pts))


class Room:
    def __init__(self, seed=0):
        self.L = {"bg": Image.new("RGBA", (RW*S, RH*S), (255, 255, 255, 255)), "fg": Image.new("RGBA", (RW*S, RH*S), (0, 0, 0, 0))}
        self.tgt = "bg"; self.seed = seed

    @property
    def im(self): return self.L[self.tgt]

    @im.setter
    def im(self, v): self.L[self.tgt] = v

    def front(self): self.tgt = "fg"
    def back(self): self.tgt = "bg"

    def obj(self, shape, col, lw=LW, shade=None, details=(), lines=(), outline=True, var=0.18):
        """shape: fn(mask) drawing in final px. shade: (fn, color) tinted inside.
        details: [(fn, color)] flat tints clipped to the shape. lines: [[(x,y),...]] inner ink strokes."""
        self.seed += 1
        m = _m(); shape(m)
        ys, xs = np.nonzero(m)
        if not len(xs): return
        pad = int(lw*S*2)
        x0, y0 = max(0, xs.min()-pad), max(0, ys.min()-pad)
        x1, y1 = min(RW*S, xs.max()+pad), min(RH*S, ys.max()+pad)
        A = Art(x1-x0, y1-y0)
        mc = m[y0:y1, x0:x1]
        A.fill(mc, col, col, col, 0, A.h)
        for fn, c in ([shade] if shade else [])+list(details):
            dm = _m(); fn(dm); A.tint(cv2.GaussianBlur(dm[y0:y1, x0:x1], (0, 0), 1.0)/255.0, c)
        for ln in lines:
            q = _s(ln)-[x0, y0]
            stroke(A.ink, q, lw*S*0.75, self.seed, False, 0.2)
        if outline:
            A.outline(mc, lw*S, self.seed, var, jit=lw*S*0.18)
        img = A.image()
        if not outline and not lines:
            img.putalpha(Image.fromarray((np.asarray(img)[..., 3]*(mc > 0)).astype(np.uint8)))
        self.im.alpha_composite(img, (int(x0), int(y0)))

    def flat(self, shape, col, alpha=1.0, blur=0):
        """borderless flat region (walls, glow, shadows)"""
        m = _m(); shape(m)
        if blur: m = cv2.GaussianBlur(m, (0, 0), blur*S)
        lay = np.zeros((RH*S, RW*S, 4), np.uint8); lay[..., :3] = col; lay[..., 3] = (m*alpha).astype(np.uint8)
        self.im.alpha_composite(Image.fromarray(lay, "RGBA"))

    def shadow(self, cx, cy, rx, ry, a=0.16):
        self.flat(lambda m: el(m, cx, cy, rx, ry), (60, 40, 50), a, blur=10)

    def line(self, pts, w=LW*0.75, col=INKC):
        m = _m(); stroke(m, _s(pts), w*S, self.seed, False, 0.2); self.seed += 1
        lay = np.zeros((RH*S, RW*S, 4), np.uint8); lay[..., :3] = col; lay[..., 3] = m
        self.im.alpha_composite(Image.fromarray(lay, "RGBA"))

    def light(self, cx, cy, r, col=(255, 214, 150), a=0.35):
        """warm glow (screen-ish add)"""
        yy, xx = np.mgrid[0:RH*S, 0:RW*S].astype(np.float32)
        d = np.sqrt((xx-cx*S)**2+(yy-cy*S)**2)/(r*S)
        g = np.clip(1-d, 0, 1)**1.6*a
        arr = np.asarray(self.im).astype(np.float32)
        arr[..., :3] = arr[..., :3]+(np.array(col, np.float32)-arr[..., :3]*0.35)*g[..., None]*0.6
        self.im = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA")

    def tint_all(self, col, a):
        for k, im in self.L.items():
            arr = np.asarray(im).astype(np.float32)
            arr[..., :3] = arr[..., :3]*(1-a)+np.array(col, np.float32)*a
            self.L[k] = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA")

    def finish(self, grain=5, vignette=0.10):
        rng = np.random.default_rng(7)
        n = cv2.GaussianBlur(rng.normal(0, 1, (RH, RW)).astype(np.float32), (0, 0), 0.8)*grain
        yy, xx = np.mgrid[0:RH, 0:RW].astype(np.float32)
        d = np.sqrt(((xx-RW/2)/(RW*0.75))**2+((yy-RH*0.52)/(RH*0.68))**2)
        vig = (1-vignette*np.clip(d-0.45, 0, 1)**1.5)[..., None]
        out = []
        for k in ("bg", "fg"):
            arr = np.asarray(self.L[k].resize((RW, RH), Image.LANCZOS)).astype(np.float32)
            arr[..., :3] = (arr[..., :3]+n[..., None])*vig
            if k == "bg": arr[..., 3] = 255
            out.append(Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA"))
        return out


# ---------------------------------------------------------------- furniture bits
def wall_floor(R, wall, floor, plank, fy=1250, base=None, wall2=None):
    R.flat(lambda m: rr(m, -10, -10, RW+10, fy, 1), wall)
    if wall2:  # stripes / wallpaper pattern
        for x in range(-20, RW+40, 90):
            R.flat(lambda m, x=x: rr(m, x, -10, x+34, fy, 1), wall2, 0.5)
    R.flat(lambda m: rr(m, -10, fy, RW+10, RH+10, 1), floor)
    # planks: horizontal seams that widen toward the viewer
    yy, k = fy, 0
    while yy < RH:
        h = 34+k*18; yy += h; k += 1
        R.flat(lambda m, yy=yy: rr(m, -10, yy-3, RW+10, yy+3, 1), plank, 0.8)
        off = (k*173) % 400
        for x in range(off-400, RW, 400):
            R.flat(lambda m, x=x, yy=yy, h=h: rr(m, x, yy-h+4, x+5, yy-3, 1), plank, 0.6)
    if base:
        R.obj(lambda m: rr(m, -20, fy-34, RW+20, fy+6, 4), base, lw=LW*0.9)
    R.line([(-10, fy+6), (RW+10, fy+6)], LW*0.9)


def window(R, x0, y0, x1, y1, sky="day", frame=(250, 244, 232)):
    skies = {"day": ((176, 212, 240), (214, 232, 244)), "sunset": ((246, 170, 150), (255, 214, 170)),
             "night": ((48, 56, 104), (84, 88, 140)), "snow": ((190, 204, 226), (226, 232, 240)), "rain": ((134, 150, 182), (170, 182, 206))}
    top, bot = skies[sky]
    R.obj(lambda m: rr(m, x0-22, y0-22, x1+22, y1+22, 14), frame)
    # sky gradient
    m = _m(); rr(m, x0, y0, x1, y1, 8)
    yy = np.clip((np.arange(RH*S)[:, None]/S-y0)/(y1-y0), 0, 1)
    g = (np.array(top)*(1-yy[..., None])+np.array(bot)*yy[..., None])
    lay = np.zeros((RH*S, RW*S, 4), np.uint8); lay[..., :3] = np.broadcast_to(g, (RH*S, 1, 3)).astype(np.uint8); lay[..., 3] = m
    R.im.alpha_composite(Image.fromarray(lay, "RGBA"))
    cx = (x0+x1)/2; w = x1-x0; h = y1-y0
    r = random.Random(3)
    if sky == "day":
        for (a, b, s) in ((0.25, 0.3, 1.0), (0.7, 0.55, 0.8)):
            px, py = x0+a*w, y0+b*h
            R.obj(lambda m, px=px, py=py, s=s: [el(m, px+dx*s, py+dy*s, rx*s, ry*s) for dx, dy, rx, ry in ((0, 0, 60, 30), (-40, 8, 40, 24), (42, 6, 44, 24), (5, -20, 36, 26))], (255, 255, 255), lw=LW*0.7)
    if sky == "night":
        R.obj(lambda m: el(m, x0+0.72*w, y0+0.26*h, 40, 40), (255, 240, 200), details=[(lambda m: el(m, x0+0.72*w+22, y0+0.26*h-12, 34, 34), (84, 88, 140))], lw=LW*0.8)
        for _ in range(14):
            sx, sy = x0+r.uniform(0.08, 0.92)*w, y0+r.uniform(0.08, 0.9)*h
            R.flat(lambda m, sx=sx, sy=sy: el(m, sx, sy, 3.5, 3.5), (255, 244, 210), 0.9)
    if sky == "sunset":
        R.flat(lambda m: el(m, x0+0.5*w, y0+0.95*h, 70, 70), (255, 236, 190), 0.95)
    if sky == "snow":
        for _ in range(40):
            sx, sy = x0+r.uniform(0.04, 0.96)*w, y0+r.uniform(0.04, 0.96)*h
            R.flat(lambda m, sx=sx, sy=sy: el(m, sx, sy, 6, 6), (255, 255, 255), 0.95)
        R.flat(lambda m: rr(m, x0, y1-40, x1, y1, 4), (250, 252, 255))
    if sky == "rain":
        for _ in range(34):
            sx, sy = x0+r.uniform(0.04, 0.96)*w, y0+r.uniform(0.04, 0.92)*h
            R.line([(sx, sy), (sx-6, sy+26)], 3, (226, 236, 250))
    # mullions
    R.obj(lambda m: (rr(m, cx-9, y0, cx+9, y1, 3), rr(m, x0, y0+h*0.5-9, x1, y0+h*0.5+9, 3)), frame, lw=LW*0.7)
    # sill
    R.obj(lambda m: rr(m, x0-50, y1+14, x1+50, y1+50, 8), frame)


def curtains(R, x0, y0, x1, y1, col, dark):
    for side in (0, 1):
        if side == 0:
            pts = [(x0-90, y0-40), (x0+70, y0-40), (x0+40, y0+(y1-y0)*0.45), (x0+90, y1+60), (x0-90, y1+60)]
            fold = [[(x0-20, y0-30), (x0-10, y1+50)], [(x0+30, y0-30), (x0+40, y0+(y1-y0)*0.42)]]
        else:
            pts = [(x1+90, y0-40), (x1-70, y0-40), (x1-40, y0+(y1-y0)*0.45), (x1-90, y1+60), (x1+90, y1+60)]
            fold = [[(x1+20, y0-30), (x1+10, y1+50)], [(x1-30, y0-30), (x1-40, y0+(y1-y0)*0.42)]]
        R.obj(lambda m, pts=pts: pg(m, pts), col, lines=fold,
              shade=(lambda m, pts=pts: pg(m, [(p[0]+(14 if side == 0 else -14), p[1]) for p in pts[2:4]]+[pts[2]]), dark))
    R.obj(lambda m: rr(m, x0-120, y0-62, x1+120, y0-44, 8), (150, 112, 92), lw=LW*0.8)


def plant(R, x, y, s=1.0, pot=(214, 132, 100), leaf=(118, 160, 118), dark=(92, 132, 98)):
    for a, l in ((-55, 170), (-25, 210), (5, 230), (35, 200), (65, 160), (-80, 120), (90, 130)):
        ang = math.radians(a-90); ex, ey = x+math.cos(ang)*l*s, y-60*s+math.sin(ang)*l*s
        mx, my = (x+ex)/2, (y-60*s+ey)/2
        R.obj(lambda m, mx=mx, my=my, ang=ang, l=l: ell(m, (mx*S, my*S), l*s*0.5*S, 30*s*S, math.degrees(ang)), leaf,
              lw=LW*0.75, lines=[[(x, y-60*s), (ex*0.9+x*0.1, ey*0.9+(y-60*s)*0.1)]],
              shade=(lambda m, mx=mx, my=my, ang=ang, l=l: ell(m, ((mx+8)*S, (my+8)*S), l*s*0.45*S, 18*s*S, math.degrees(ang)), dark))
    R.obj(lambda m: pg(m, [(x-80*s, y-90*s), (x+80*s, y-90*s), (x+62*s, y+40*s), (x-62*s, y+40*s)]), pot,
          details=[(lambda m: rr(m, x-90*s, y-100*s, x+90*s, y-62*s, 6), tuple(int(c*0.9) for c in pot))],
          shade=(lambda m: pg(m, [(x+30*s, y-62*s), (x+80*s, y-62*s), (x+62*s, y+40*s), (x+24*s, y+40*s)]), tuple(int(c*0.86) for c in pot)))


def frame_pic(R, x0, y0, x1, y1, inner, frame=(250, 244, 232), art="heart"):
    R.obj(lambda m: rr(m, x0, y0, x1, y1, 6), frame)
    R.obj(lambda m: rr(m, x0+18, y0+18, x1-18, y1-18, 4), inner, lw=LW*0.6)
    cx, cy = (x0+x1)/2, (y0+y1)/2; s = min(x1-x0, y1-y0)/200
    if art == "heart":
        R.obj(lambda m: (el(m, cx-22*s, cy-10*s, 28*s, 28*s), el(m, cx+22*s, cy-10*s, 28*s, 28*s), pg(m, [(cx-48*s, cy), (cx+48*s, cy), (cx, cy+50*s)])), (255, 150, 170), lw=LW*0.6)
    elif art == "hills":
        R.obj(lambda m: el(m, cx-20*s, y1-18, 90*s, 60*s), (150, 186, 140), lw=LW*0.6)
        R.obj(lambda m: el(m, cx+40*s, cy-30*s, 18*s, 18*s), (255, 214, 120), lw=LW*0.6)
    elif art == "fish":
        R.obj(lambda m: (el(m, cx, cy, 52*s, 30*s), pg(m, [(cx+40*s, cy), (cx+80*s, cy-30*s), (cx+80*s, cy+30*s)])), (150, 190, 226), lw=LW*0.6)


def lamp(R, x, fy, h=520, shade_col=(252, 226, 170), on=False):
    R.shadow(x, fy+6, 80, 14)
    R.obj(lambda m: el(m, x, fy, 70, 16), (120, 96, 92), lw=LW*0.8)
    R.obj(lambda m: rr(m, x-8, fy-h+90, x+8, fy-6, 4), (120, 96, 92), lw=LW*0.7)
    R.obj(lambda m: pg(m, [(x-60, fy-h), (x+60, fy-h), (x+100, fy-h+130), (x-100, fy-h+130)]), shade_col,
          shade=(lambda m: pg(m, [(x+30, fy-h), (x+60, fy-h), (x+100, fy-h+130), (x+56, fy-h+130)]), tuple(int(c*0.92) for c in shade_col)))
    if on: R.light(x, fy-h+120, 520, (255, 220, 160), 0.5)


def books(R, x0, y, n=6, seed=0):
    r = random.Random(seed); x = x0
    cols = [(196, 120, 110), (150, 178, 150), (232, 196, 120), (150, 160, 200), (220, 170, 170), (176, 150, 196)]
    for i in range(n):
        w = r.randint(26, 40); h = r.randint(90, 130)
        R.obj(lambda m, x=x, w=w, h=h: rr(m, x, y-h, x+w, y, 4), cols[(i+seed) % len(cols)], lw=LW*0.6,
              lines=[[(x+6, y-h+20), (x+w-6, y-h+20)]])
        x += w+4




def room(name, fresh=False):
    """-> (bg, fg) RGBA 1080x1920"""
    from world_rooms import ROOMS
    pb, pf = f"{CACHE}/{name}.png", f"{CACHE}/{name}_fg.png"
    if fresh or not os.path.exists(pb):
        bg, fg = ROOMS[name]()
        bg.save(pb); fg.save(pf)
    return Image.open(pb).convert("RGBA"), Image.open(pf).convert("RGBA")


# ---------------------------------------------------------------- title style
def title(cv, txt, y, size=104, col=(255, 255, 255), stroke_w=None, maxw=960):
    """big rounded white title with dark ink outline + soft drop shadow, centered; returns bottom y"""
    f = ImageFont.truetype(FONTS["sniglet"], size)
    sw = stroke_w or max(6, size//9)
    d0 = ImageDraw.Draw(cv)
    lines = []
    for para in txt.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur+" "+w).strip()
            if d0.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
    lh = int(size*1.08)
    lay = Image.new("RGBA", cv.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sh = Image.new("RGBA", cv.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, ln in enumerate(lines):
        x = cv.width/2-d.textlength(ln, font=f)/2; yy = y+i*lh
        ds.text((x, yy+sw*0.9), ln, font=f, fill=(42, 34, 50, 110), stroke_width=sw, stroke_fill=(42, 34, 50, 110))
        d.text((x, yy), ln, font=f, fill=col+(255,), stroke_width=sw, stroke_fill=INKC+(255,))
    cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    cv.alpha_composite(lay)
    return y+len(lines)*lh


if __name__ == "__main__":
    import sys
    import world as Wm
    from world_rooms import ROOMS
    for n in (sys.argv[1:] or ROOMS):
        Wm.room(n, True); print("room", n, flush=True)
