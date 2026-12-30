"""テンプレートに画像と文字を埋め込み、1ファイルのHTMLにする（文字の取得に通信が必要）。

python3 build.py      template.html → index.html（4案）
python3 build.py up   up.template.html → up.html（案3）
"""
import base64, json, re, sys, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
name = sys.argv[1] if len(sys.argv) > 1 else ""
src = (HERE / (f"{name}.template.html" if name else "template.html")).read_text()
dst = HERE / f"{name or 'index'}.html"
b64 = lambda b: base64.b64encode(b).decode()
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()

# 使っている文字だけを含むフォント（どちらも SIL OFL）
used = "".join(sorted(set(re.sub(r"<style>.*?</style>", "", src, flags=re.S)) - set("\n")))
css = ""
# 数字だけに使うフォントは、テンプレートの /*FONTS 名前|名前*/ で指定する
spec = re.search(r"/\*FONTS ?(.*?)\*/", src)
digits = [(f, "0123456789:/") for f in (spec[1] or "Dela Gothic One").split("|")]
for fam, text in (*digits, ("Zen Maru Gothic:wght@500;700;900", used)):
    c = get("https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(fam, safe=":@;") + "&text=" + urllib.parse.quote(text)).decode()
    css += re.sub(r"url\((https[^)]+)\)", lambda m: f"url(data:font/ttf;base64,{b64(get(m[1]))})", c)

names = sorted(set(re.findall(r'data-s="(\w+)"|IMG\.(\w+)', src)))
names = [a or b for a, b in names]
imgs = {n: "data:image/webp;base64," + b64((HERE / "assets" / f"{n}.webp").read_bytes()) for n in names}
out = src.replace(spec[0], css).replace("/*IMAGES*/{}", json.dumps(imgs))
dst.write_text(out)
print(dst.name, len(out) // 1024, "KB")
