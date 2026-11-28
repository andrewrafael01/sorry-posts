import sys
import numpy as np, cv2
from PIL import Image, ImageFilter
import world as Wd, scenes as S
from world_rooms import SPOTS
from soft import text
from mreel import hl
INKC=(42,34,50)
GY0, U0 = 1220, 190
def cat_layer(spec, spot):
    x, y, u = spot
    lay = Image.new("RGBA", (1080, 1920), (0,0,0,0))
    S.draw(lay, spec, GY0, U0, zz=False)
    k = u/U0
    bb = lay.getbbox(); im = lay.crop(bb)
    im = im.resize((int(im.width*k), int(im.height*k)), Image.LANCZOS)
    ox = x+(bb[0]-540)*k; oy = y+(bb[1]-GY0)*k
    out = Image.new("RGBA", (1080,1920),(0,0,0,0))
    # contact shadow
    sh = Image.new("RGBA",(1080,1920),(0,0,0,0)); a=np.zeros((1920,1080),np.uint8)
    cv2.ellipse(a,(int(x),int(y+4)),(int(im.width*0.42),int(16*k)),0,0,360,255,-1); a=cv2.GaussianBlur(a,(0,0),8)
    arr=np.zeros((1920,1080,4),np.uint8); arr[...,:3]=(60,40,50); arr[...,3]=(a*0.22).astype(np.uint8)
    out.alpha_composite(Image.fromarray(arr)); out.alpha_composite(im,(int(ox),int(oy)))
    return out
def caption(cv, t, y=150, size=92):
    lay = Image.new("RGBA", cv.size, (0,0,0,0))
    yb = text(lay, hl(t), y, size, col=INKC)
    a = np.asarray(lay)[...,3]
    halo = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
    halo = cv2.GaussianBlur(halo,(0,0),2.5)
    h = np.zeros((*a.shape,4),np.uint8); h[...,:3]=(255,251,244); h[...,3]=halo
    sh = np.zeros_like(h); sh[...,:3]=(60,40,50); sh[...,3]=(cv2.GaussianBlur(halo,(0,0),10)*0.25).astype(np.uint8)
    cv.alpha_composite(Image.fromarray(sh),(0,8)); cv.alpha_composite(Image.fromarray(h)); cv.alpha_composite(lay)
    return yb
tests = [("living", [("m:dot","couch_l"),("t:love","couch_r")], "toast when you sit\non *his* side of the couch"),
         ("bedroom", [("m:sleep:loaf","bed"),("t:sleep:loaf","bed2")], "us at 11pm: *one* more episode"),
         ("kitchen", [("t:sparkle","counter"),("m:stare","floor")], "toast is not allowed\non the counter"),
         ("entry", [("m:stare","door")], "mochi pretending she\n*didn't* wait by the door"),
         ("nook_snow", [("mt:sparkle,shock","seat")], "toast seeing snow\nfor the *first* time"),
         ("nook_sunset", [("hug:love,love","seat")], "the *best* part of my day")]
outs=[]
for rm, cats, t in tests:
    bg, fg = Wd.room(rm); cv = bg.copy()
    for spec, sp in cats: cv.alpha_composite(cat_layer(spec, SPOTS[rm][sp]))
    cv.alpha_composite(fg); caption(cv, t)
    cv.convert("RGB").save(f"/tmp/claude-0/cats/mochi/world/_t_{rm}.jpg", quality=90); outs.append(cv)
c=Image.new('RGB',(1080,1280),'white')
for i,o in enumerate(outs): c.paste(o.convert('RGB').resize((360,640)),(360*(i%3),640*(i//3)))
c.save('/tmp/claude-0/cats/mochi/world/_comp.png')
