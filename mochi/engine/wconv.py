"""Move the older white-background Reels into the world.
Each beat (txt, spec, sub) becomes (txt, room, [(spec, spot)...], sub):
window scenes -> window seat, door -> entryway, food bowl -> kitchen, sleeping -> bed,
duos are split into two cats so they keep their place and react between beats.
Output keeps the ORIGINAL filename so the posting queue picks it up unchanged."""
import sys, os
import scenes as S

BASES = ["living", "nook_day", "bedroom", "living", "nook_sunset", "kitchen", "entry", "nook_snow"]
# main / left / right spots per room
LAYOUT = {
    "living": ("rug", "rug_l", "rug_r"), "living_couch": ("couch", "couch_l", "couch_r"),
    "bedroom": ("rug", "rug_l", "rug_r"), "kitchen": ("floor", "floor_l", "floor_r"),
    "entry": ("floor", "floor", "floor_r"),
}
for sky in ("day", "snow", "night", "sunset", "rain"):
    LAYOUT[f"nook_{sky}"] = ("seat", "seat_l", "seat_r")


def base_room(beats, i):
    kinds = [S.parse(b[1])[0][0] for b in beats]
    for b in beats:
        p, _ = S.parse(b[1])
        if p[0] in ("mwin", "twin"): return f"nook_{p[2] if len(p) > 2 else 'day'}"
    txt = " ".join(b[0] for b in beats).lower()
    if any(k in ("tbowl", "mbowl") for k in kinds) or any(w in txt for w in ("eat", "food", "snack", "cookie", "fridge", "hungry", "coffee")): return "kitchen"
    if any(k in ("ss", "ms", "ts") for k in kinds) or any(w in txt for w in ("sleep", "2am", "3am", "night", "bed", "rest", "nap")): return "bedroom"
    if any(k in ("mdoor", "tdoor") for k in kinds) or any(w in txt for w in ("home", "door", "flight", "on my way", "see you")): return "entry"
    if any(w in txt for w in ("snow", "winter", "cold", "santa", "christmas", "december")): return "nook_snow"
    return BASES[i % len(BASES)]


def conv_beat(txt, spec, sub, base, couch=False):
    p, fx = S.parse(spec)
    hat = S.hatkind(spec)
    suf = (f"+{hat}" if hat else "")+(f"|{fx}" if fx else "")
    k = p[0]
    room = base
    lay = LAYOUT["living_couch" if (couch and base == "living") else base]
    M, L, R = lay
    if k in ("mwin", "twin"):
        sky = p[2] if len(p) > 2 else "day"
        return (txt, f"nook_{sky}", [(f"{k[0]}:{p[1]}{suf}", "seat")], sub)
    if k in ("mdoor", "tdoor"):
        return (txt, "entry", [(f"{k[0]}:{p[1]}{suf}", "door")], sub)
    if k in ("tbowl", "mbowl"):
        return (txt, "kitchen", [(spec, "floor")], sub)
    if k == "ss":
        return (txt, "bedroom", [(f"m:sleep:loaf{('+'+hat) if hat else ''}", "bed"), (f"t:sleep:loaf{('+'+hat) if hat else ''}", "bed2")], sub)
    if k in ("ms", "ts"):
        return (txt, "bedroom", [(f"{k[0]}:sleep:loaf{('+'+hat) if hat else ''}", "bed")], sub)
    if k == "seat":
        return (txt, "living", [(f"m:{p[1]}{suf}", "couch_l")], sub)
    if k == "tseat":
        return (txt, "living", [(f"m:{p[2]}{suf}", "couch_l"), (f"t:{p[1]}", "couch_r")], sub)
    if k == "mt":
        m1, m2 = p[1].split(",")
        h = ("+"+hat) if hat else ""
        return (txt, room, [(f"m:{m1}{h}{('|'+fx) if fx else ''}", L), (f"t:{m2}{h}", R)], sub)
    return (txt, room, [(spec, M)], sub)


def convert(beats, i):
    base = base_room(beats, i)
    couch = (i % 2 == 1)
    return [conv_beat(t, sp, sub, base, couch) for t, sp, sub in beats]


def lookup(fname):
    from content_v6 import MSG_REELS
    from content_v4 import DUO_REELS
    num = int(fname[:3]); kind = fname[4]
    lst, off = (MSG_REELS, 400) if kind == "m" else (DUO_REELS, 300)
    i = num-off-1; name, cap, beats = lst[i]
    assert fname == f"{num:03d}_{kind}_{name}", fname
    return i, name, beats


if __name__ == "__main__":
    import wreel as W
    for fname in sys.argv[1:]:
        i, name, beats = lookup(fname)
        wb = convert(beats, i)
        p, d = W.build(int(fname[:3])-1, name, wb, preview=False, fname=fname)
        print("conv", fname, round(d, 1), flush=True)
