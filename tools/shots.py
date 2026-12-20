#!/usr/bin/env python3
"""MAME snapshots (480 x 128, folders a, b, c) -> docs/img/*.png and tour.gif.
usage: shots.py SNAP_ROOT      (needs Pillow)"""
import sys
from pathlib import Path
from PIL import Image
R = Path(sys.argv[1]); OUT = Path(__file__).resolve().parent.parent / 'docs/img'
MAP = '''main=a/0 record=a/1 rec_ready=a/2 rec_wait=a/3 recording=a/4 rec_done=a/5
samples=b/0 zone_start=b/1 zone_play=b/2 zone_edit=b/3 zone_edit2=b/4 zone_make=b/5 zone_done=b/6
trim=t/0 print_hall=c/0 printing=c/3 printed=c/4 print_delay=c/5'''
OUT.mkdir(parents=True, exist_ok=True); A = {}
for kv in MAP.split():
    n, f = kv.split('='); d, k = f.split('/')
    m = Image.open(R / d / 'snap' / ('%04d.png' % int(k))).convert('RGB')
    im = Image.new('RGB', (504, 152), (38, 40, 44)); im.paste((64, 140, 250), (6, 6, 498, 146)); im.paste(m, (12, 12))
    A[n] = im; im.quantize(16).save(OUT / (n + '.png'), optimize=True)
g = [A[n].quantize(16) for n in 'main record recording rec_done samples zone_start zone_play zone_edit zone_make zone_done trim print_hall printing printed print_delay'.split()]
g[0].save(OUT / 'tour.gif', save_all=True, append_images=g[1:], duration=1600, loop=0)
print(len(A), 'images')
