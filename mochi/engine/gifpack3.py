"""Mochi & Toast GIPHY pack v3: the extra-cute pass (Nov 28).
What changed vs v2: 20 frames at 15 fps, a pastel blob behind the cats, wavy per-letter text,
particles that actually drift (hearts float up, sparkles twinkle, snow falls, notes bounce),
anticipation squash before jumps, blush pulse, and a short story beat per sticker
(e.g. Toast leans in -> heart pops out).
usage: python3 gifpack3.py [slug ...] -> /tmp/claude-0/cats/mochi/gifpack3/<slug>.gif"""
import sys, os, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soft
import scenes as S
import gifpack as G

OUT = "/tmp/claude-0/cats/mochi/gifpack3"
G.NF = NF = 20
G.FPS = 15
W, H = soft.W, soft.H
BLOBS = {"pink": (255, 222, 234), "butter": (255, 240, 196), "lilac": (232, 222, 255), "mint": (214, 244, 228), "sky": (214, 232, 255), "peach": (255, 226, 208)}

# (slug, spec, words, motion, particles, blob)
ITEMS = [
 ("c_love_you_bounce", "mt:love,love", "love *you*", "bounce", "hearts_up", "pink"),
 ("c_hug_squeeze", "hug:love,love", "*squeeze*", "pulse", "hearts_up", "pink"),
 ("c_good_morning_sun", "mh:mug:happy", "good *morning*", "float", "sparkle_twinkle", "butter"),
 ("c_good_night_moon", "ss", "good *night*", "float", "zzz_up", "lilac"),
 ("c_miss_you_rain", "m:cry", "miss *you*", "sway", "rain_fall", "sky"),
 ("c_yay_party", "mt:sparkle,sparkle", "*yay!*", "jump", "confetti", "butter"),
 ("c_thank_you_heart", "th:heart:love", "thank *you*", "float", "hearts_up", "peach"),
 ("c_sorry_pout", "t:cry", "*sorry*", "sway", "rain_fall", "sky"),
 ("c_proud_sparkle", "mt:sparkle,happy", "so *proud*", "jump", "sparkle_twinkle", "butter"),
 ("c_hi_wave", "mt:happy,happy", "*hiii*", "wave", "sparkle_twinkle", "mint"),
 ("c_snow_day", "mt:happy,happy+santa", "*snow* day", "hop", "snow_fall", "sky"),
 ("c_merry_xmas", "hug:love,love+santa", "merry *christmas*", "pulse", "snow_fall", "mint"),
 ("c_new_year", "mt:sparkle,sparkle", "*2027*", "jump", "confetti", "lilac"),
 ("c_omg", "mt:shock,shock", "*omg*", "shake", "bang_pop", "peach"),
 ("c_lol", "mt:smug,happy", "*lol*", "shake", "notes_bounce", "butter"),
 ("c_cozy", "ss", "*cozy*", "float", "hearts_up", "peach"),
 ("c_kiss", "hug:love,love", "*mwah*", "pulse", "kiss_pop", "pink"),
 ("c_congrats", "give:t:gift:happy:sparkle", "*congrats!*", "jump", "confetti", "mint"),
 ("c_bday", "give:m:cookie:happy:sparkle", "happy *bday*", "jump", "confetti", "pink"),
 ("c_coffee_date", "mh:mug:love", "coffee *date?*", "float", "hearts_up", "peach"),
 ("c_tired", "t:dot:loaf", "so *sleepy*", "float", "zzz_up", "lilac"),
 ("c_hungry", "tbowl:pout:empty", "*hungry*", "shake", "bang_pop", "butter"),
 ("c_flower", "th:flower:love", "for *you*", "float", "hearts_up", "pink"),
 ("c_letter", "mh:letter:love", "a note *4 u*", "float", "hearts_up", "lilac"),
 ("c_dance", "mt:happy,sparkle", "*dance* break", "wave", "notes_bounce", "mint"),
 ("c_you_got_this", "hug:sparkle,happy", "you *got* this", "jump", "sparkle_twinkle", "butter"),
 ("c_bestie", "mt:happy,happy", "*bestie*", "bounce", "hearts_up", "mint"),
 ("c_ily", "t:love", "*ily*", "pulse", "hearts_up", "pink"),
 ("c_hmph", "m:pout", "*hmph*", "shake", "bang_pop", "lilac"),
 ("c_shy", "t:love", "*hehe*", "sway", "hearts_up", "peach"),
 ("c_call_me", "mpl:love", "call *me*", "shake", "hearts_up", "pink"),
 ("c_home", "tdoor:happy", "i'm *home!*", "hop", "hearts_up", "butter"),
 ("c_cocoa", "mh:mug:happy+santa", "hot *cocoa*", "float", "snow_fall", "peach"),
 ("c_gift", "th:gift:happy+santa", "*for you*", "jump", "sparkle_twinkle", "mint"),
 ("c_ho_ho_ho", "t:happy+santa", "ho ho *ho*", "bounce", "snow_fall", "pink"),
 ("c_friday", "mt:sparkle,sparkle", "*friday!*", "jump", "confetti", "butter"),
]


