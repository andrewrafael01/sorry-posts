"""v9: cuddle style. Chubby, squishy Mochi & Toast pressed together: nuzzles, cheek squishes,
snuggles, rocking hugs, kisses, with hearts that pop one at a time. Most have no text (GIPHY search
runs on tags), which is how the most-shared cuddle stickers look.
Style reference only: original characters, original drawings."""
import sys, os, math, random
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soft
import gifpack as G, gifpack3 as G3, gifpack6 as G6

OUT = "/tmp/claude-0/cats/mochi/gifpack9"
NF = 28
G.NF = G3.NF = G6.NF = NF
W, H = soft.W, soft.H
Y0 = 800
SEED = {"mochi": 1, "toast": 2}


def ease(t): return 0.5-0.5*math.cos(math.pi*max(0, min(1, t)))


def pair_state(act, f):
    """-> (mochi_state, toast_state, contact 0..1). mochi sits left facing right, toast right facing left."""
    ph = f/NF; t = 2*math.pi*ph
    base = lambda: dict(dx=0, dy=0, rot=0, sq=0.14, sx=1, arms=(0.35, 0.35), mood="happy", mouth="w", tail=math.sin(t*2), blush=1.3, pose="stand")
    m, o = base(), base()
    c = 0
    blink = f in (20, 21)
    if act == "nuzzle":        # toast rubs its cheek on mochi, mochi squishes and melts
        r = math.sin(t*4); c = 0.5+0.5*abs(r)
        o.update(dx=-48-22*abs(r), rot=-8*r, dy=-6*abs(r), mood="love", mouth="o" if abs(r) > 0.8 else "w", arms=(0.55, 0.55))
        m.update(sq=0.14+0.07*c, rot=-4*c, dx=-6*c, mood="happy", blush=1.4+0.5*c)
    elif act == "cheek_squish":  # both press in on the beat, both squish
        k = ease(abs(math.sin(t*1.5))); c = k
        m.update(dx=50*k, sq=0.14+0.1*k, rot=7*k, mood="happy", mouth="o" if k > 0.85 else "w")
        o.update(dx=-50*k, sq=0.14+0.1*k, rot=-7*k, mood="happy", mouth="o" if k > 0.85 else "w")
    elif act == "rock_hug":      # pressed together, rocking side to side like one blob
        k = math.sin(t); c = 1
        for s in (m, o): s.update(rot=11*k, dx=34*k, sq=0.16+0.04*abs(math.cos(t*2)), arms=(0.6, 0.6), mood="love", mouth="w")
        m["dx"] += 42; o["dx"] -= 42
    elif act == "kiss":          # toast leans in for a peck, mochi blushes hard
        k = ease(min(1, max(0, (math.sin(t)+0.3)/1.1))); c = k
        o.update(dx=-85*k, rot=-12*k, dy=-10*k, mood="happy", mouth="o" if k > 0.8 else "w")
        m.update(rot=-5*k, sq=0.14+0.06*k, blush=1.2+0.9*k, mood="love" if k > 0.7 else "happy")
    elif act == "snuggle_sleep":  # both melted into loaves, breathing, toast resting on mochi
        b = math.sin(t); c = 1
        m.update(pose="loaf", sq=0.06+0.04*b, mood="sleep", mouth="w", dx=40)
        o.update(pose="loaf", sq=0.06-0.04*b, mood="sleep", mouth="w", dx=-60, dy=-12+5*b, rot=-6)
    elif act == "headpat":       # mochi pats toast's head, toast bobs up and down happily
        k = abs(math.sin(t*3)); c = 0.6
        m.update(arms=(0.2, 1.15+0.2*k), rot=6, dx=40, mood="happy")
        o.update(dy=10*k, sq=0.14+0.08*k, mood="happy", mouth="o" if k > 0.8 else "w", rot=-4*k, dx=-45)
    elif act == "boop":          # noses touch, both pop back, repeat
        k = ease(abs(math.sin(t*2))); c = k
        m.update(dx=62*k, rot=10*k, mood="happy" if k < 0.9 else "sparkle")
        o.update(dx=-62*k, rot=-10*k, mood="happy" if k < 0.9 else "sparkle")
    elif act == "bounce_hug":    # hugging and bouncing together
        hop = abs(math.sin(t*2)); c = 1
        for s in (m, o): s.update(dy=-42*hop, sq=0.2*(1-hop)**2+0.04, arms=(0.7, 0.7), mood="happy", mouth="o" if hop > 0.6 else "w")
        m["dx"] = 45; o["dx"] = -45
    if blink:
        for s in (m, o):
            if s["mood"] == "sparkle": s["mood"] = "happy"
    return m, o, c


