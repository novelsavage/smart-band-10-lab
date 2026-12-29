const { rspack } = require('@rspack/core')

// debug署名のまま、releaseビルドと同じ圧縮をかける（起動時に読むスクリプトを小さくするため）
module.exports = {
  postHook(config) {
    config.optimization.minimizer = [
      new rspack.SwcJsMinimizerRspackPlugin({ minimizerOptions: { module: true } })
    ]
  }
}
