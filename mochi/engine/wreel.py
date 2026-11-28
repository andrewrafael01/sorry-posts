"""World reels v2 (full animation): Mochi & Toast living inside illustrated rooms.
beat = (caption, room, cats, sub)   cats = [(spec, spot), ...]  spec = scenes.py vocabulary, spot = world_rooms.SPOTS[room] key
Animation: cats hop between spots and bounce in from off-screen (squash & stretch), line boil on the cats,
word-by-word caption pops, whip-pan between rooms, camera glide/push, foreground parallax, dust in the window
light, lamp flicker, weather in windows, sound effects on every action. House font kept (Gaegu ink + *pink*)."""
import sys, os, math, random, subprocess, wave
import numpy as np, cv2
from PIL import Image
from reel import Spr, ease_out_back, ease_io, clamp, RW, RH, FPS
import soft
from soft import text, heart, sparkle, PINK
import scenes as S
import world as Wd
from world_rooms import SPOTS, WINDOWS
from mreel import hl, mk, music, blit, OPEN
OUT = "/tmp/claude-0/cats/mochi/reels"; os.makedirs(OUT, exist_ok=True)
INKC = (42, 34, 50); GREYC = (120, 110, 140)
GY0, U0 = 1220, 190
CAP_Y, SEND_Y = 400, 1665      # CAP_Y = first-line baseline; keeps text inside the 4:5 feed crop (y 285-1635) and below IG's header
END = "follow so we can send\n*you* one tomorrow"   # specific payoff beats a generic "follow for more"
NBOIL, BOIL_EVERY = 3, 4                      # 3 hand-redrawn outline variants, swapped every 4 frames (~7.5 fps)
PARALLAX = {"living": 1.035, "living_xmas": 1.035, "entry": 1.03}
LAMPS = {"bedroom": (900, 850, 520), "living": (70, 790, 420), "living_xmas": (70, 790, 420)}
DUSTY = {"living", "kitchen", "nook_day", "nook_sunset", "entry"}
SR = 44100

# ---- line boil: offset the stroke seed of every cat outline
_outline = soft.Art.outline
BOIL = [0]
def _boil_outline(self, mask, w, seed, var=0.36, jit=None):
    return _outline(self, mask, w, seed+BOIL[0]*101, var, jit)
soft.Art.outline = _boil_outline


# ---------------------------------------------------------------- captions
def _halo(lay, r):
    a = np.asarray(lay)[..., 3]
    halo = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))), (0, 0), 2.5)
    sh = np.roll(cv2.GaussianBlur(halo, (0, 0), 10).astype(np.float32)/255*0.25, 8, axis=0)
    hal = halo.astype(np.float32)/255
    ink = np.asarray(lay).astype(np.float32)/255
    col = np.zeros((RH, RW, 3), np.float32); al = np.zeros((RH, RW), np.float32)
    for c, aa in (((60/255, 40/255, 50/255), sh), ((1, 251/255, 244/255), hal)):
        col = col*(1-aa[..., None])+np.array(c, np.float32)*aa[..., None]; al = al*(1-aa)+aa
    col = col*(1-ink[..., 3:4])+ink[..., :3]*ink[..., 3:4]; al = al*(1-ink[..., 3])+ink[..., 3]
    out = np.zeros((RH, RW, 4), np.float32); out[..., :3] = col; out[..., 3] = al
    return out


def _crop(out, ax, ay, box=None):
    if box is None:
        ys, xs = np.nonzero(out[..., 3] > 0.004)
        box = (xs.min(), ys.min(), xs.max()+1, ys.max()+1)
    x0, y0, x1, y1 = box
    return mk(np.ascontiguousarray(out[y0:y1, x0:x1]), (ax-x0, ay-y0))


def halo_spr(t, y, size=92, sub=False):
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    yb = text(lay, t, y, size, fname="patrick", col=GREYC) if sub else text(lay, hl(t), y, size, col=INKC)
    s = _crop(_halo(lay, 21 if sub else 27), RW/2, y); s.ay = y
    return s, yb


