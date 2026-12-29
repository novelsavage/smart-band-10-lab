<img src="assets/icon.svg" width="64" height="64" alt="">

# Xiaomi Watch (`Smart Band 10` / Vela Quick App)

Xiaomi Smart Band 10（`M2459B1` / `212 × 520` / VelaOS）向けの実験用リポジトリ。

## アプリ一覧

- [`apps/tilt-pet`](apps/tilt-pet): 加速度センサー（`@system.sensor`）で腕の傾きに反応して動くミニペット＋バイブレーション（`@system.vibrator`）＋安全終了（`EXIT`）付きプロトタイプ

## ビルド手順

```bash
cd apps/tilt-pet
npm install
npm run build
# => dist/com.novelsavage.band10.tiltpet.debug.1.0.0.rpk
```
