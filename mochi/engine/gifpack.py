"""Mochi & Toast GIPHY pack v2 (Nov 28).
Two formats:
  stickers (transparent, die-cut, 480x480) -> Instagram/TikTok/Snap sticker search
  scenes   (illustrated rooms, 480x480 GIFs) -> GIF search in iMessage/WhatsApp/Slack/Discord/X
Motion is per item: hop, bounce, shake, sway, pulse, float, wave. Cats blink, fx twinkle.
usage: python3 gifpack.py [slug ...]   -> /tmp/claude-0/cats/mochi/gifpack/{stickers,scenes}/<slug>.gif"""
import sys, os, math, subprocess, shutil, random
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soft
import scenes as S
from world import room
from world_rooms import SPOTS

OUT = "/tmp/claude-0/cats/mochi/gifpack"
NF, FPS, SIZE = 16, 12, 480

# (slug, spec, words, motion)   *word* = pink accent
STICKERS = [
 ("good_morning", "mh:mug:happy", "good *morning*", "float"),
 ("happy_birthday", "give:t:gift:happy:sparkle|sparkles", "happy *birthday*", "bounce"),
 ("congrats", "mt:sparkle,sparkle|sparkles", "*congrats!*", "bounce"),
 ("yes", "m:happy", "*yes!*", "bounce"),
 ("no", "t:pout", "no.", "shake"),
 ("lol", "mt:smug,happy", "*lol*", "shake"),
 ("bye", "t:happy", "bye bye", "wave"),
 ("happy_friday", "m:sparkle:stand|sparkles", "happy *friday*", "bounce"),
 ("monday", "t:dot:loaf", "monday...", "float"),
 ("weekend", "mt:happy,happy|sparkles", "*weekend!*", "hop"),
 ("xoxo", "mt:love,love|hearts", "xoxo", "pulse"),
 ("mwah", "hug:love,love|hearts", "*mwah*", "pulse"),
 ("brrr", "mwin:squint:snow|snow", "brrr", "shake"),
 ("help", "m:shock|bang", "*help*", "shake"),
 ("so_tired", "ms", "so tired", "float"),
 ("sobbing", "mt:cry,cry", "*sobbing*", "shake"),
 ("grr", "t:pout|bang", "grrr", "shake"),
 ("so_excited", "mt:sparkle,sparkle|sparkles", "so *excited*", "bounce"),
 ("omw", "tdoor:happy", "*omw!*", "hop"),
 ("see_u_soon", "mdoor:happy", "see u *soon*", "wave"),
 ("im_fine", "m:squint", "i'm fine.", "sway"),
 ("good_luck", "t:sparkle|sparkles", "good *luck!*", "hop"),
 ("you_got_this", "hug:sparkle,happy|sparkles", "you *got* this", "bounce"),
 ("get_well", "hug:love,love|hearts", "get well *soon*", "sway"),
 ("bestie", "mt:happy,happy|hearts", "*bestie*", "hop"),
 ("love_u_more", "hug:love,love|hearts", "love u *more*", "pulse"),
 ("anniversary", "mt:love,love|hearts", "happy *anniversary*", "pulse"),
 ("good_job", "m:sparkle|sparkles", "good *job!*", "bounce"),
 ("wow", "t:shock|bang", "*wow*", "pulse"),
 ("no_way", "mt:shock,shock|bang", "no *way*", "shake"),
 ("cute", "m:love|hearts", "*cute!!*", "pulse"),
 ("waiting", "mwin:pout:day", "waiting...", "sway"),
 ("bored", "mt:dot,dot", "bored", "sway"),
 ("snack", "th:cookie:happy", "*snack?*", "hop"),
 ("ho_ho_ho", "m:happy+santa", "ho ho *ho*", "bounce"),
 ("cocoa", "mh:mug:happy+santa", "hot *cocoa*", "float"),
 ("xmas_eve", "mt:happy,happy+santa|sparkles", "christmas *eve!*", "hop"),
 ("gift_for_u", "th:gift:happy+santa", "a gift *4 u*", "hop"),
 ("cheers_2027", "mt:sparkle,sparkle|sparkles", "*2027!*", "bounce"),
 ("cheers", "mt:happy,happy|sparkles", "*cheers!*", "pulse"),
 ("ty_so_much", "hug:love,love|hearts", "thank u *so much*", "pulse"),
 ("love_letter", "mh:letter:love|hearts", "for *you*", "float"),
 ("call_me", "mpl:love", "call *me*", "shake"),
 ("seen", "tp:stare", "seen.", "sway"),
 ("shh", "ss", "shh...", "float"),
 ("cozy", "ss|hearts", "*cozy*", "float"),
 ("hi_both", "mt:happy,happy", "*hiii*", "wave"),
 ("on_my_way_home", "mdoor:sparkle|sparkles", "coming *home*", "hop"),
]

