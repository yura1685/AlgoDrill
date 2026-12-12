# sakumon

自作の競技プログラミングの問題集です。Markdown で書いた問題文・解説から静的 HTML を生成して公開できます。

## 問題一覧

| # | 問題 | 難易度目安 | テーマ |
|---|------|-----------|--------|
| 001 | [重み付き単調化](problems/001-weighted-monotone/problem.md) | 2200 | Slope Trick |
| 002 | [二乗距離の総和](problems/002-rerooting-squared-distance/problem.md) | 2000 | 全方位木DP |
| 003 | [XOR の K 番目](problems/003-xor-kth/problem.md) | 2000 | XOR 基底 |
| 004 | [正負混じりの区間分割](problems/004-li-chao-partition/problem.md) | 2200 | Li Chao Tree |
| 005 | [ちょうど K 個の区間](problems/005-aliens-k-intervals/problem.md) | 2400 | Alien DP（ラグランジュ緩和） |
| 006 | [二つの方式](problems/006-min-cut-technology/problem.md) | 2200 | 最小カット（燃やす埋める） |
| 007 | [部分木の一点もの](problems/007-small-to-large-unique/problem.md) | 2000 | マージテク |
| 008 | [全色を使う円環](problems/008-inclusion-exclusion-ring/problem.md) | 2100 | 包除原理 |
| 009 | [共通ビットなし](problems/009-zeta-and-zero/problem.md) | 2000 | 高速ゼータ変換 |
| 010 | [制限付きの到達範囲](problems/010-kruskal-tree-online/problem.md) | 2300 | クラスカル再構築木 |
| 011 | [ちょうど K 歩の最短路](problems/011-min-plus-matrix/problem.md) | 2000 | (min, +) 行列累乗 |

難易度は AtCoder / Codeforces のレーティング換算のおおよその目安です。テーマは解説のネタバレになるので、解く前に見たくない場合は注意してください。

## ディレクトリ構成

```
problems/
  001-weighted-monotone/
    problem.md      問題文（先頭に title / difficulty / tags / time_limit / memory_limit）
    editorial.md    解説
    solution.py     解答例（想定解）
    naive.py        愚直解（検証用）
    gen.py          ランダムケース生成器（`python gen.py <seed>`）
    samples/
      01.in 01.out  入出力例（HTML では自動で問題文の後ろに並ぶ）
      01.md         入出力例の補足説明（任意）
tools/
  verify.py         解答の検証
  build.py          HTML の生成
  assets/           CSS と描画用 JS
```

## 使い方

```sh
# サンプル一致 + 愚直解とのランダム比較
python tools/verify.py
python tools/verify.py 003 -n 1000   # 問題を絞って件数を指定

# site/ に HTML を生成（標準ライブラリのみで動作）
python tools/build.py
```

生成された `site/index.html` をブラウザで開くと確認できます。Markdown と数式（`$...$`, `$$...$$`）はブラウザ側で marked.js と KaTeX によって描画されます。

## 問題の追加

1. `problems/NNN-名前/` を作り、上の構成に沿ってファイルを置く
2. `python tools/verify.py NNN` で検証する
3. README の問題一覧に追記する

## 公開（GitHub Pages）

`.github/workflows/pages.yml` が main への push ごとに `site/` をビルドして Pages にデプロイします。リポジトリの Settings > Pages > Source を「GitHub Actions」にすると有効になります（private リポジトリのままで Pages を使うには有料プランが必要です。public にすれば無料で使えます）。
