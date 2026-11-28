"""render world/converted Reels by queue filename, copy into the posting repo.
usage: python3 render_any.py 5NN_w_<name> 4NN_m_<name> 3NN_d_<name> ...
env MOCHI_REPO_REELS = the repo's mochi/reels folder; MOCHI_DONE_DIR = skip-list of finished files"""
import sys, shutil, os
import wreel as W, wconv
from content_w import WORLD
R = "/tmp/claude-0/cats/mochi/reels"
G = os.environ.get("MOCHI_REPO_REELS", "/home/claude/sorry-posts/mochi/reels")
import os
DONE = os.environ.get("MOCHI_DONE_DIR", "/tmp/claude-0/cats/mochi/done")
os.makedirs(DONE, exist_ok=True)
for f in sys.argv[1:]:
    if os.path.exists(f"{DONE}/{f}"): continue
    if "_w_" in f:
        i = int(f[:3])-501; n, cap, beats = WORLD[i]; assert f == f"{i+501:03d}_w_{n}", f
        W.build(500+i, n, beats, preview=False, fname=f)
    else:
        i, n, beats = wconv.lookup(f); W.build(int(f[:3])-1, n, wconv.convert(beats, i), preview=False, fname=f)
    shutil.copy(f"{R}/{f}.mp4", f"{G}/{f}.mp4"); shutil.copy(f"{R}/covers/{f}.jpg", f"{G}/covers/{f}.jpg")
    open(f"{DONE}/{f}", "w").close()
    print("done", f, flush=True)
