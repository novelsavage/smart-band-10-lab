"""怒り顔の目 (64x64, 不透明PNG8) を作る。 実行: uv run --with pillow python tools/make_angry.py

まぶたを透過画像で重ねる方式は、実機で画像が縮んで目が切れ残ったため、完成した目を1枚の画像にしている。
画像の中心は目の中心より 4px 下 (index.ux の ANGRY_DV と合わせる)。
"""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "src/common/img2"
N, SS, DV = 64, 8, 4
# スキン: (色, 角丸, 縦向きの幅, 高さ, 横向きの幅, 高さ)
SKINS = {
    "r": ("#44f2ff", 15, 58, 72, 64, 74),
    "b": ("#58b4ff", 28, 60, 82, 64, 86),
    "c": ("#3ef2e3", 22, 56, 66, 64, 70),
}


def left_eye(col, rad, w, h):
    def p(u, v):  # 目の中心からの座標 → 拡大した画像の座標
        return ((u + N / 2) * SS, (v - DV + N / 2) * SS)

    im = Image.new("RGB", (N * SS, N * SS), "black")
    d = ImageDraw.Draw(im)
    bottom = min(h / 2, DV + N / 2)
    d.rounded_rectangle([p(-w / 2, -h / 2), p(w / 2, bottom)], rad * SS, fill=col)
    # まぶた: 外側が高く、内側が低い斜めの線から上を消す
    line = lambda u: -h * 0.12 - 18 + (u + 28) / 1.9
    a, b = -40, 40
    d.polygon([p(a, -80), p(b, -80), p(b, line(b)), p(a, line(a))], fill="black")
    return im.resize((N, N), Image.LANCZOS)


for key, (col, rad, pw, ph, lw, lh) in SKINS.items():
    for suffix, w, h, turn in (("", pw, ph, 0), ("_r", lw, lh, -90)):
        left = left_eye(col, rad, w, h)
        for side, im in (("l", left), ("r", left.transpose(Image.FLIP_LEFT_RIGHT))):
            path = OUT / f"an_{key}_{side}{suffix}.png"
            im.rotate(turn).quantize(256, dither=0).save(path, optimize=True)
