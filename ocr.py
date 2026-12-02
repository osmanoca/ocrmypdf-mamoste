import os, sys
def base():
    if hasattr(sys, "_MEIPASS"): return sys._MEIPASS
    d = os.path.dirname(os.path.abspath(sys.executable))
    for c in (os.path.join(d, "_internal"), d):
        if os.path.isdir(os.path.join(c, "tesseract")): return c
    return d
B = base()
tess = os.path.join(B, "tesseract")
gsbin = os.path.join(B, "gs", "bin")
os.environ["PATH"] = tess + os.pathsep + gsbin + os.pathsep + os.environ.get("PATH", "")
os.environ["TESSDATA_PREFIX"] = os.path.join(tess, "tessdata")
from ocrmypdf.__main__ import run
sys.exit(run())