# (slug, room, [(spec, spot)], words, motion, fx)   cats placed on room spots, caption on a cream halo
SCENES = [
 ("s_good_morning", "nook_day", [("m:happy", "seat_l"), ("t:sparkle", "seat_r")], "good *morning*", "hop", "sparkles"),
 ("s_good_night", "bedroom", [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], "good *night*", "float", None),
 ("s_merry_xmas", "living_xmas", [("m:happy+santa", "couch_l"), ("t:happy+santa", "couch_r")], "merry *christmas*", "hop", "sparkles"),
 ("s_snow_day", "nook_snow", [("m:sparkle", "seat_l"), ("t:happy", "seat_r")], "*snow* day", "hop", None),
 ("s_im_home", "entry", [("t:happy", "door"), ("m:sparkle", "floor")], "i'm *home!*", "hop", "hearts"),
 ("s_miss_you", "nook_rain", [("m:cry", "seat")], "miss *you*", "float", None),
 ("s_love_you", "living", [("hug:love,love", "couch")], "love *you*", "pulse", "hearts"),
 ("s_coffee", "kitchen", [("mh:mug:happy", "floor_l"), ("th:mug:sparkle", "floor_r")], "*coffee* time", "float", None),
 ("s_happy_friday", "living", [("m:sparkle", "rug_l"), ("t:sparkle", "rug_r")], "happy *friday*", "bounce", "sparkles"),
 ("s_monday", "bedroom", [("t:dot:loaf", "bed2")], "monday...", "float", None),
 ("s_sunset", "nook_sunset", [("m:love", "seat_l"), ("t:love", "seat_r")], "thinking of *you*", "float", "hearts"),
 ("s_thank_you", "living", [("hug:love,love", "couch")], "thank *you*", "pulse", "hearts"),
 ("s_hungry", "kitchen", [("tbowl:pout:empty", "floor")], "*hungry*", "shake", None),
 ("s_cozy_night", "nook_night", [("ss", "seat")], "*cozy* night", "float", None),
 ("s_happy_holidays", "living_xmas", [("hug:love,love+santa", "couch")], "happy *holidays*", "pulse", "hearts"),
 ("s_proud", "living", [("mt:sparkle,sparkle", "rug")], "so *proud* of you", "bounce", "sparkles"),
 ("s_happy_new_year", "nook_night", [("m:sparkle", "seat_l"), ("t:sparkle", "seat_r")], "happy *new year*", "bounce", "sparkles"),
 ("s_weekend", "living", [("m:happy", "couch_l"), ("t:happy", "couch_r")], "*weekend* mode", "sway", None),
 ("s_sorry", "nook_rain", [("t:cry", "seat_r"), ("m:pout", "seat_l")], "i'm *sorry*", "sway", None),
 ("s_hug", "bedroom", [("hug:love,love", "rug")], "*hug*", "pulse", "hearts"),
]


