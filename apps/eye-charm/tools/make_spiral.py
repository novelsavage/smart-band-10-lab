"""目が回る表情の渦巻き spiral.png (64x64, 不透明PNG8) を作る。 実行: uv run --with pillow python tools/make_spiral.py

回転は index.ux の CSS アニメーションで行う。向き違いの絵を何枚も差し替える方式は、
エミュレータで 54fps → 25fps に落ちたので使わない。
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "src/common/img3/spiral.png"
N, SS, COL = 64, 8, "#00ff41"
R0, PITCH, TURNS, WIDTH, PHASE = -1.55, 9.84, 2.755, 5.76, 5.312  # 渦の始まり, 1周で広がる幅, 巻き数, 線の太さ, 向き

im = Image.new("RGB", (N * SS, N * SS), "black")
d = ImageDraw.Draw(im)
h = WIDTH * SS / 2
for i in range(1201):
    t = TURNS * (i / 1200) ** .6
    r, a = R0 + PITCH * t, 2 * math.pi * t + PHASE
    x, y = (N / 2 + r * math.cos(a)) * SS, (N / 2 + r * math.sin(a)) * SS
    d.ellipse((x - h, y - h, x + h, y + h), fill=COL)
im.resize((N, N), Image.LANCZOS).quantize(256, dither=0).save(OUT, optimize=True)
