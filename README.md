<img src="assets/icon.svg" width="64" height="64" alt="">

# Xiaomi Watch (`Smart Band 10` / Vela Quick App)

Xiaomi Smart Band 10（`M2459B1` / `212 × 520` / VelaOS）向けの実験用リポジトリ。

## アプリ一覧

- [`apps/tilt-pet`](apps/tilt-pet): 加速度センサー（`@system.sensor`）で腕の傾きに反応して動くミニペット＋バイブレーション（`@system.vibrator`）＋安全終了（`EXIT`）付きプロトタイプ
- [`apps/eye-charm`](apps/eye-charm): 傾き・タップ・シェイクに反応する目のコンパニオン（Robo / Desk / Keych の3スキン、縦横切替）
- [`apps/mu-face`](apps/mu-face): ヘッドフォンで作業中のミューの文字盤（電池・歩数バー、常時表示つき）。作り方は `make.py` の先頭を参照
- [`mockup/index.html`](mockup/index.html): 目のデザインと挙動を試す2D/3Dモック（ブラウザで開く）

## ビルド手順

```bash
cd apps/eye-charm   # または apps/tilt-pet
npm install
npm run build
# => dist/*.rpk
```
