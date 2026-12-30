"""template.html に画像と文字を埋め込み、1ファイルの index.html にする。 実行: python3 build.py（文字の取得に通信が必要）"""
import base64, json, re, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "template.html").read_text()
b64 = lambda b: base64.b64encode(b).decode()
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()

# 使っている文字だけを含むフォント（どちらも SIL OFL）
used = "".join(sorted(set(re.sub(r"<style>.*?</style>", "", src, flags=re.S)) - set("\n")))
css = ""
for fam, text in (("Dela Gothic One", "0123456789:"), ("Zen Maru Gothic:wght@500;700;900", used)):
    c = get("https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(fam, safe=":@;") + "&text=" + urllib.parse.quote(text)).decode()
    css += re.sub(r"url\((https[^)]+)\)", lambda m: f"url(data:font/ttf;base64,{b64(get(m[1]))})", c)

names = sorted(set(re.findall(r'data-s="(\w+)"', src)) | {"moss"})
imgs = {n: "data:image/webp;base64," + b64((HERE / "assets" / f"{n}.webp").read_bytes()) for n in names}
out = src.replace("/*FONTS*/", css).replace("/*IMAGES*/{}", json.dumps(imgs))
(HERE / "index.html").write_text(out)
print("index.html", len(out) // 1024, "KB")