def motion(mode, f):
    ph = f/NF; t = 2*math.pi*ph
    if mode == "jump":  # anticipation squash -> launch -> land squash
        if ph < 0.15: s = 1-0.5*math.sin(math.pi*ph/0.15)*0.16; return 0, 0, 0, 1+(1-s), s
        if ph < 0.65: q = (ph-0.15)/0.5; h = 70*math.sin(math.pi*q); return 0, -h, 4*math.sin(math.pi*q*2), 0.95, 1.06
        q = (ph-0.65)/0.35; s = 1-0.1*math.sin(math.pi*q); return 0, 0, 0, 1+(1-s), s
    return G.motion(mode, f)


def blob(col, cx, cy, r):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((cx-r, cy-r*0.9, cx+r, cy+r*0.9), fill=col+(255,))
    # tiny highlight
    d.ellipse((cx-r*0.62, cy-r*0.7, cx-r*0.38, cy-r*0.52), fill=(255, 255, 255, 140))
    return im


def wave_text(txt, f):
    a = np.asarray(txt).copy(); out = np.zeros_like(a)
    for x0 in range(0, W, 6):
        dy = int(round(9*math.sin(2*math.pi*f/NF + x0/55)))
        sl = a[:, x0:x0+6]
        out[:, x0:x0+6] = np.roll(sl, dy, axis=0)
    return Image.fromarray(out)


