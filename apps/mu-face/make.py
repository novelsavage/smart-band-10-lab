"""ミューの文字盤（Xiaomi Smart Band 10）を作る。

実行: uv run --with pillow python make.py <band10-toolkit のフォルダ>
      （https://github.com/utsabfdahal/band10-toolkit で npm install を済ませておく。確認した版: 015545f）
出力: dist/mu.face（ミューが動く） dist/mu-still.face（ミューが静止）

バンドにはフォントもプログラムも入らない。文字もバーも画像にして、値に合う1枚をバンドが選ぶ。
"""
import json
import math
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BUILD, DIST = HERE / "build", HERE / "dist"
SHEET = HERE.parents[1] / "mockup/watchface/assets/close.webp"  # 212x336 が 6列x5行
FONT = "Fredoka:wght@600"  # Google Fonts の名前と太さ

WHITE, GRAY = "#f4f7f2", "#c3cbbf"
BARS = {  # 始まりの色, 終わりの色, 残りの色
    "battery": ("#7fae2c", "#c6e673", "#2a3614"),
    "low": ("#d8452e", "#ff7a5c", "#40180f"),
    "steps": ("#e8805f", "#ffc2a0", "#40261b"),
}
MU_Y, TIME_BASE, DATE_BASE, WEEK_BASE = 194, 203, 100, 57
WEEK = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]


def rgb(s):
    return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))


def font_file():
    """使う太さのフォントを Google Fonts から取る（2回目からは build/ のものを使う）"""
    path = BUILD / (re.sub(r"\W+", "-", FONT) + ".ttf")
    if not path.exists():
        BUILD.mkdir(exist_ok=True)
        get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
        css = get("https://fonts.googleapis.com/css2?family=" + FONT.replace(" ", "+")).decode()
        path.write_bytes(get(css.split("url(")[1].split(")")[0]))
    return str(path)


def font(cap):
    """数字の高さが cap px になる大きさのフォント"""
    top = -ImageFont.truetype(font_file(), 200).getbbox("0", anchor="ls")[1]
    return ImageFont.truetype(font_file(), 200 * cap / top)


def text(s, f, color, w, h, base, align="m"):
    im = Image.new("RGB", (w, h))
    ImageDraw.Draw(im).text(({"l": 0, "m": w / 2, "r": w}[align], base), s, font=f, fill=color, anchor=align + "s")
    return im


