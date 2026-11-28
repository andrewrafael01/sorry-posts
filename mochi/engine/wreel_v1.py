"""World reels: Mochi & Toast living inside illustrated rooms.
beat = (caption, room, cats, sub)   cats = [(spec, spot), ...]  spec = scenes.py vocabulary, spot = world_rooms.SPOTS[room] key
Captions keep the house font (Gaegu ink + *pink* highlight) with a cream halo so they read over any room."""
import sys, os, math, random, subprocess
import numpy as np, cv2
from PIL import Image
import reel as R
from reel import Spr, ease_out_back, ease_io, clamp, RW, RH, FPS
from soft import text, heart, sparkle, PINK
import scenes as S
import world as Wd
from world_rooms import SPOTS, WINDOWS
from mreel import hl, mk, music, blit, OPEN
OUT = "/tmp/claude-0/cats/mochi/reels"; os.makedirs(OUT, exist_ok=True)
INKC = (42, 34, 50); GREYC = (120, 110, 140)
GY0, U0 = 1220, 190
CAP_Y = 150
SEND_Y = 1665
END = "follow for a new one every day"


def halo_spr(t, y, size=92, sub=False):
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    yb = text(lay, t, y, size, fname="patrick", col=GREYC) if sub else text(lay, hl(t), y, size, col=INKC)
    a = np.asarray(lay)[..., 3]
    r = 27 if not sub else 21
    halo = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))), (0, 0), 2.5)
    out = np.zeros((RH, RW, 4), np.float32)
    sh = np.roll(cv2.GaussianBlur(halo, (0, 0), 10).astype(np.float32)/255*0.25, 8, axis=0)
    hal = halo.astype(np.float32)/255
    ink = np.asarray(lay).astype(np.float32)/255
    # composite: shadow < halo < ink (premultiplied)
    col = np.zeros((RH, RW, 3), np.float32); al = np.zeros((RH, RW), np.float32)
    for c, aa in (((60/255, 40/255, 50/255), sh), ((1, 251/255, 244/255), hal)):
        col = col*(1-aa[..., None])+np.array(c, np.float32)*aa[..., None]; al = al*(1-aa)+aa
    col = col*(1-ink[..., 3:4])+ink[..., :3]*ink[..., 3:4]; al = al*(1-ink[..., 3])+ink[..., 3]
    out[..., :3] = col; out[..., 3] = al
    ys, xs = np.nonzero(al > 0.004)
    y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    s = mk(np.ascontiguousarray(out[y0:y1, x0:x1]), (RW/2-x0, y-y0)); s.ay = y
    return s, yb


def cat_spr(spec, spot, blink=False):
    x, y, u = spot
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    S.draw(lay, spec, GY0, U0, zz=False, blink=blink)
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


def camera(cl):
    """frame the action: zoom toward cats that sit far back (couch, bed, counter)"""
    if not cl: return (1.0, RW/2, RH/2)
    z = 1.0 if max(c["spot"][1] for c in cl) > 1500 else 1.2
    xs = [c["spot"][0] for c in cl]; ys = [c["spot"][1]-0.9*c["spot"][2] for c in cl]
    return (z, sum(xs)/len(xs), sum(ys)/len(ys))


def cam_matrix(z, fx, fy, ty=1080):
    """point (fx,fy) lands at (RW/2, ty) at zoom z, clamped so the frame stays inside the room"""
    ox = RW/2-z*fx; oy = ty-z*fy
    ox = min(0, max(RW-z*RW, ox)); oy = min(0, max(RH-z*RH, oy))
    return np.float32([[z, 0, ox], [0, z, oy]])


def rgb(im): return np.asarray(im.convert("RGB")).astype(np.float32)


def fg_arr(im):
    a = np.asarray(im).astype(np.float32)/255.0; a[..., :3] *= a[..., 3:4]; return a


