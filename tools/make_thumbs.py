"""Make small reel thumbnails (300x450) from posters/*.jpg into posters/thumb/.

Run after adding or changing a poster:  python tools/make_thumbs.py
The hero reel shows dozens of posters at once; full-size files made phones stutter.
"""
import os
from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(SITE, "posters")
dst = os.path.join(src, "thumb")
os.makedirs(dst, exist_ok=True)
for f in sorted(os.listdir(src)):
    if f.lower().endswith(".jpg"):
        im = Image.open(os.path.join(src, f)).convert("RGB").resize((300, 450), Image.LANCZOS)
        im.save(os.path.join(dst, f), quality=78, optimize=True, progressive=True)
        print("thumb", f)
