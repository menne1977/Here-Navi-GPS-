# Erzeugt das App-Symbol (Tacho-Bogen mit Abbiegepfeil) in allen Android-Größen
from PIL import Image, ImageDraw
import os, math
OUT = os.path.join(os.path.dirname(__file__), '..', 'android-overlay', 'res')

def background(S):
    im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=(int(38 - 24 * t), int(40 - 24 * t), int(48 - 26 * t), 255))
    return im

def art(size, full=True, rnd=False):
    S = size * 4
    im = background(S) if full else Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2; k = S * (1.0 if full else 0.80)
    # Tacho-Bogen: Segmente von Grün über Gelb nach Orange
    R = k * 0.39; box = [c - R, c - R, c + R, c + R]
    cols = [(46, 214, 163)] * 4 + [(255, 205, 66)] * 3 + [(255, 122, 40)] * 2
    for i, col in enumerate(cols):
        a = 135 + i * 30
        d.arc(box, a + 3, a + 27, fill=col + (255,), width=int(k * 0.075))
    # Abbiegepfeil (rechts abbiegen)
    P = lambda x, y: (c + x * k, c + y * k)
    pts = [P(-0.16, 0.25), P(-0.16, -0.03)]
    for a in range(180, 271, 10):
        pts.append(P(-0.07 + 0.09 * math.cos(math.radians(a)), -0.03 + 0.09 * math.sin(math.radians(a))))
    pts += [P(0.05, -0.12), P(0.05, -0.21), P(0.21, -0.07), P(0.05, 0.07), P(0.05, -0.02), P(-0.06, -0.02), P(-0.06, 0.25)]
    d.polygon(pts, fill=(255, 255, 255, 255))
    if full:
        m = Image.new('L', (S, S), 0); md = ImageDraw.Draw(m)
        if rnd: md.ellipse([0, 0, S - 1, S - 1], fill=255)
        else: md.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.2), fill=255)
        im.putalpha(m)
    return im.resize((size, size), Image.LANCZOS)

for name, px in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
    p = os.path.join(OUT, 'mipmap-' + name)
    art(px).save(os.path.join(p, 'ic_launcher.png'))
    art(px, rnd=True).save(os.path.join(p, 'ic_launcher_round.png'))
art(432, full=False).save(os.path.join(OUT, 'mipmap-xxxhdpi', 'navi_fg.png'))
import sys
if len(sys.argv) > 1: art(512).save(sys.argv[1])