def motion(mode, f):
    """-> (dx, dy, rot_deg, sx, sy) for frame f"""
    ph = f/NF; t = 2*math.pi*ph
    if mode == "hop":
        h = 34*math.sin(math.pi*min(1, ph*2)) if ph < 0.5 else 0
        sq = 1+(0.06*math.cos(math.pi*ph*4) if ph >= 0.5 and ph < 0.62 else 0)
        return 0, -h, 0, 1/sq, sq if ph < 0.5 else 1/sq
    if mode == "bounce":
        b = abs(math.sin(t))
        return 0, -30*b, 0, 1+0.05*(1-b), 1-0.05*(1-b)
    if mode == "shake":
        return 9*math.sin(t*4), 0, 3*math.sin(t*4+1), 1, 1
    if mode == "sway":
        return 0, 0, 5*math.sin(t), 1, 1
    if mode == "pulse":
        s = 1+0.045*math.sin(t*2); return 0, 0, 0, s, s
    if mode == "float":
        return 0, -12*math.sin(t), 0, 1, 1
    if mode == "wave":
        return 0, -8*abs(math.sin(t*2)), 4*math.sin(t*2), 1, 1
    return 0, 0, 0, 1, 1


def xform(im, dx, dy, rot, sx, sy, anchor):
    """transform RGBA im around anchor (bottom-centre of the cats) so squash keeps feet planted"""
    ax, ay = anchor
    a = math.radians(rot)
    M = np.array([[sx*math.cos(a), -sy*math.sin(a), 0], [sx*math.sin(a), sy*math.cos(a), 0]], np.float32)
    M[:, 2] = np.array([ax, ay]) - M[:, :2] @ np.array([ax, ay]) + np.array([dx, dy])
    arr = cv2.warpAffine(np.asarray(im), M, im.size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    return Image.fromarray(arr)


def layers(spec, Y, u=165, x=540, H=None):
    """cats (open eyes), cats (blink), fx A, fx B"""
    W, H = soft.W, (H or soft.H)
    a = Image.new("RGBA", (W, H), (0, 0, 0, 0)); b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    random.seed(7); fx = S.draw(a, spec, Y, u=u)
    random.seed(7); S.draw(b, spec, Y, u=u, blink=True)
    fa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fb = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if fx and fx != "bang":
        S.static_fx(fa, fx, Y, u, seed=0); S.static_fx(fb, fx, Y, u, seed=1)
    if x != 540:
        sh = lambda im: Image.fromarray(np.roll(np.asarray(im), int(x-540), axis=1))
        a, b, fa, fb = sh(a), sh(b), sh(fa), sh(fb)
    return a, b, fa, fb


def gif(frames, path, transparent):
    tmp = path+"_tmp"; os.makedirs(tmp, exist_ok=True)
    for i, im in enumerate(frames): im.save(f"{tmp}/{i:02d}.png")
    pal = f"{tmp}/pal.png"
    pg = "palettegen=reserve_transparent=1:stats_mode=full" if transparent else "palettegen=stats_mode=full:max_colors=200"
    pu = "paletteuse=alpha_threshold=128:dither=none" if transparent else "paletteuse=dither=bayer:bayer_scale=4"
    subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{tmp}/%02d.png", "-vf", pg, pal])
    subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{tmp}/%02d.png", "-i", pal,
                           "-lavfi", pu, "-loop", "0", "-gifflags", "-offsetting", path])
    shutil.rmtree(tmp)


