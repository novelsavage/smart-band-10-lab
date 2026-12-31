<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/readme/hero-header-light.svg">
  <img alt="smart-band-10-lab — 212 × 520 px のカプセルに、動く目と文字盤を。" src="docs/readme/hero-header-light.svg" width="860">
</picture>

**Xiaomi Smart Band 10**（`212 × 520`・両端が半円の画面）で動く、自作アプリと文字盤の実験室。<br>
[EyeCharm](#eyecharm) · [ミューの文字盤](#mu-face) · [ビルドと入れ方](#install) · [試作とモック](#lab) · [ライセンス](#license)

<table>
  <tr>
    <td align="center" width="50%" valign="top">
      <a href="#eyecharm">
        <img src="docs/readme/eyecharm-live.gif" alt="EyeCharm 実画面録画（傾き追従・タップ反応・渦巻き回転）" width="180">
      </a>
      <br>
      <strong><a href="#eyecharm">EyeCharm</a></strong> <code>.rpk</code><br>
      <sub>傾き・タップ・振りに反応する目のアプリ（約 65 KB）</sub>
    </td>
    <td align="center" width="50%" valign="top">
      <a href="#mu-face">
        <img src="docs/readme/mu-face-live.gif" alt="ミューの文字盤 アニメーション表示" width="180">
      </a>
      <br>
      <strong><a href="#mu-face">ミューの文字盤</a></strong> <code>.face</code><br>
      <sub>ヘッドフォンで作業する苔と雪の文字盤（AOD対応）</sub>
    </td>
  </tr>
</table>

<sub>
  左はエミュレータ実画面の録画、右は生成 PNG と <code>layout.json</code> からの実寸表示です。<br>
  いずれも個人による非公式の制作物であり、Xiaomi とは無関係です。Xiaomi Smart Band 10 の実機で確認済み（他機種は未確認）。
</sub>

</div>

---

<a id="eyecharm"></a>

## 01 · EyeCharm — 手首に住みつく、小さな目

[`apps/eye-charm`](apps/eye-charm)

手首を傾けると、`212 × 520` の半円ベゼルの縁ギリギリまで目がすべる VelaOS アプリです。
なでるとニッコリ喜び、しつこくつつくと怒り、強く振ると渦巻き目がぐるぐる回ります。

見た目は **Robo**・**Desk**・**Keych** の 3 種類。縦向き（`212 × 520`）と横向き（`520 × 212`）をメニューからいつでも切り替えられます。

<div align="center">

<img src="docs/readme/eyecharm-landscape.gif" alt="EyeCharm 横向き Desk スキンの実画面録画" width="440">

<sub>横向き（<code>520 × 212</code>）の <strong>Desk</strong> スキン。怒ったり目が回ったりすると、頭上の LED ドットが緑から赤に変わります（エミュレータ実画面）。</sub>

</div>

<br>

<div align="center">
  <img src="docs/readme/eyecharm-gallery.png" alt="EyeCharm 3つのスキン・HUDメニュー・表情一覧（エミュレータ実画面）" width="860">
</div>

### 操作と反応

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/readme/eyecharm-controls-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/readme/eyecharm-controls-light.svg">
    <img alt="EyeCharm タッチ3領域と傾き・振りの操作マップ" src="docs/readme/eyecharm-controls-light.svg" width="860">
  </picture>
</div>

- **傾け**：加速度センサー（`game` 間隔）で追従。水平時は自動でキョロキョロとまばたき
- **上タップ**（`0–165 px`・なでる）：半月目で喜ぶ。35% の確率で目がハートに（短く 3 回振動）
- **中央タップ**（`165–375 px`・つつく）：1〜2 回で驚き → 3〜4 回で大笑い（`> <`）→ 5 回以上で怒って横向き
- **強く振る**（3〜4 回連続）：渦巻き目が連続回転しながら顔ごとゆらゆら揺れる
- **下タップ**（`375–520 px`・メニュー）：スキン切替・縦横切替・実測 FPS 表示・`EXIT`

### 実機で滑らかに動かすための工夫（約 65 KB の裏側）

エミュレータと実機（Smart Band 10）の挙動の違いを 1 つずつ直しました。ビルド後のパッケージは約 **65 KB** です（詳細コメントは [`src/pages/index/index.ux`](apps/eye-charm/src/pages/index/index.ux)）。

- **動き出しの飛びを解消**：実機で CSS `transition` を使うと動き出しに行き先が 1 コマ表示されて戻る現象（60fps 動画で確認）が出たため、`transition` を廃止して単一タイマーで位置と目の開閉を毎コマ計算。
- **渦巻き回転の軽量化**：向き違いの画像を差し替える方式はエミュレータで `54 → 25 fps` に落ちたため、64×64 の `spiral.png` 1 枚を CSS アニメーション（`800 ms`）で連続回転。
- **半円ベゼルぴったり追従**：両端半径 `106 px` の円弧と各パーツの角丸から `keepInBezel()` で毎コマ可動域を算出し、画面の縁ギリギリまで移動。
- **実機特有の描画クセ回避**：実機は `0px` 指定を無視することがあるため箱の原点を `-40px` ずらし `0` を `1px` に回避。`if` で後から作った部品が後ろに回る仕様は、常設の 3 つの `.layer` で重なり順を固定して解決。
- **画像キャッシュと容量圧縮**：同名で寸法を変えた画像が実機で縮んだためフォルダを `img3/` へ分け、全画像を表示サイズの PNG8 に統一。毎コマ動かす要素は `.rig` 1 箱だけに絞り、静止中は次のまばたき・視線移動の予定まで最大 `3000 ms` 休止。debug ビルドにも `quickapp.config.js` で rspack 圧縮を適用。

---

<a id="mu-face"></a>

## 02 · ミューの文字盤 — 苔と雪の作業時間

[`apps/mu-face`](apps/mu-face)

苔と雪に覆われたキャラクター「ミュー」が、ヘッドフォンをつけてノート PC に向き合う文字盤です。
上の半円ベゼルに沿った 2 本の弧バーが、**左で電池残量**（25% を切ると赤）、**右で歩数の進捗**を示します。常時表示（AOD）にも対応しています。

<div align="center">
  <img src="docs/readme/mu-face-showcase.png" alt="ミューの文字盤 5状態（通常・電池低下・満タン・時刻幅・AOD）" width="860">
</div>

| ファイル | 内容 |
|---|---|
| `mu.face`<br><sub>約 2.5 MB</sub> | ミューが **30 コマ**（`167 ms` 間隔・約 5 秒ループ）で動く版 ＋ AOD |
| `mu-still.face`<br><sub>約 1.1 MB</sub> | ミューが静止した軽量版 ＋ AOD |

### フォントもコードも載らないバンドへの焼き込み

Smart Band 10 のネイティブ文字盤にはフォントもプログラムも入らないため、[`apps/mu-face/make.py`](apps/mu-face/make.py) がすべての表示部品を **256 色 PNG（通常表示＋50% 輝度の AOD で計 409 枚）** として書き出し、`.face` にまとめます。

- **時刻の字間崩れを防止**：`00`〜`23`（時）と `00`〜`59`（分）を 1 桁ずつではなく **2 桁まとめて 1 枚** に描画（フォントは **Fredoka**）。`1` の横が空きすぎたり `:` が詰まったりしません。
- **半円に沿う 4 倍描き弧バー**：半径 `106 px` の縁に沿う電池・歩数バーとアイコンを 4 倍解像度で描いて縮小し、5% 刻みの 21 段階を生成。
- **30 コマの切り出し**：[`mockup/watchface/assets/close.webp`](mockup/watchface/assets/close.webp)（`212 × 336` が 6 列 × 5 行）からアニメーション用フレームを自動切り出し。

---

<a id="install"></a>

## 03 · 試してみる（ビルド & バンドへの入れ方）

> [!NOTE]
> いずれも個人が作成した非公式のものです（Xiaomi とは無関係）。**Xiaomi Smart Band 10 の実機**でアプリ・文字盤ともに入ることを確認しています。ほかの機種では試していません。

### 1. EyeCharm（`.rpk`）をビルドする

Node.js が必要です（**Node 24.18** で確認済み）。

```bash
cd apps/eye-charm
npm install
npm run build
# => dist/*.rpk
```

### 2. ミューの文字盤（`.face`）をビルドする

[band10-toolkit](https://github.com/utsabfdahal/band10-toolkit) と Python（`uv`）を使います。リポジトリのルートで次を実行します。

```bash
git clone https://github.com/utsabfdahal/band10-toolkit
(cd band10-toolkit && npm install)
uv run --with pillow python apps/mu-face/make.py band10-toolkit
# => apps/mu-face/dist/mu.face（動く版）
# => apps/mu-face/dist/mu-still.face（静止版）
```

### 3. バンドへ転送する

Android アプリの **Notify for Xiaomi**（`com.mc.xiaomi1`）から、ビルドした `.rpk` または `.face` をバンドへ送信してインストールします。

---

<a id="lab"></a>

## 04 · 実験室の記録（試作品 & ブラウザモック）

本番 2 作品に加えて、最初に実機検証した試作アプリや、ブラウザでそのまま開けるデザインモックも収めています。

| 場所 | 内容 |
|---|---|
| [`apps/eye-charm`](apps/eye-charm) | **アプリ（`.rpk`）** — 傾き・タップ・振りに反応する目のアプリ（約 65 KB） |
| [`apps/mu-face`](apps/mu-face) | **文字盤（`.face`）** — ヘッドフォンで作業するミューの文字盤ジェネレータ（動く版 / 静止版） |
| [`apps/tilt-pet`](apps/tilt-pet) | **試作アプリ（`.rpk`）** — 腕の傾きで枠内を跳ねる最初の試作品（約 13 KB）。ビルド手順は EyeCharm と同じ |
| [`mockup/index.html`](mockup/index.html) | **ブラウザモック** — 実機に入れる前に目のデザイン・傾き・表情を試す 2D / 3D スタジオ |
| [`mockup/watchface`](mockup/watchface) | **ブラウザモック** — 文字盤レイアウト 4 案（`index.html`）と、数字フォント 4 種比較（`up.html`） |

---

<a id="license"></a>

## 05 · ライセンス

- コード・スクリプト：[**MIT License**](LICENSE)
- 使用フォント：**Fredoka**、**Zen Maru Gothic**、**Dela Gothic One**、**Barlow Condensed** — いずれも [**SIL Open Font License 1.1**](https://openfontlicense.org/)