def particles(cv, kind, f, Y, seed=3):
    r = random.Random(seed); ph = f/NF
    if kind == "hearts_up":
        for i in range(6):
            x0 = r.uniform(250, 830); s0 = r.uniform(0, 1); sz = int(r.uniform(30, 54))
            p = (ph+s0) % 1; y = Y+40-p*520; x = x0+18*math.sin(2*math.pi*(p*1.5+s0))
            a = min(1, p*5, (1-p)*4)
            h = soft.heart(int(sz*(0.8+0.4*a)), soft.PINK, seed=i)
            if a < 1: h.putalpha(Image.fromarray((np.asarray(h)[:, :, 3]*a).astype(np.uint8)))
            soft.put(cv, h, x, y, 12*math.sin(2*math.pi*(p+s0)))
    elif kind == "sparkle_twinkle":
        for i in range(6):
            x = r.uniform(200, 880); y = r.uniform(Y-420, Y-60); s0 = r.uniform(0, 1)
            k = 0.5+0.5*math.sin(2*math.pi*(ph*2+s0))
            if k > 0.15: soft.put(cv, soft.sparkle(int(18+34*k)), x, y)
    elif kind == "snow_fall":
        d = ImageDraw.Draw(cv)
        for i in range(30):
            x0 = r.uniform(150, 930); s0 = r.uniform(0, 1); rr = r.uniform(7, 13)
            p = (ph+s0) % 1; y = Y-480+p*620; x = x0+14*math.sin(2*math.pi*(p+s0))
            d.ellipse((x-rr, y-rr, x+rr, y+rr), fill=(255, 255, 255, 255), outline=(196, 214, 244, 255), width=3)
    elif kind == "rain_fall":
        d = ImageDraw.Draw(cv)
        for i in range(18):
            x0 = r.uniform(200, 880); s0 = r.uniform(0, 1); p = (ph+s0) % 1; y = Y-480+p*560
            d.line((x0, y, x0-6, y+30), fill=(150, 186, 236, 255), width=7)
    elif kind == "confetti":
        cols = [(255, 128, 170), (255, 214, 90), (150, 200, 255), (170, 230, 190), (200, 170, 255)]
        for i in range(14):
            x0 = r.uniform(160, 920); s0 = r.uniform(0, 1); p = (ph+s0) % 1
            y = Y-520+p*560; x = x0+20*math.sin(2*math.pi*(p*2+s0)); ang = 360*p*2+s0*90
            c = Image.new("RGBA", (64, 30), cols[i % 5]+(255,))
            soft.put(cv, c, x, y, ang)
    elif kind == "zzz_up":
        for i in range(3):
            p = (ph+i/3) % 1; a = min(1, p*4, (1-p)*3)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(lay, "z", int(Y-200-p*300), size=int(70+40*p), x=int(720+40*math.sin(2*math.pi*p)), col=(130, 118, 200))
            if a < 1: lay.putalpha(Image.fromarray((np.asarray(lay)[:, :, 3]*a).astype(np.uint8)))
            cv.alpha_composite(lay)
    elif kind == "notes_bounce":
        for i in range(4):
            p = (ph+i/4) % 1; x = 230+i*200; y = Y-360-50*abs(math.sin(2*math.pi*(ph*2+i/4)))
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(lay, "♪" if i % 2 else "♫", int(y), size=60, x=int(x), col=soft.PINK)
            cv.alpha_composite(lay)
    elif kind == "bang_pop":
        k = abs(math.sin(2*math.pi*ph*2))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(lay, "!!", int(Y-380-10*k), size=int(70+20*k), x=820, col=soft.PINK); cv.alpha_composite(lay)
    elif kind == "kiss_pop":
        k = (ph*2) % 1; a = min(1, k*4, (1-k)*3)
        h = soft.heart(int(40+70*k), soft.PINK, seed=1)
        if a < 1: h.putalpha(Image.fromarray((np.asarray(h)[:, :, 3]*a).astype(np.uint8)))
        soft.put(cv, h, 540, Y-260-160*k, 0)
        particles(cv, "hearts_up", f, Y, seed=9)


def build(slug, spec, words, mode, part, bcol):
    Y = 820
    a, b, fa, fb = G.layers(spec, Y)
    al = np.asarray(a)[:, :, 3]; ys, xs = np.where(al > 8)
    cx, cy = (xs.min()+xs.max())/2, (ys.min()+ys.max())/2; rad = max(xs.max()-xs.min(), ys.max()-ys.min())*0.62
    bg = blob(BLOBS[bcol], cx, cy+10, rad)
    mask = (np.asarray(blob((255, 255, 255), cx, cy+10, rad*0.92))[..., 3] > 0).astype(np.float32)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(txt, words, 1095, size=112)
    frames = []
    for f in range(NF):
        cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        k = 1+0.03*math.sin(2*math.pi*f/NF)
        cv.alpha_composite(G.xform(bg, 0, 0, 0, k, k, (cx, cy)))
        if part in ("snow_fall", "rain_fall", "confetti"):
            pl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); particles(pl, part, f, Y)
            pa = np.asarray(pl).copy(); pa[..., 3] = (pa[..., 3].astype(np.float32)*mask).astype(np.uint8)
            cv.alpha_composite(Image.fromarray(pa))
        cat = b if f in (14, 15) else a
        cv.alpha_composite(G.xform(cat, *motion(mode, f), anchor=(540, Y+40)))
        if fa is not None and spec.find("|") > 0: cv.alpha_composite(fa if (f//5) % 2 == 0 else fb)
        if part not in ("snow_fall", "rain_fall", "confetti"): particles(cv, part, f, Y)
        cv.alpha_composite(wave_text(txt, f))
        frames.append(cv)
    cut = G.die_cut(frames)
    G.gif(cut, f"{OUT}/{slug}.gif", True)
    cut[NF//2].save(f"{OUT}/{slug}.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sel = sys.argv[1:]
    for it in ITEMS:
        if sel and it[0] not in sel: continue
        try: build(*it); print("done", it[0], flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print("FAIL", it[0], repr(e), flush=True)
