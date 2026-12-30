"""作業中のミューの動画から、文字盤用のコマ一覧画像を作る。

実行: uv run --with pillow python sprites.py <480x480のコマ画像があるフォルダ>
コマは次で作る: ffmpeg -i darkmode-working-….mp4 -vf fps=6 %03d.png
"""
import sys
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent / "assets"
frames = [Image.open(p).convert("RGB") for p in sorted(Path(sys.argv[1]).glob("*.png"))]


def sheet(images, name):
    w, h = images[0].size
    s = Image.new("RGB", (w * 6, h * 5))
    for i, im in enumerate(images):
        s.paste(im, ((i % 6) * w, (i // 6) * h))
    path = OUT / f"{name}.webp"
    s.save(path, quality=82, method=6)
    print(name, (w, h), path.stat().st_size // 1024, "KB")


sheet([f.resize((212, 212), Image.LANCZOS) for f in frames], "work")
sheet([f.resize((336, 336), Image.LANCZOS).crop((38, 0, 250, 336)) for f in frames], "close")