def die_cut(frames, pad=16):
    a = np.maximum.reduce([np.array(im)[:, :, 3] for im in frames])
    ys, xs = np.where(a > 8)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    side = max(y1-y0, x1-x0)+2*(pad+60)
    cx, cy = (x0+x1)//2, (y0+y1)//2
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*pad+1, 2*pad+1))
    out = []
    for im in frames:
        big = Image.new("RGBA", (soft.W+2*side, soft.H+2*side), (0, 0, 0, 0)); big.paste(im, (side, side))
        crop = big.crop((cx-side//2+side, cy-side//2+side, cx-side//2+side+side, cy-side//2+side+side))
        m = cv2.dilate((np.array(crop)[:, :, 3] > 8).astype(np.uint8)*255, k)
        m = cv2.GaussianBlur(m, (0, 0), 1.2)
        white = Image.new("RGBA", crop.size, (255, 255, 255, 0)); white.putalpha(Image.fromarray(m))
        white.alpha_composite(crop)
        out.append(white.resize((SIZE, SIZE), Image.LANCZOS))
    return out


def sticker(slug, spec, words, mode):
    Y = 820
    a, b, fa, fb = layers(spec, Y)
    txt = Image.new("RGBA", (soft.W, soft.H), (0, 0, 0, 0)); soft.text(txt, words, 1085, size=92)
    frames = []
    for f in range(NF):
        cat = b if f in (11, 12) else a
        im = xform(cat, *motion(mode, f), anchor=(540, Y+40))
        fxl = fa if (f//4) % 2 == 0 else fb
        fxl = xform(fxl, 0, -6*math.sin(2*math.pi*f/NF), 0, 1, 1, (540, Y))
        cv = Image.new("RGBA", (soft.W, soft.H), (0, 0, 0, 0)); cv.alpha_composite(fxl); cv.alpha_composite(im); cv.alpha_composite(txt)
        frames.append(cv)
    gif(die_cut(frames), f"{OUT}/stickers/{slug}.gif", True)
    die_cut(frames)[NF//2].save(f"{OUT}/stickers/{slug}.png")


def caption(words, y):
    import wreel as Wr
    lay = Image.new("RGBA", (Wr.RW, Wr.RH), (0, 0, 0, 0)); soft.text(lay, words, y, size=108)
    out = Wr._halo(lay, 27)
    return Image.fromarray((np.clip(out, 0, 1)*255).astype(np.uint8), "RGBA")


def scene(slug, rname, cats, words, mode, fx):
    bg, fg = room(rname)
    sp = SPOTS[rname]
    ys = [sp[s][1] for _, s in cats]
    cy = max(ys)                      # floor line of the cats
    top = int(min(max(cy+250-1080, 0), 1920-1080))
    L = []
    for spec, spot in cats:
        x, y, u = sp[spot]
        a, b, fa, fb = layers(spec + (f"|{fx}" if fx and "|" not in spec else ""), y, u=u, x=x, H=1920)
        L.append((a, b, fa, fb, (x, y+40)))
    cap = caption(words, top+150)
    frames = []
    for f in range(NF):
        cv = bg.copy()
        for i, (a, b, fa, fb, anc) in enumerate(L):
            ff = (f+i*3) % NF
            cv.alpha_composite(xform(fa if (f//4) % 2 == 0 else fb, 0, -6*math.sin(2*math.pi*f/NF), 0, 1, 1, anc))
            cv.alpha_composite(xform(b if ff in (11, 12) else a, *motion(mode, ff), anchor=anc))
        cv.alpha_composite(fg); cv.alpha_composite(cap)
        frames.append(cv.crop((0, top, 1080, top+1080)).convert("RGB").resize((SIZE, SIZE), Image.LANCZOS))
    gif(frames, f"{OUT}/scenes/{slug}.gif", False)
    frames[NF//2].save(f"{OUT}/scenes/{slug}.png")


if __name__ == "__main__":
    os.makedirs(f"{OUT}/stickers", exist_ok=True); os.makedirs(f"{OUT}/scenes", exist_ok=True)
    sel = sys.argv[1:]
    for slug, spec, words, mode in STICKERS:
        if sel and slug not in sel: continue
        if os.path.exists(f"{OUT}/stickers/{slug}.gif") and not sel: continue
        try: sticker(slug, spec, words, mode); print("done", slug, flush=True)
        except Exception as e: print("FAIL", slug, repr(e), flush=True)
    for slug, rname, cats, words, mode, fx in SCENES:
        if sel and slug not in sel: continue
        if os.path.exists(f"{OUT}/scenes/{slug}.gif") and not sel: continue
        try: scene(slug, rname, cats, words, mode, fx); print("done", slug, flush=True)
        except Exception as e: print("FAIL", slug, repr(e), flush=True)
