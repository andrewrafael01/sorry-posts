"""v6: fully animated stickers. Every frame re-draws the cats, so arms wave, tails wag,
bodies squash and stretch, mouths open, eyes blink, and the text pops in.
Inspired by the top 'cute cat' stickers on GIPHY: big close-up characters, open-mouth joy,
arms in the air, hearts bursting, no background.
usage: python3 gifpack6.py [slug ...] -> /tmp/claude-0/cats/mochi/gifpack6/<slug>.gif"""
import sys, os, math, random
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soft
import gifpack as G
import gifpack3 as G3

OUT = "/tmp/claude-0/cats/mochi/gifpack6"
NF = 24
G.NF = G3.NF = NF
G.FPS = 15
W, H = soft.W, soft.H
Y0 = 790
SEED = {"mochi": 1, "toast": 2}


def ease(t): return 0.5-0.5*math.cos(math.pi*max(0, min(1, t)))


def actor_state(act, who, f, side):
    """-> dict(dx, dy, rot, sq, arms, mood, mouth, tail, blush) for one cat on frame f"""
    ph = f/NF; t = 2*math.pi*ph; s = -1 if side == "l" else 1
    blink = f in (17, 18)
    st = dict(dx=0, dy=0, rot=0, sq=0, sx=1, arms=(0, 0), mood="happy", mouth="smile", tail=math.sin(t*2), blush=1.0)
    if act == "wave":
        w = math.sin(t*3)
        st.update(rot=4*math.sin(t), arms=(0.1, 1.0+0.25*w) if who == "toast" else (1.0+0.25*w, 0.1), mouth="smile")
    elif act == "cheer":
        up = abs(math.sin(t*2)); st.update(dy=-60*up, sq=-0.08*up+0.08*(1-up)*(up < 0.2), arms=(0.3+0.9*up, 0.3+0.9*up), mood="happy", mouth="o" if up > 0.5 else "smile")
    elif act == "dance":
        k = math.sin(t*2); st.update(rot=10*k, dx=18*k, sq=0.06*abs(math.cos(t*2)), arms=(0.9 if k > 0 else 0.2, 0.2 if k > 0 else 0.9), mouth="smile")
    elif act == "jump":
        if ph < 0.18: q = ease(ph/0.18); st.update(sq=0.16*math.sin(math.pi*q), arms=(0.1, 0.1))
        elif ph < 0.7:
            q = (ph-0.18)/0.52; st.update(dy=-150*math.sin(math.pi*q), sq=-0.12*math.sin(math.pi*q), arms=(1.1, 1.1), mouth="o", rot=6*math.sin(2*math.pi*q))
        else: q = (ph-0.7)/0.3; st.update(sq=0.14*math.sin(math.pi*q), arms=(0.3, 0.3))
    elif act == "wiggle":
        st.update(sq=0.07*math.sin(t*3), rot=5*math.sin(t*1.5), arms=(0.5+0.2*math.sin(t*3), 0.5-0.2*math.sin(t*3)), mood="love", mouth="w", tail=math.sin(t*4))
    elif act == "shy":
        st.update(rot=6*math.sin(t), dx=10*math.sin(t), arms=(0.75, 0.75), mood="love", mouth="w", blush=1.3+0.5*math.sin(t*2))
    elif act == "lean_in":  # duo leans toward each other on the beat
        k = ease(abs(math.sin(t))); st.update(dx=-s*38*k, rot=-s*9*k, arms=(0.6, 0.6), mood="love" if k > 0.6 else "happy", mouth="w")
    elif act == "sob":
        st.update(dx=6*math.sin(t*6), sq=0.04*math.sin(t*6), arms=(0.85, 0.85), mood="cry", mouth="wobble")
    elif act == "stomp":
        k = abs(math.sin(t*2)); st.update(dy=-28*k, sq=0.1*(1-k), arms=(0.05, 0.05), mood="pout", mouth="frown", rot=3*math.sin(t*4))
    elif act == "shock":
        k = 1 if (f % 12) < 3 else 0; st.update(dy=-40*k, sq=-0.12*k, arms=(1.2*k+0.2, 1.2*k+0.2), mood="shock", mouth="o", rot=4*math.sin(t*8))
    elif act == "sleepy":
        k = math.sin(t); st.update(sq=0.05*k, rot=4*k, mood="sleep", mouth="w", arms=(0.05, 0.05))
    elif act == "smug":
        st.update(rot=7*math.sin(t), arms=(0.4, 0.4), mood="smug", mouth="w", sq=0.04*math.sin(t*2))
    elif act == "boogie":  # arm pumps on every beat, hop, big lean
        b = (f*4//NF) % 2; q = (f*4 % NF)/NF*4/1.0; hop = abs(math.sin(math.pi*((f*4) % NF)/NF))
        k = 1 if b else -1
        st.update(dy=-55*hop, rot=16*k*(0.6+0.4*hop), dx=26*k, sq=0.14*(1-hop)-0.08*hop,
                  arms=(1.35, 0.0) if b else (0.0, 1.35), mouth="o" if hop > 0.6 else "smile", tail=k)
    elif act == "spin":  # twirl: width goes through zero and flips, with a hop
        c = math.cos(t); hop = abs(math.sin(t*2))
        st.update(sx=(1 if c >= 0 else -1)*max(0.3, abs(c)), dy=-45*hop, rot=8*math.sin(t*2), arms=(1.1, 1.1), mouth="o" if hop > 0.5 else "smile")
    elif act == "sway_up":  # both arms high, big side to side sway
        k = math.sin(t*2); st.update(rot=20*k, dx=40*k, arms=(1.25, 1.25), sq=0.06*abs(k), mouth="smile", tail=k)
    elif act == "shuffle":  # side steps with a hop each step
        k = math.sin(t*2); hop = abs(math.cos(t*2))
        st.update(dx=70*k, dy=-35*hop, rot=-10*k, arms=(0.8+0.4*k, 0.8-0.4*k), sq=0.1*(1-hop), mouth="smile")
    elif act == "disco":  # point up, point down, swap
        b = (f*4//NF) % 2; st.update(arms=(1.45, 0.05) if b else (0.05, 1.45), rot=(-18 if b else 18), dx=(-20 if b else 20),
                                     dy=-20*abs(math.sin(t*4)), mouth="o" if b else "smile", sq=0.05)
    elif act == "bounce_hard":
        hop = abs(math.sin(t*3)); st.update(dy=-90*hop, sq=0.2*(1-hop)**3-0.1*hop, arms=(0.4+0.8*hop, 0.4+0.8*hop), mouth="o" if hop > 0.7 else "smile", rot=8*math.sin(t*1.5))
    if blink and st["mood"] in ("happy", "dot", "sparkle"):
        st["mood"] = "sleep"
    return st


def draw_cat(cv, who, x, st, u, hat=None):
    import scenes as S
    img, anc, feat = soft.cat(who, "stand", st["mood"], u, SEED[who], arms=st["arms"], mouth=st["mouth"],
                              blush=st["blush"], sq=st["sq"], tail_sw=st["tail"])
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    flip = (who == "toast")
    soft.place(lay, img, x, Y0, anc, 1.0, flip, 0)
    if hat:
        k = 1/soft.SS; fx = lambda p: ((img.width-p[0]) if flip else p[0], p[1])
        f2 = dict(feat); f2["topY"] = Y0+(feat["top"]-anc[1])*k
        f2["face"] = (x+(fx(feat["face"])[0]-fx(anc)[0])*k, Y0+(feat["face"][1]-anc[1])*k)
        S.put_hat(lay, f2, u, hat, flip)
    lay = G.xform(lay, st["dx"], st["dy"], st["rot"], st.get("sx", 1), 1, (x, Y0+u*1.0))
    cv.alpha_composite(lay)


def text_frame(txt, f):
    pop = f/4 if f < 4 else 1
    k = (0.2+1.0*ease(pop)+0.12*math.sin(math.pi*pop)) if f < 6 else 1+0.03*math.sin(2*math.pi*f/NF*2)
    lay = G.xform(txt, 0, 0, 0, k, k, (540, 1150))
    return G3.wave_text(lay, f)


# (slug, cats [(who, x, act, hat)], words, particles)
ITEMS = [
 ("f_hiii_wave", [("toast", 540, "wave", None)], "*hiii!*", "sparkle_twinkle"),
 ("f_hello_both", [("mochi", 330, "wave", None), ("toast", 750, "wave", None)], "*hello!*", "sparkle_twinkle"),
 ("f_yay_cheer", [("mochi", 540, "cheer", None)], "*yay!*", "confetti"),
 ("f_lets_party", [("mochi", 330, "dance", None), ("toast", 750, "dance", None)], "let's *party*", "confetti"),
 ("f_happy_dance", [("toast", 540, "dance", None)], "happy *dance*", "notes_bounce"),
 ("f_so_happy_jump", [("mochi", 540, "jump", None)], "so *happy!*", "sparkle_twinkle"),
 ("f_love_you_lean", [("mochi", 330, "lean_in", None), ("toast", 750, "lean_in", None)], "love *you*", "hearts_up"),
 ("f_ily_wiggle", [("toast", 540, "wiggle", None)], "*ily*", "hearts_up"),
 ("f_shy_hehe", [("mochi", 540, "shy", None)], "*hehe*", "hearts_up"),
 ("f_miss_you_sob", [("toast", 540, "sob", None)], "miss *you*", "rain_fall"),
 ("f_crying_both", [("mochi", 330, "sob", None), ("toast", 750, "sob", None)], "*crying*", "rain_fall"),
 ("f_mad_stomp", [("mochi", 540, "stomp", None)], "*hmph!*", "bang_pop"),
 ("f_omg_shock", [("toast", 540, "shock", None)], "*omg*", "bang_pop"),
 ("f_no_way_shock", [("mochi", 330, "shock", None), ("toast", 750, "shock", None)], "no *way!*", "bang_pop"),
 ("f_sleepy", [("mochi", 540, "sleepy", None)], "so *sleepy*", "zzz_up"),
 ("f_good_night", [("mochi", 330, "sleepy", None), ("toast", 750, "sleepy", None)], "good *night*", "zzz_up"),
 ("f_smug", [("toast", 540, "smug", None)], "*heh*", "sparkle_twinkle"),
 ("f_congrats_cheer", [("mochi", 330, "cheer", None), ("toast", 750, "cheer", None)], "*congrats!*", "confetti"),
 ("f_bday_jump", [("toast", 540, "jump", None)], "happy *bday!*", "confetti"),
 ("f_xmas_wave", [("mochi", 330, "wave", "santa"), ("toast", 750, "wave", "santa")], "merry *christmas!*", "snow_fall"),
 ("f_xmas_dance", [("toast", 540, "dance", "santa")], "jingle *time*", "snow_fall"),
 ("f_ho_ho_cheer", [("mochi", 540, "cheer", "santa")], "ho ho *ho!*", "snow_fall"),
 ("f_nye_jump", [("mochi", 330, "jump", None), ("toast", 750, "jump", None)], "happy *2027!*", "confetti"),
 ("f_friday_dance", [("mochi", 540, "dance", None)], "*friday!*", "confetti"),
 ("f_good_morning_wave", [("mochi", 540, "wave", None)], "good *morning!*", "sparkle_twinkle"),
 ("f_thank_you_wiggle", [("mochi", 330, "wiggle", None), ("toast", 750, "wiggle", None)], "thank *you!*", "hearts_up"),
 ("f_kisses_lean", [("mochi", 330, "lean_in", None), ("toast", 750, "lean_in", None)], "*mwah*", "kiss_pop"),
 ("f_bestie_dance", [("mochi", 330, "dance", None), ("toast", 750, "dance", None)], "*bestie!*", "hearts_up"),
 ("f_proud_cheer", [("toast", 540, "cheer", None)], "so *proud!*", "sparkle_twinkle"),
 ("f_bye_wave", [("toast", 540, "wave", None)], "bye *bye!*", "hearts_up"),
]


def pmask():
    im = Image.new("L", (W, H), 0); from PIL import ImageDraw
    ImageDraw.Draw(im).ellipse((540-340, Y0-470, 540+340, Y0+150), fill=255)
    return np.asarray(im).astype(np.float32)/255
MASK = None


def plays(cv, part, f):
    global MASK
    if MASK is None: MASK = pmask()
    pl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); G3.particles(pl, part, f, Y0-40)
    a = np.asarray(pl).copy(); a[..., 3] = (a[..., 3]*MASK).astype(np.uint8)
    cv.alpha_composite(Image.fromarray(a))


def build(slug, cats, words, part):
    u = 235 if len(cats) == 1 else 175
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(txt, words, 1150, size=118)
    frames = []
    for f in range(NF):
        cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if part in ("snow_fall", "rain_fall", "confetti"): plays(cv, part, f)
        for i, (who, x, act, hat) in enumerate(cats):
            ff = (f+i*3) % NF if act in ("dance", "wave", "wiggle") else f
            draw_cat(cv, who, x, actor_state(act, who, ff, "l" if x < 540 else "r"), u, hat)
        if part not in ("snow_fall", "rain_fall", "confetti"): plays(cv, part, f)
        cv.alpha_composite(text_frame(txt, f))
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
