<img src="assets/icon.svg" width="56" height="56" alt="smart-band-10-lab">

# smart-band-10-lab

Xiaomi Smart Band 10（`M2459B1` / `212 × 520` / VelaOS）向けの自作アプリと文字盤をまとめたリポジトリです。
個人が作成した非公式のものであり、Xiaomi とは関係ありません。

## 収録内容

| 名前 | 種類 | 内容 | 場所 |
|---|---|---|---|
| [EyeCharm](#eyecharm) | アプリ（`.rpk`） | 傾き・タップ・振りに反応する目のアプリ | [`apps/eye-charm`](apps/eye-charm) |
| [ミューの文字盤](#ミューの文字盤) | 文字盤（`.face`） | ヘッドフォンをつけて作業するミューの文字盤 | [`apps/mu-face`](apps/mu-face) |
| [tilt-pet](#そのほか) | 試作アプリ（`.rpk`） | 腕の傾きで動くペット（最初の試作品） | [`apps/tilt-pet`](apps/tilt-pet) |
| [mockup](#そのほか) | モック | 目のデザインと動き、文字盤のデザイン案 | [`mockup`](mockup) |

## EyeCharm

傾き・タップ・振りに反応する目のアプリです（[`apps/eye-charm`](apps/eye-charm)）。
見た目は **Robo**、**Desk**、**Keych** の 3 種類から選べ、縦向き（`212 × 520`）と横向き（`520 × 212`）の切り替えにも対応しています。

![EyeCharm の画面](apps/eye-charm/preview.png)

左から Robo、Desk、Keych の通常時と、Keych のハート・笑い・怒り・目が回った顔です（エミュレータの画面）。

### 操作と反応

| 操作 | 反応 |
|---|---|
| 傾ける | 顔が傾けた方へ動きます |
| 画面の上をタップする | 喜びます。ときどき目がハートになります |
| 画面の中央をタップする | 驚きます。続けて押すと笑い、さらに押すと怒ります |
| 強く何度か振る | 目が回ります |
| 画面の下をタップする | メニューを開きます（見た目の変更、縦横の切替、終了） |

### ビルド手順

Node.js が必要です（24.18 で確認しています）。

```bash
cd apps/eye-charm
npm install
npm run build
# => dist/*.rpk
```

## ミューの文字盤

ヘッドフォンをつけて作業するミューの文字盤です（[`apps/mu-face`](apps/mu-face)）。
動く版（`mu.face`）と静止版（`mu-still.face`）の 2 種類を作れます。常時表示にも対応しています。

![ミューの文字盤](apps/mu-face/preview.png)

上の縁に沿ったバーは、左が電池残量、右が歩数です。電池が残り少なくなると左のバーが赤くなります。右端は常時表示の画面です。

### ビルド手順

ビルドには [band10-toolkit](https://github.com/utsabfdahal/band10-toolkit) を使います。リポジトリのトップで次のコマンドを実行します。

```bash
git clone https://github.com/utsabfdahal/band10-toolkit
(cd band10-toolkit && npm install)
uv run --with pillow python apps/mu-face/make.py band10-toolkit
# => apps/mu-face/dist/mu.face（動く版）、mu-still.face（静止版）
```

## バンドへの入れ方

Android の **Notify for Xiaomi**（`com.mc.xiaomi1`）を使って、ビルドしたファイル（`.rpk` または `.face`）をバンドへ送ります。

Xiaomi Smart Band 10 の実機で、アプリと文字盤のどちらも入ることを確認しています。ほかの機種では試していません。

## そのほか

- [`apps/tilt-pet`](apps/tilt-pet): 腕の傾きで動くペットです。最初に作った試作品で、ビルド方法は EyeCharm と同じです。
- [`mockup/index.html`](mockup/index.html): 目のデザインと動きを試すモックです。ブラウザで開いて確認できます。
- [`mockup/watchface`](mockup/watchface): 文字盤のデザイン案を置いています。

## ライセンス

ライセンスは [MIT](LICENSE) です。

フォントには Google Fonts の Fredoka、Zen Maru Gothic、Dela Gothic One、Barlow Condensed の 4 種類を使っています。フォントのライセンスは [SIL Open Font License 1.1](https://openfontlicense.org/) です。