def _runs(mask, gap):
    idx = np.nonzero(mask)[0]
    if not len(idx): return []
    out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i-out[-1][1] > gap: out.append([i, i])
        else: out[-1][1] = i
    return [(a, b+1) for a, b in out]


def words_bottom(words):
    """lowest ink row of the caption (measured, not guessed)"""
    return max(w["bot"] for w in words)+14 if words else CAP_Y+120


def caption_words(t, y, size):
    """split a rendered caption into per-word sprites (keeps exact layout)"""
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    text(lay, hl(t), y, size, col=INKC, maxw=1000)
    ink = np.asarray(lay)
    full = _halo(lay, 27)
    a = ink[..., 3] > 30
    bands = _runs(a.any(1), int(size*0.3))
    lines = [ln for ln in t.split("\n") if ln.strip()]
    if len(bands) != len(lines) and len(lines) > 1:  # lines touch (quotes, commas): cut at the emptiest rows
        rows = a.sum(1); ys = np.nonzero(rows)[0]; y0_, y1_ = ys.min(), ys.max()+1; span = y1_-y0_
        cuts = [y0_]
        for k_ in range(1, len(lines)):
            c_ = y0_+span*k_/len(lines); w_ = int(span/len(lines)*0.3)
            lo, hi = int(c_-w_), int(c_+w_)
            cuts.append(lo+int(np.argmin(rows[lo:hi])))
        cuts.append(y1_)
        bands = []
        for q0, q1 in zip(cuts[:-1], cuts[1:]):
            yy_ = np.nonzero(rows[q0:q1])[0]
            bands.append((q0+yy_.min(), q0+yy_.max()+1))
    words = []
    for bi_, (r0, r1) in enumerate(bands):
        top = 0 if bi_ == 0 else (bands[bi_-1][1]+r0)//2
        bot = RH if bi_ == len(bands)-1 else (r1+bands[bi_+1][0])//2
        segs = _runs(a[r0:r1].any(0), 2)
        want = len(lines[bi_].split()) if len(bands) == len(lines) else None
        if want:  # merge the smallest gaps until we have exactly one segment per word
            while len(segs) > want:
                g = min(range(len(segs)-1), key=lambda q: segs[q+1][0]-segs[q][1])
                segs[g:g+2] = [(segs[g][0], segs[g+1][1])]
        else:
            segs = _runs(a[r0:r1].any(0), int(size*0.2))
        for si, (c0, c1) in enumerate(segs):
            left = 0 if si == 0 else (segs[si-1][1]+c0)//2
            right = RW if si == len(segs)-1 else (c1+segs[si+1][0])//2
            reg = full[top:bot, left:right]
            ys, xs = np.nonzero(reg[..., 3] > 0.004)
            if not len(xs): continue
            box = (left+xs.min(), top+ys.min(), left+xs.max()+1, top+ys.max()+1)
            cx, cy = (c0+c1)/2, (r0+r1)/2
            sub = ink[r0:r1, c0:c1]
            pink = bool(((sub[..., 0] > 200) & (sub[..., 1] < 170) & (sub[..., 3] > 120)).sum() > 30)
            words.append(dict(s=_crop(full, cx, cy, box), x=cx, y=cy, pink=pink, bot=int(np.nonzero(a.any(1))[0].max())))
    return words


# ---------------------------------------------------------------- cats
def cat_spr(spec, spot, blink=False, boil=0):
    x, y, u = spot
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    BOIL[0] = boil
    try: S.draw(lay, spec, GY0, U0, zz=False, blink=blink)
    finally: BOIL[0] = 0
    k = u/U0
    bb = lay.getbbox(); im = lay.crop(bb)
    im = im.resize((max(1, int(im.width*k)), max(1, int(im.height*k))), Image.LANCZOS)
    arr = np.asarray(im).astype(np.float32)/255.0; arr[..., :3] *= arr[..., 3:4]
    return mk(arr, ((540-bb[0])*k, (GY0-bb[1])*k))