def draw(cv, who, x, st, u, hat=None):
    img, anc, feat = soft.cat(who, st["pose"], st["mood"], u, SEED[who], arms=st["arms"] if st["pose"] == "stand" else "none",
                              mouth=st["mouth"], blush=st["blush"], sq=st["sq"], tail_sw=st["tail"])
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    flip = (who == "toast")
    soft.place(lay, img, x, Y0, anc, 1.0, flip, 0)
    if hat:
        import scenes as S
        k = 1/soft.SS; fx = lambda p: ((img.width-p[0]) if flip else p[0], p[1])
        f2 = dict(feat); f2["topY"] = Y0+(feat["top"]-anc[1])*k
        f2["face"] = (x+(fx(feat["face"])[0]-fx(anc)[0])*k, Y0+(feat["face"][1]-anc[1])*k)
        S.put_hat(lay, f2, u, hat, flip, st["pose"] == "loaf")
    cv.alpha_composite(G.xform(lay, st["dx"], st["dy"], st["rot"], st["sx"], 1, (x, Y0+u)))


def heart_pops(cv, f, cx, cy, n=3, big=1.0):
    """hearts that pop one at a time: scale up with overshoot, drift up, fade"""
    for i in range(n):
        p = ((f/NF)*n - i) % n
        if p > 1.4: continue
        q = p/1.4; s = (min(1, q*3.5)*1.15 if q < 0.3 else 1.0)*(1-0.3*q)
        a = min(1, (1-q)*2.5)
        x = cx + (i-1)*70 + 10*math.sin(i*2.1); y = cy - 120*q - i*18
        h = soft.heart(max(8, int(66*big*s)), soft.PINK, seed=i)
        if a < 1: h.putalpha(Image.fromarray((np.asarray(h)[:, :, 3]*a).astype(np.uint8)))
        soft.put(cv, h, x, y, (i-1)*14)