def bar(kind, v):
    """縁に沿ったバー1枚。左半分用に描き、歩数は左右を反転する。アイコンも同じ画像に入れる"""
    k, (a, b, rest) = 4, map(rgb, BARS["low" if kind == "battery" and v <= 20 else kind])
    im = Image.new("RGB", (106 * k, 138 * k))
    d = ImageDraw.Draw(im)

    def dot(t, color):
        x, y = (106 + 93 * math.cos(math.radians(180 + 82 * t))) * k, (106 + 93 * math.sin(math.radians(180 + 82 * t))) * k
        d.ellipse((x - 6 * k, y - 6 * k, x + 6 * k, y + 6 * k), fill=color)

    for i in range(801):
        dot(i / 800, rest)
    for i in range(8 * v + 1 if v else 0):
        dot(i / 800, tuple(round(p + (q - p) * i / 800) for p, q in zip(a, b)))
    P = lambda *pts: [((4 + x * .75) * k, (119 + y * .75) * k) for x, y in pts]
    if kind == "battery":
        d.polygon(P((13, 2), (4, 14), (11, 14), (10, 22), (19, 10), (12, 10)), fill=b)
    else:  # 足あと2つ
        for ox, oy in ((3, 2), (14, 6)):
            d.ellipse([c for p in P((ox, oy), (ox + 7, oy + 10)) for c in p], fill=b)
            d.ellipse([c for p in P((ox + 1.2, oy + 11.5), (ox + 5.8, oy + 16)) for c in p], fill=b)
    im = im.resize((106, 138), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if kind == "steps" else im


def screen(assets, dim, moving):
    """1画面分の部品。dim<1 は常時表示用に暗くしたもの"""
    tag = "" if dim == 1 else "aod-"
    widgets = []

    def save(im, name):
        if dim < 1:
            im = im.point(lambda v: round(v * dim))
        # 256色以内だとファイルが小さくなる
        im.quantize(256, dither=Image.Dither.FLOYDSTEINBERG if "mu" in name else Image.Dither.NONE).convert("RGB").save(assets / f"{tag}{name}.png")
        return f"assets/{tag}{name}.png"

    def add(id, type, x, y, **k):
        widgets.append({"id": id, "type": type, "x": x, "y": y, "z": len(widgets) + 1, "allowOverlap": True, **k})

    def choose(id, source, x, y, items):
        add(id, "image-list", x, y, source=source, fallback="floor", items=[{"value": v, "asset": save(im, f"{id}{v:03}")} for v, im in items])

    sheet = Image.open(SHEET).convert("RGB")
    mu = [sheet.crop((i % 6 * 212, i // 6 * 336, i % 6 * 212 + 212, i // 6 * 336 + 520 - MU_Y)) for i in range(30)]
    if dim < 1:
        add("mu", "image", 0, MU_Y, asset=save(mu[0].point(lambda v: v // 2), "mu"))
    elif moving:
        add("mu", "animation", 0, MU_Y, frames=[save(im, f"mu{i:02}") for i, im in enumerate(mu)], intervalMs=167, repeat=0)
    else:
        add("mu", "image", 0, MU_Y, asset=save(mu[3], "mu"))

    levels = range(0, 101, 5)
    choose("battery", "battery", 0, 0, [(v, bar("battery", v)) for v in levels])
    choose("steps", "stepProgress", 106, 0, [(v, bar("steps", v)) for v in levels])

    # 時刻: 字間が崩れないよう、1文字ずつではなく「10」「32」のまとまりで1枚にする
    two = [f"{n:02}" for n in range(60)]
    f = font(60)
    if (over := (max(map(f.getlength, two[:24])) + f.getlength(":") + max(map(f.getlength, two))) / 196) > 1:
        f = font(60 / over)
    wide, colon = math.ceil(max(map(f.getlength, two))) + 1, round(f.getlength(":"))
    h, base, y = 68, 64, TIME_BASE - 64
    left = 106 - colon // 2
    choose("hour", "hour", left - wide, y, [(n, text(two[n], f, WHITE, wide, h, base, "r")) for n in range(24)])
    add("colon", "image", left, y, asset=save(text(":", f, WHITE, colon, h, base), "colon"))
    choose("minute", "minute", left + colon, y, [(n, text(two[n], f, WHITE, wide, h, base, "l")) for n in range(60)])

    # 日付: 斜線を中央に固定し、月は右寄せ、日は左寄せ
    f = font(30)
    wide, slash = math.ceil(max(f.getlength(str(n)) for n in range(1, 32))) + 1, round(f.getlength("/")) + 1
    h, base, y = 38, 33, DATE_BASE - 33
    choose("month", "month", 106 - slash // 2 - wide, y, [(n, text(str(n), f, GRAY, wide, h, base, "r")) for n in range(1, 13)])
    add("slash", "image", 106 - slash // 2, y, asset=save(text("/", f, GRAY, slash, h, base), "slash"))
    choose("day", "day", 106 - slash // 2 + slash, y, [(n, text(str(n), f, GRAY, wide, h, base, "l")) for n in range(1, 32)])
    f = font(18)
    wide = math.ceil(max(f.getlength(s) for s in WEEK)) + 2
    choose("week", "weekday", 106 - wide // 2, WEEK_BASE - 20, [(i, text(s, f, GRAY, wide, 23, 20)) for i, s in enumerate(WEEK)])
    return {"background": "#000000", "widgets": widgets}


def make(toolkit, name, face_id, title, moving):
    project = BUILD / name
    assets = project / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    normal = screen(assets, 1, moving)
    aod = screen(assets, .5, False)
    layout = {"formatVersion": 1, "canvas": {"width": 212, "height": 520, "clip": "pill"}, "assets": {"digitSets": {}}, "normal": normal, "aod": aod | {"enabled": True}}
    manifest = {"formatVersion": 1, "id": face_id, "name": title, "author": "novelsavage", "version": "1.0.0", "device": "xiaomi-smart-band-10", "preview": "generated", "output": name, "compiler": {"target": "native", "imageCompression": True}}
    (project / "layout.json").write_text(json.dumps(layout, indent=1))
    (project / "manifest.json").write_text(json.dumps(manifest, indent=1))
    subprocess.run(["npx", "tsx", "cli/index.ts", "package", str(project), "--target", "native"], cwd=toolkit, check=True)
    shutil.copy(project / "dist" / f"{name}.face", DIST)


if __name__ == "__main__":
    BUILD.mkdir(exist_ok=True)
    DIST.mkdir(exist_ok=True)
    make(sys.argv[1], "mu", "261231001", "Mu", True)
    make(sys.argv[1], "mu-still", "261231002", "Mu Still", False)