def shadow_spr(w, k):
    a = np.zeros((80, int(w*1.1)+40), np.float32)
    cv2.ellipse(a, (a.shape[1]//2, 40), (int(w*0.45), int(14*k)), 0, 0, 360, 1, -1)
    a = cv2.GaussianBlur(a, (0, 0), 7)*0.22
    arr = np.zeros((*a.shape, 4), np.float32); arr[..., :3] = np.array((60, 40, 50), np.float32)/255*a[..., None]; arr[..., 3] = a
    return mk(arr, (a.shape[1]/2, 40))


SOLO = ("m", "t", "mbox", "tbox", "mbowl", "tbowl", "mdoor", "tdoor", "mh", "th", "mp", "tp", "mpl", "tpl", "mb", "tb", "mthink", "tthink", "mwin", "twin", "ms", "ts")
def ident(kind): return kind[0] if kind in SOLO else None


def camera(cl):
    if not cl: return (1.0, RW/2, RH/2)
    z = 1.0 if max(c["spot"][1] for c in cl) > 1380 else 1.2
    xs = [c["spot"][0] for c in cl]; ys = [c["spot"][1]-0.9*c["spot"][2] for c in cl]
    return (z, sum(xs)/len(xs), sum(ys)/len(ys))


def cam_matrix(z, fx, fy, ty=1080):
    ox = RW/2-z*fx; oy = ty-z*fy
    ox = min(0, max(RW-z*RW, ox)); oy = min(0, max(RH-z*RH, oy))
    return np.float32([[z, 0, ox], [0, z, oy]])


def rgb(im): return np.asarray(im.convert("RGB")).astype(np.float32)
def fg_arr(im):
    a = np.asarray(im).astype(np.float32)/255.0; a[..., :3] *= a[..., 3:4]; return a


def soundtrack(path, dur, seed, events):
    import mskit
    music(path, dur, seed)
    with wave.open(path) as w: y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)/32767
    y *= 0.55
    rng = random.Random(seed)
    for t0, kind, g in events:
        s = mskit.sfx(kind, rng)*g; i0 = int(t0*SR)
        if i0 >= len(y) or i0 < 0: continue
        e = min(len(y), i0+len(s)); y[i0:e] += s[:e-i0]
    y = y/max(1.0, np.max(np.abs(y))/0.9)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes())


def hop_shape(p):
    """(sx, sy, lift 0..1) along a hop, p in [0,1]: anticipation squash, stretch in the air, landing squash"""
    if p < 0.14: q = math.sin(p/0.14*math.pi/2); return 1+0.12*q, 1-0.14*q, 0
    if p < 0.86: q = (p-0.14)/0.72; return 0.93, 1.09, math.sin(q*math.pi)
    q = (p-0.86)/0.14; return 1+0.13*(1-q*0.4), 1-0.15*(1-q*0.4), 0


