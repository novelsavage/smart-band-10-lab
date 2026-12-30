"""アプリのアイコン (96x96) を作る。 実行: uv run --with pillow python tools/make_icon.py

ターミナルの入力待ち「>█」を、ウインクした目に見立てた形。
"""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "src/common/icon.png"
N, SS = 96, 8
S = N * SS / 100  # 座標は 0〜100 で書く
GREEN = "#00ff41"


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


im = Image.new("RGBA", (N * SS, N * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.ellipse(box(1, 1, 99, 99), fill="#050e08", outline="#008026", width=round(2.5 * S))

# 左目: >
pts, w = [(24, 35), (42, 50), (24, 65)], 10
d.line([(x * S, y * S) for x, y in pts], fill=GREEN, width=round(w * S))
for x, y in pts:
    d.ellipse(box(x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=GREEN)

# 右目: カーソル
d.rounded_rectangle(box(55, 31, 81, 69), 8 * S, fill=GREEN)
d.ellipse(box(60, 37, 68, 45), fill="white")

im.resize((N, N), Image.LANCZOS).save(OUT, optimize=True)