# (slug, act, words or "", hats, extra)
ITEMS = [
 ("i_nuzzle", "nuzzle", "", None, "hearts"),
 ("i_nuzzle_love", "nuzzle", "love *you*", None, "hearts"),
 ("i_cheek_squish", "cheek_squish", "", None, "hearts"),
 ("i_squish_bestie", "cheek_squish", "*bestie*", None, "hearts"),
 ("i_rock_hug", "rock_hug", "", None, "hearts"),
 ("i_rock_hug_text", "rock_hug", "*hugs*", None, "hearts"),
 ("i_kiss", "kiss", "", None, "kiss"),
 ("i_kiss_mwah", "kiss", "*mwah*", None, "kiss"),
 ("i_snuggle_sleep", "snuggle_sleep", "", None, "zzz"),
 ("i_snuggle_gn", "snuggle_sleep", "good *night*", None, "zzz"),
 ("i_headpat", "headpat", "", None, "hearts"),
 ("i_headpat_good", "headpat", "good *job*", None, "sparkle"),
 ("i_boop", "boop", "", None, "hearts"),
 ("i_boop_text", "boop", "*boop*", None, "hearts"),
 ("i_bounce_hug", "bounce_hug", "", None, "hearts"),
 ("i_bounce_hug_yay", "bounce_hug", "*yay!*", None, "sparkle"),
 ("i_xmas_nuzzle", "nuzzle", "merry *christmas*", "santa", "hearts"),
 ("i_xmas_rock", "rock_hug", "", "santa", "snow"),
 ("i_xmas_kiss", "kiss", "*mistletoe?*", "santa", "kiss"),
 ("i_xmas_snuggle", "snuggle_sleep", "cozy *christmas*", "santa", "zzz"),
 ("i_miss_you_nuzzle", "nuzzle", "missed *you*", None, "hearts"),
 ("i_thank_you_squish", "cheek_squish", "thank *you*", None, "hearts"),
 ("i_sorry_hug", "rock_hug", "*sorry*", None, "hearts"),
 ("i_im_here", "headpat", "i'm *here*", None, "hearts"),
 ("i_ily_kiss", "kiss", "*ily*", None, "kiss"),
 ("i_couple", "cheek_squish", "my *person*", None, "hearts"),
 ("i_nye_kiss", "kiss", "*2027* kiss", None, "kiss"),
 ("i_comfort", "rock_hug", "it's *ok*", None, "hearts"),
 ("i_cozy_cuddles", "snuggle_sleep", "*cuddles*", None, "hearts"),
 ("i_happy_bounce", "bounce_hug", "so *happy*", None, "sparkle"),
]
TAGS = {
 "i_nuzzle":"nuzzle, cuddle, snuggle, love, couple, cute cats, hearts, affection",
 "i_nuzzle_love":"love you, nuzzle, cuddle, i love you, couple, hearts, snuggle, affection",
 "i_cheek_squish":"cheek to cheek, squish, cuddle, love, couple, hearts, besties, snuggle",
 "i_squish_bestie":"bestie, best friend, bff, squish, cuddle, friends, hearts, besties",
 "i_rock_hug":"hug, hugs, cuddle, rocking, love, comfort, snuggle, hearts",
 "i_rock_hug_text":"hugs, hug, sending hugs, cuddle, comfort, love, snuggle, hearts",
 "i_kiss":"kiss, kisses, peck, love, couple, blush, hearts, smooch",
 "i_kiss_mwah":"mwah, kiss, kisses, love, couple, hearts, smooch, xoxo",
 "i_snuggle_sleep":"snuggle, sleeping, cuddle, sleep, cozy, nap, couple, zzz",
 "i_snuggle_gn":"good night, goodnight, snuggle, sleep, cuddle, cozy, bedtime, zzz",
 "i_headpat":"head pat, headpat, pat pat, good kitty, cute, love, affection, happy",
 "i_headpat_good":"good job, head pat, proud of you, pat pat, well done, praise, sparkle, happy",
 "i_boop":"boop, nose boop, cute, love, playful, couple, hearts, aww",
 "i_boop_text":"boop, nose boop, playful, love, cute, hearts, couple, aww",
 "i_bounce_hug":"hug, bounce, happy, excited, cuddle, love, friends, yay",
 "i_bounce_hug_yay":"yay, hug, bounce, excited, happy, celebrate, friends, sparkle",
 "i_xmas_nuzzle":"merry christmas, christmas, nuzzle, cuddle, santa hat, love, xmas, couple",
 "i_xmas_rock":"christmas hug, christmas, hug, santa hat, snow, cuddle, xmas, holidays",
 "i_xmas_kiss":"mistletoe, christmas kiss, kiss, santa hat, christmas, couple, love, xmas",
 "i_xmas_snuggle":"cozy christmas, christmas, snuggle, sleep, santa hat, cozy, xmas, holidays",
 "i_miss_you_nuzzle":"missed you, miss you, nuzzle, cuddle, reunion, love, hearts, snuggle",
 "i_thank_you_squish":"thank you, thanks, cuddle, squish, grateful, love, hearts, ty",
 "i_sorry_hug":"sorry, im sorry, hug, apology, comfort, cuddle, forgive me, love",
 "i_im_here":"im here for you, here for you, comfort, head pat, support, care, love, hug",
 "i_ily_kiss":"ily, i love you, kiss, love you, couple, hearts, blush, smooch",
 "i_couple":"my person, couple, love, cheek to cheek, cuddle, soulmate, hearts, together",
 "i_nye_kiss":"new years kiss, midnight kiss, 2027, nye, kiss, couple, happy new year, love",
 "i_comfort":"its ok, it's okay, comfort, hug, support, there there, cuddle, care",
 "i_cozy_cuddles":"cuddles, cozy, snuggle, sleep, cuddle, couple, warm, hearts",
 "i_happy_bounce":"so happy, happy, hug, bounce, excited, friends, joy, sparkle",
}


def build(slug, act, words, hat, extra):
    u = 195
    mx, tx = 345, 735
    txt = None
    if words:
        txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); soft.text(txt, words, 1140, size=118)
    frames = []
    for f in range(NF):
        cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        m, o, c = pair_state(act, f)
        if extra == "snow": G6.plays(cv, "snow_fall", f)
        draw(cv, "mochi", mx, m, u, hat)
        draw(cv, "toast", tx, o, u, hat)
        cy = Y0-u*1.25 if act != "snuggle_sleep" else Y0-u*0.9
        if extra in ("hearts", "snow"): heart_pops(cv, f, 540, cy, 3, 1.25)
        elif extra == "kiss": heart_pops(cv, f, 540, cy, 2, 1.6)
        elif extra == "zzz": G3.particles(cv, "zzz_up", f, Y0+60); heart_pops(cv, f, 480, cy, 1, 0.8)
        elif extra == "sparkle": G3.particles(cv, "sparkle_twinkle", f, Y0-40)
        if txt is not None: cv.alpha_composite(G6.text_frame(txt, f))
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