def build(idx, name, beats, preview=False, fname=None):
    fname = fname or f"{idx+1:03d}_w_{name}"
    path = f"{OUT}/{fname}.mp4"
    T = []; t = 0.0
    opts = [b[4] if len(b) > 4 else {} for b in beats]   # optional 5th element: {"d": seconds}
    beats = [b[:4] for b in beats]
    for i, (txt, room, cats, sub) in enumerate(beats):
        n = len(txt.split())
        d = 1.6+0.09*n+(0.6 if sub else 0)+(0.2 if i == 0 else 0)
        if i == len(beats)-1: d = max(d, 2.8)+0.4
        if "d" in opts[i]: d = opts[i]["d"]
        if i == len(beats)-1: d = max(d, 3.6)   # room for the follow line
        T.append((t, t+d)); t += d
    DUR = t+0.2
    rooms = {}
    for _, room, _, _ in beats:
        if room not in rooms:
            bg, fg = Wd.room(room); f = fg_arr(fg)
            rooms[room] = (rgb(bg), f, f[..., 3].max() > 0.01)
    cache = {}
    def cs(spec, spot, blink=False, boil=0):
        key = (spec, spot, blink, boil)
        if key not in cache: cache[key] = cat_spr(spec, spot, blink, boil)
        return cache[key]
    ev = []                      # (time, sfx, gain)
    B = []; prev_pos = {}; prev_room = None
    for i, (txt, room, cats, sub) in enumerate(beats):
        t0 = T[i][0]
        cut = i == 0 or room != prev_room
        if cut and i > 0: ev.append((t0-0.08, "whoosh", 0.8))
        words = caption_words(txt, CAP_Y, 92 if txt.count("\n") < 2 else 84)
        for j, w in enumerate(words):
            if w["pink"]: ev.append((t0+0.05+0.07*j, "blip", 0.5))
        if sub and len(sub) > 30 and "\n" not in sub:
            ws = sub.split(); h_ = len(ws)//2; sub = " ".join(ws[:h_])+"\n"+" ".join(ws[h_:])
        low = any(SPOTS[room][sp][1] > 1500 for _, sp in cats)
        sl = halo_spr(sub, words_bottom(words)+16+int(60*1.25*0.8), 60, sub=True)[0] if sub else None
        cl = []; cur_pos = {}
        for ci, (spec, sp) in enumerate(cats):
            spot = SPOTS[room][sp]
            kind = S.parse(spec)[0][0]; who = ident(kind)
            for bo in range(NBOIL):
                cs(spec, spot, False, bo)
                if kind in OPEN: cs(spec, spot, True, bo)
            move = None; pop = True
            if who and not cut:
                if who in prev_pos and prev_pos[who][0] != spot:
                    move = ("hop", prev_pos[who][0]); pop = False
                elif who in prev_pos and prev_pos[who][1] == spec:
                    pop = False
                elif who in prev_pos:
                    move = ("react", None); pop = False
                elif not prev_pos.get("duo"):
                    side = -260 if spot[0] < RW/2 else RW+260
                    move = ("walk", (side, spot[1], spot[2])); pop = False
            if who: cur_pos[who] = (spot, spec)
            else: cur_pos["duo"] = True
            fxk = S.parse(spec)[1]
            st = t0+0.05+0.12*ci
            if move and move[0] == "hop": ev += [(st, "boing", 0.7), (st+0.55, "thud", 0.5)]
            elif move and move[0] == "walk": ev += [(st+0.21*h, "pop", 0.3) for h in range(4)]
            elif pop: ev.append((st, "pop", 0.6))
            if fxk == "hearts" or ":love" in spec: ev.append((st+0.4, "chime", 0.6))
            if fxk == "sparkles": ev.append((st+0.3, "chime", 0.5))
            if fxk == "bang" or ":shock" in spec: ev.append((st+0.15, "ding", 0.5))
            if ":cry" in spec: ev.append((st+0.3, "sad", 0.8))
            cl.append(dict(spec=spec, spot=spot, kind=kind, fx=fxk, pop=pop, move=move, delay=0.12*ci,
                           blinky=kind in OPEN, sleep=":sleep" in spec, sh=shadow_spr(cs(spec, spot).arr.shape[1]*0.8, spot[2]/U0)))
        prev_pos = cur_pos; prev_room = room
        bottom = words_bottom(words) if sl is None else int(sl.ay-sl.a[1]+sl.arr.shape[0])
        B.append(dict(t0=t0, t1=T[i][1], words=words, sl=sl, bottom=bottom, room=room, cats=cl, cut=cut, cam=camera(cl)))
    rr = random.Random(idx)
    hearts = [Spr(heart(48+8*i, PINK, seed=i)) for i in range(3)]
    spk = [Spr(sparkle(36+10*i, (255, 214, 90), i)) for i in range(3)]
    zl = [halo_spr("z", 0, s)[0] for s in (60, 48, 38)]
    bang = halo_spr("!!", 0, 80)[0]
    endl = halo_spr(END, B[-1]["bottom"]+14+int(62*1.25*0.8), 62)[0]
    flakes = [(rr.uniform(0, 1), rr.uniform(0, 1), rr.uniform(4, 8), rr.uniform(0.06, 0.14), rr.uniform(0, 6)) for _ in range(60)]
    dust = [(rr.uniform(80, 1000), rr.uniform(250, 1500), rr.uniform(1.6, 3.6), rr.uniform(0, 6.3), rr.uniform(0.15, 0.4)) for _ in range(34)]
    glow = {}
    for rm, (lx, ly, lr) in LAMPS.items():
        if rm not in rooms: continue
        yy, xx = np.mgrid[0:RH, 0:RW].astype(np.float32)
        glow[rm] = (np.clip(1-np.sqrt((xx-lx)**2+(yy-ly)**2)/lr, 0, 1)**2)[..., None]*np.array((255, 214, 150), np.float32)
    ev.append((DUR-1.8, "blip", 0.4))
    soundtrack(f"{OUT}/_w{idx}.wav", DUR, idx, ev)
    cmds = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{RW}x{RH}", "-r", str(FPS), "-i", "-",
            "-i", f"{OUT}/_w{idx}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", path]
    pr = subprocess.Popen(cmds, stdin=subprocess.PIPE)
    NF = int(DUR*FPS)
    prev_frames = {int((T[i][0]+min(1.2, (T[i][1]-T[i][0])*0.7))*FPS) for i in range(len(T))}
    last_scene = None; last_bi = -1; held = None
    for fi in range(NF):
        t = fi/FPS
        bi = max(i for i in range(len(B)) if B[i]["t0"] <= t or i == 0)
        if bi != last_bi: held = last_scene; last_bi = bi
        b = B[bi]; a = t-b["t0"]
        boil = (fi//BOIL_EVERY) % NBOIL
        bg, fg, has_fg = rooms[b["room"]]
        fr = bg.copy()
        if b["room"] in glow:
            fr += glow[b["room"]]*(0.05+0.03*math.sin(t*7.1)*math.sin(t*2.3))
        wx0, wy0, wx1, wy1, sky = WINDOWS.get(b["room"], (0, 0, 0, 0, None))
        if sky in ("snow", "rain"):
            for fx_, fy_, r_, v, ph in flakes:
                xx = wx0+fx_*(wx1-wx0)+12*math.sin(t*0.9+ph)
                if sky == "snow":
                    yy = wy0+((fy_+v*t) % 1)*(wy1-wy0); cv2.circle(fr, (int(xx), int(yy)), int(r_), (250, 252, 255), -1, cv2.LINE_AA)
                else:
                    yy = wy0+((fy_+v*4*t) % 1)*(wy1-wy0); cv2.line(fr, (int(xx), int(yy)), (int(xx-5), int(yy+26)), (226, 236, 250), 3, cv2.LINE_AA)
        if b["room"] in DUSTY:
            ov = fr.copy()
            for x0, y0, r_, ph, v in dust:
                xx = x0+30*math.sin(t*v+ph); yy = y0-((t*36*v+ph*80) % 300)+150
                cv2.circle(ov, (int(xx), int(yy)), max(1, int(r_*(0.8+0.4*math.sin(t*1.7+ph*3)))), (255, 246, 222), -1, cv2.LINE_AA)
            fr = cv2.addWeighted(fr, 0.6, ov, 0.4, 0)
        # cats
        for ci, c in enumerate(b["cats"]):
            x, y, u = c["spot"]; k = u/U0
            ca = a-c["delay"]
            sx = sy = 1.0; dy = 0.0; rot = 0.0; sc = 1.0; px, py, pu = x, y, u
            br = 1+0.014*math.sin(t*2.6+ci)
            mv = c["move"]
            if mv and mv[0] == "hop":
                (fx0, fy0, fu0) = mv[1]; p = clamp(ca/0.55)
                e = ease_io(p); px = fx0+(x-fx0)*e; py = fy0+(y-fy0)*e; pu = fu0+(u-fu0)*e
                sx, sy, lift = hop_shape(p)
                dy = lift*(110+0.35*math.hypot(x-fx0, y-fy0))*k
                if ca > 0.55:
                    q = ca-0.55; w_ = math.exp(-q*7)*math.sin(q*26)*0.06; sx, sy = 1+w_, 1-w_
                if 0 < p < 1: rot = (8 if x > fx0 else -8)*math.sin(p*math.pi)
            elif mv and mv[0] == "walk":
                fx0 = mv[1][0]; p = clamp(ca/0.85)
                px = fx0+(x-fx0)*ease_io(p)
                if p < 1:
                    hp = (p*4) % 1
                    dy = abs(math.sin(hp*math.pi))*40*k*(1-p*0.3)
                    sx, sy = 1+0.06*math.cos(hp*2*math.pi), 1-0.06*math.cos(hp*2*math.pi)
                    rot = 5*math.sin(p*8*math.pi)
                else:
                    q = ca-0.85; w_ = math.exp(-q*7)*math.sin(q*24)*0.05; sx, sy = 1+w_, 1-w_
            elif mv and mv[0] == "react":
                w_ = math.exp(-ca*8)*math.sin(ca*30)*0.09 if ca > 0 else 0
                sx, sy = 1+w_, 1-w_
            elif c["pop"]:
                if ca < 0: continue
                sc = 0.5+0.5*ease_out_back(clamp(ca/0.42), 2.2)
                w_ = math.exp(-ca*6)*math.sin(ca*22)*0.08; sx, sy = 1-w_, 1+w_
            sp = c["spec"]
            if bi == 0 and a < 0.5: dy += math.sin(clamp(a/0.5)*math.pi)*50*k
            if ":shock" in sp and 0 < ca < 0.45: dy += math.sin(ca/0.45*math.pi)*70*k; sy *= 1+0.08*math.sin(ca/0.45*math.pi)
            if ":love" in sp: dy += abs(math.sin(a*3.4+ci))*10*k
            if "sparkle" in sp: dy += abs(math.sin(a*math.pi*1.4+ci))*30*k
            if ":cry" in sp: rot += 1.4*math.sin(t*26)
            if ":smug" in sp: rot += 4*math.sin(t*1.1+ci)
            if c["kind"] == "hug": rot += 2.2*math.sin(a*2.0)
            elif c["kind"] in ("m", "t") and not mv: rot += 1.4*math.sin(t*1.3+ci)
            if c["sleep"]: br = 1+0.024*math.sin(t*1.6+ci)
            blink = c["blinky"] and ((t+bi*0.7+ci*1.1) % 3.3) > 3.12 and a > 0.6
            spr = cs(sp, c["spot"], blink, boil)
            ks = pu/u; lift = clamp(dy/(150*k))
            blit(fr, c["sh"], px, py+4, sc*ks*(1-0.45*lift), alpha=1-0.5*lift)
            blit(fr, spr, px, py-dy, sc*ks*sx*br, sc*ks*sy*(2-br), rot)
        if has_fg and b["room"] not in PARALLAX:
            fr = fg[..., :3]*255+fr*(1-fg[..., 3:4])
        # fx
        for ci, c in enumerate(b["cats"]):
            x, y, u = c["spot"]; k = u/U0; top = y-2.0*u; ca = a-c["delay"]-(0.55 if c["move"] and c["move"][0] != "react" else 0)
            if c["fx"] == "hearts" or (":love" in c["spec"] and c["kind"] == "hug"):
                for j in range(10):
                    cc = ca-0.2-j*0.28
                    if cc < 0 or cc > 2.6: continue
                    hx = x+((j*137) % 360-180)*k; hy = top-80*cc
                    blit(fr, hearts[j % 3], hx+16*math.sin(cc*2+j), hy, (0.5+0.45*ease_out_back(clamp(cc/0.3)))*k, rot=10*math.sin(cc*2+j), alpha=clamp(cc/0.2)*clamp((2.6-cc)/0.7))
            if c["fx"] == "sparkles":
                for j, (qx, qy) in enumerate([(-200, -40), (210, 0), (150, -180), (-140, -220)]):
                    ph = t*2.4+j*1.7
                    blit(fr, spk[j % 3], x+qx*k, top+qy*k+80*k, (0.7+0.25*math.sin(ph))*k, rot=t*25+j*40, alpha=(0.55+0.45*math.sin(ph))*clamp(ca/0.3))
            if c["fx"] == "bang" and ca > 0:
                blit(fr, bang, x+120*k, top+20*k+6*math.sin(t*20)*math.exp(-ca*3), (0.4+0.6*ease_out_back(clamp(ca/0.3), 2.5))*k, rot=-12)
            if c["sleep"]:
                for j in range(3):
                    cc = (t*0.6+j/3) % 1
                    blit(fr, zl[j], x+130*k+50*cc*k, top+120*k-130*cc*k, k, alpha=math.sin(math.pi*cc))
        # camera
        cz, cx, cy = b["cam"]
        if bi > 0 and not b["cut"]:
            pz, qx, qy = B[bi-1]["cam"]; e = ease_io(a/0.7)
            cz, cx, cy = pz+(cz-pz)*e, qx+(cx-qx)*e, qy+(cy-qy)*e
        z = cz*(1+0.025*ease_io(a/max(0.1, b["t1"]-b["t0"])))
        if b["cut"] and bi > 0: z *= 1+0.04*(1-ease_io(a/0.45))
        if z > 1.0005:
            fr = cv2.warpAffine(fr, cam_matrix(z, cx, cy), (RW, RH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if has_fg and b["room"] in PARALLAX:
            zf = z*PARALLAX[b["room"]]
            f2 = cv2.warpAffine(fg, cam_matrix(zf, cx, cy), (RW, RH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
            fr = f2[..., :3]*255+fr*(1-f2[..., 3:4])
        # whip pan between rooms
        if b["cut"] and bi > 0 and a < 0.32 and held is not None:
            e = ease_io(a/0.32); off = int(e*RW)
            comp = np.empty_like(fr)
            comp[:, :RW-off] = held[:, off:]; comp[:, RW-off:] = fr[:, :off]
            kb = int(1+90*math.sin(math.pi*e))
            fr = cv2.blur(comp, (kb, 1)) if kb > 2 else comp
        if bi < len(B)-1 and b["t1"]-t < 1.5/FPS: last_scene = fr.copy()
        # captions: word-by-word pop, highlighted words keep a little wiggle
        for bb in B:
            a2, b2 = t-bb["t0"], bb["t1"]-t
            if a2 < 0 or b2 < -0.01: continue
            out_e = 1 if bb is B[-1] else ease_io(b2/0.22)
            for j, w in enumerate(bb["words"]):
                wa = a2-0.03-0.07*j
                if wa < 0: continue
                s_ = 0.35+0.65*ease_out_back(clamp(wa/0.3), 2.4); r_ = 0.0
                if w["pink"] and wa > 0.3: s_ *= 1+0.04*math.sin(wa*6); r_ = 3*math.sin(wa*4)
                blit(fr, w["s"], w["x"], w["y"]+16*(1-ease_io(wa/0.25))-(1-out_e)*20, s_, rot=r_, alpha=clamp(wa/0.1)*out_e)
            if bb["sl"] is not None:
                c2 = a2-0.6
                if c2 > 0: blit(fr, bb["sl"], RW/2, bb["sl"].ay+18*(1-ease_io(c2/0.35)), alpha=ease_io(c2/0.35)*out_e)
        if DUR-t < 2.2:
            c3 = 2.2-(DUR-t)
            blit(fr, endl, RW/2, endl.ay+14*(1-ease_io(c3/0.4)), 0.9+0.1*ease_out_back(clamp(c3/0.4)), alpha=ease_io(c3/0.3))
        out = np.clip(fr, 0, 255).astype(np.uint8)
        if fi == int(1.2*FPS): os.makedirs(f"{OUT}/covers", exist_ok=True); Image.fromarray(out).save(f"{OUT}/covers/{fname}.jpg", quality=92)
        if preview and fi in prev_frames: Image.fromarray(out).save(f"{OUT}/_wp{idx}_{fi:03d}.jpg", quality=88)
        pr.stdin.write(out.tobytes())
    pr.stdin.close(); pr.wait(); os.remove(f"{OUT}/_w{idx}.wav")
    subprocess.run(["sh", "/tmp/claude-0/cats/mochi/normalize.sh", path], check=True)
    return path, DUR


if __name__ == "__main__":
    from content_w import WORLD
    sel = sys.argv[1:]
    for i, (name, cap, beats) in enumerate(WORLD):
        if sel and str(i) not in sel and name not in sel: continue
        for f in os.listdir(OUT):
            if f.startswith(f"_wp{500+i}_"): os.remove(f"{OUT}/{f}")
        p, d = build(500+i, name, beats, preview=True); print("wreel", i, name, round(d, 1), flush=True)
