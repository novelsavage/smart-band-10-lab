<img src="assets/icon.svg" width="64" height="64" alt="">

# smart-band-10-lab

Xiaomi Smart Band 10（`M2459B1` / `212 × 520` / VelaOS）で動く、自作のアプリと文字盤です。
個人が作った非公式のもので、Xiaomi とは関係ありません。

## EyeCharm

傾き・タップ・振りに反応する目のアプリです（[`apps/eye-charm`](apps/eye-charm)）。

![EyeCharm の画面](apps/eye-charm/preview.png)

左から Robo、Desk、Keych の3種類の見た目と、Keych のハート、笑い、怒り、目が回った顔（エミュレータの画面）。

| 操作 | 反応 |
|---|---|
| 傾ける | 顔が傾けた方へ動く |
| 画面の上をタップ | 喜ぶ。ときどき目がハートになる |
| 画面の中央をタップ | 驚く。続けて押すと笑い、さらに押すと怒る |
| 強く何度か振る | 目が回る |
| 画面の下をタップ | メニュー（見た目の変更、縦横の切替、終了） |

ビルド：

```bash
cd apps/eye-charm
npm install
npm run build
# => dist/*.rpk
```

## ミューの文字盤

ヘッドフォンをつけて作業するミューの文字盤です（[`apps/mu-face`](apps/mu-face)）。

![ミューの文字盤](apps/mu-face/preview.png)

上の縁に沿ったバーは、左が電池、右が歩数です。電池が少ないとバーが赤くなります。右端は常時表示の画面です。

ビルドには [band10-toolkit](https://github.com/utsabfdahal/band10-toolkit) を使います。

```bash
git clone https://github.com/utsabfdahal/band10-toolkit
(cd band10-toolkit && npm install)
uv run --with pillow python apps/mu-face/make.py band10-toolkit
# => apps/mu-face/dist/mu.face（動く版）、mu-still.face（静止版）
```

## バンドへの入れ方

Android の Notify for Xiaomi（`com.mc.xiaomi1`）で、できたファイルをバンドへ送ります。
Smart Band 10 の実機で、アプリと文字盤のどちらも入ることを確認しています。ほかの機種では試していません。

## そのほか

- [`apps/tilt-pet`](apps/tilt-pet)：腕の傾きで動くペット。最初に作った試作品で、ビルド方法は EyeCharm と同じ
- [`mockup/index.html`](mockup/index.html)：目のデザインと動きを試すモック（ブラウザで開く）
- [`mockup/watchface`](mockup/watchface)：文字盤のデザイン案

## ライセンス

[MIT](LICENSE)

フォントは Google Fonts の Fredoka、Zen Maru Gothic、Dela Gothic One、Barlow Condensed を使っています。フォントのライセンスは [SIL Open Font License 1.1](https://openfontlicense.org/) です。