def build(idx, name, beats, preview=False):
    path = f"{OUT}/{idx+1:03d}_w_{name}.mp4"
    T = []; t = 0.0
    for i, (txt, room, cats, sub) in enumerate(beats):
        n = txt.count("\n")+1
        d = 1.7+0.3*(n-1)+(0.7 if sub else 0)+(0.3 if i == 0 else 0)
        if i == len(beats)-1: d = max(d, 2.6)+0.4
        T.append((t, t+d)); t += d
    DUR = t+0.2
    rooms = {}
    for _, room, _, _ in beats:
        if room not in rooms:
            bg, fg = Wd.room(room); rooms[room] = (rgb(bg), fg_arr(fg))
    cache = {}
    def cs(spec, spot, blink=False):
        key = (spec, spot, blink)
        if key not in cache: cache[key] = cat_spr(spec, spot, blink)
        return cache[key]
    B = []
    prev = {}
    for i, (txt, room, cats, sub) in enumerate(beats):
        n = txt.count("\n")+1
        tl, yb = halo_spr(txt, CAP_Y, 92 if n < 3 else 84)
        sl = halo_spr(sub, SEND_Y, 66, sub=True)[0] if sub else None
        cl = []
        for spec, sp in cats:
            spot = SPOTS[room][sp]
            kind = S.parse(spec)[0][0]
            cs(spec, spot)
            if kind in OPEN: cs(spec, spot, True)
            changed = prev.get(sp) != (room, spec)
            cl.append(dict(spec=spec, spot=spot, kind=kind, fx=S.parse(spec)[1], pop=changed or i == 0,
                           blinky=kind in OPEN, sleep=":sleep" in spec, sh=shadow_spr(cs(spec, spot).arr.shape[1]*0.8, spot[2]/U0)))
        prev = {sp: (room, spec) for spec, sp in cats}
        B.append(dict(t0=T[i][0], t1=T[i][1], tl=tl, sl=sl, room=room, cats=cl, cut=(i == 0 or beats[i-1][1] != room), txt=txt, cam=camera(cl)))
    rr = random.Random(idx)
    hearts = [Spr(heart(48+8*i, PINK, seed=i)) for i in range(3)]
    spk = [Spr(sparkle(36+10*i, (255, 214, 90), i)) for i in range(3)]
    zl = [halo_spr("z", 0, s)[0] for s in (60, 48, 38)]
    bang = halo_spr("!!", 0, 80)[0]
    endl = halo_spr(END, 1780, 50, sub=True)[0]
    flakes = [(rr.uniform(0, 1), rr.uniform(0, 1), rr.uniform(4, 8), rr.uniform(0.06, 0.14), rr.uniform(0, 6)) for _ in range(60)]
    music(f"{OUT}/_w{idx}.wav", DUR, idx)
    cmds = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{RW}x{RH}", "-r", str(FPS), "-i", "-",
            "-i", f"{OUT}/_w{idx}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", path]
    pr = subprocess.Popen(cmds, stdin=subprocess.PIPE)
    NF = int(DUR*FPS)
    prev_frames = {int(T[i][0]*FPS)+30 for i in range(len(T))}
    for fi in range(NF):
        t = fi/FPS
        bi = max(i for i in range(len(B)) if B[i]["t0"] <= t or i == 0)
        b = B[bi]; a = t-b["t0"]
        bg, fg = rooms[b["room"]]
        fr = bg.copy()
        # weather in the window (behind the cats)
        wx0, wy0, wx1, wy1, sky = WINDOWS.get(b["room"], (0, 0, 0, 0, None))
        if sky in ("snow", "rain"):
            for fx_, fy_, r_, v, ph in flakes:
                yy = wy0+((fy_+v*t) % 1)*(wy1-wy0); xx = wx0+fx_*(wx1-wx0)+12*math.sin(t*0.9+ph)
                if sky == "snow": cv2.circle(fr, (int(xx), int(yy)), int(r_), (250, 252, 255), -1, cv2.LINE_AA)
                else:
                    yy = wy0+((fy_+v*4*t) % 1)*(wy1-wy0); cv2.line(fr, (int(xx), int(yy)), (int(xx-5), int(yy+26)), (226, 236, 250), 3, cv2.LINE_AA)
        # cats
        for ci, c in enumerate(b["cats"]):
            x, y, u = c["spot"]; k = u/U0
            br = 1+0.014*math.sin(t*2.6+ci)
            sc = 1.0; dy = 0; rot = 0
            if c["pop"]: sc = 0.86+0.14*ease_out_back(clamp(a/0.4), 1.8)
            if bi == 0 and a < 0.5: dy += math.sin(clamp(a/0.5)*math.pi)*60*k
            sp = c["spec"]
            if "shock" in sp and a < 0.5: dy += math.sin(a/0.5*math.pi)*55*k
            if ":love" in sp: dy += abs(math.sin(a*3.4+ci))*10*k
            if "sparkle" in sp: dy += abs(math.sin(a*math.pi*1.25+ci))*28*k
            if ":cry" in sp: rot += 1.1*math.sin(t*26)
            if c["kind"] == "hug": rot += 2.0*math.sin(a*2.0)
            elif c["kind"] in ("m", "t"): rot += 1.4*math.sin(t*1.3+ci)
            if c["sleep"]: br = 1+0.022*math.sin(t*1.6+ci)
            blink = c["blinky"] and ((t+bi*0.7+ci*1.1) % 3.3) > 3.12 and a > 0.5
            blit(fr, c["sh"], x, y+4, sc*(1-0.3*clamp(dy/(60*k))) if dy else sc)
            blit(fr, cs(sp, c["spot"], blink), x, y-dy, sc*br, sc*(2-br), rot)
        # foreground (armrests, quilt)
        fr = fg[..., :3]*255+fr*(1-fg[..., 3:4])
        # fx
        for ci, c in enumerate(b["cats"]):
            x, y, u = c["spot"]; k = u/U0; top = y-2.0*u
            if c["fx"] == "hearts" or (":love" in c["spec"] and ci == 0 and c["kind"] == "hug"):
                for j in range(10):
                    t0 = 0.3+j*0.28; cc = a-t0
                    if cc < 0 or cc > 2.6: continue
                    hx = x+((j*137) % 360-180)*k; hy = top-80*cc
                    blit(fr, hearts[j % 3], hx+16*math.sin(cc*2+j), hy, (0.7+0.25*clamp(cc/0.3))*k, rot=10*math.sin(cc*2+j), alpha=clamp(cc/0.3)*clamp((2.6-cc)/0.7))
            if c["fx"] == "sparkles":
                for j, (px, py) in enumerate([(-200, -40), (210, 0), (150, -180), (-140, -220)]):
                    ph = t*2.4+j*1.7
                    blit(fr, spk[j % 3], x+px*k, top+py*k+80*k, (0.7+0.25*math.sin(ph))*k, rot=t*25+j*40, alpha=(0.55+0.45*math.sin(ph))*clamp(a/0.3))
            if c["fx"] == "bang":
                blit(fr, bang, x+120*k, top+20*k, (0.9+0.15*ease_out_back(clamp(a/0.3)))*k, rot=-12)
            if c["sleep"]:
                for j in range(3):
                    cc = (t*0.6+j/3) % 1
                    blit(fr, zl[j], x+130*k+50*cc*k, top+120*k-130*cc*k, k, alpha=math.sin(math.pi*cc))
        # camera: gentle push-in, small punch on a room cut
        cz, cx, cy = b["cam"]
        if bi > 0 and not b["cut"]:
            pz, px, py = B[bi-1]["cam"]; e = ease_io(a/0.6)
            cz, cx, cy = pz+(cz-pz)*e, px+(cx-px)*e, py+(cy-py)*e
        z = cz*(1+0.025*ease_io(a/max(0.1, b["t1"]-b["t0"])))
        if b["cut"] and bi > 0: z *= 1+0.035*(1-ease_io(a/0.35))
        if z > 1.0005:
            fr = cv2.warpAffine(fr, cam_matrix(z, cx, cy), (RW, RH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        # captions
        for bb in B:
            a2, b2 = t-bb["t0"], bb["t1"]-t
            if a2 < 0 or b2 < -0.01: continue
            first, last = bb is B[0], bb is B[-1]
            alt = (1 if first else ease_io(a2/0.25))*(1 if last else ease_io(b2/0.25))
            blit(fr, bb["tl"], RW/2, bb["tl"].ay+(0 if first else int(14*(1-ease_io(a2/0.25)))), alpha=alt)
            if bb["sl"] is not None:
                c2 = a2-0.35
                if c2 > 0: blit(fr, bb["sl"], RW/2, bb["sl"].ay, alpha=ease_io(c2/0.4)*(1 if last else ease_io(b2/0.3)))
        if DUR-t < 1.8: blit(fr, endl, RW/2, endl.ay, alpha=ease_io((1.8-(DUR-t))/0.4))
        out = np.clip(fr, 0, 255).astype(np.uint8)
        if fi == 12: os.makedirs(f"{OUT}/covers", exist_ok=True); Image.fromarray(out).save(f"{OUT}/covers/{idx+1:03d}_w_{name}.jpg", quality=92)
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
        p, d = build(500+i, name, beats, preview=True); print("wreel", i, name, round(d, 1), flush=True)
