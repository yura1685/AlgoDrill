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
| 012 | [旅行の予約](problems/012-two-sat-at-most-one/problem.md) | 2300 | 2-SAT（「高々 1 つ」制約） |
| 013 | [区間の中の予定](problems/013-interval-doubling/problem.md) | 2200 | 区間スケジューリング + ダブリング |
| 014 | [選ばれた頂点の距離の和](problems/014-virtual-tree-distance/problem.md) | 2300 | 仮想木 |
| 015 | [最長増加部分列の通り道](problems/015-lis-through-each/problem.md) | 2100 | LIS の数え上げ |
| 016 | [近い頂点の組](problems/016-centroid-close-pairs/problem.md) | 2300 | 重心分解 |
| 017 | [同じ底の離散対数](problems/017-bsgs-many-queries/problem.md) | 2100 | Baby-step Giant-step |
| 018 | [赤い辺の本数ごとの全域木](problems/018-matrix-tree-interpolation/problem.md) | 2400 | 行列木定理 + 多項式補間 |
| 019 | [縦横に重ならない選び方](problems/019-min-cost-flow-all-k/problem.md) | 2200 | 最小費用流 |
| 020 | [長方形の和集合](problems/020-rectangle-union/problem.md) | 2200 | 平面走査 + セグメント木 |
| 021 | [接頭辞の出現回数](problems/021-prefix-occurrences/problem.md) | 2000 | KMP の失敗関数の木 |
| 022 | [開通と通行止め](problems/022-offline-dynamic-connectivity/problem.md) | 2500 | オフライン動的連結性 |
| 023 | [木の上の酔歩](problems/023-tree-random-walk/problem.md) | 2200 | ランダムウォークの到達時間 |
| 024 | [欠かせない道](problems/024-essential-edges/problem.md) | 2200 | 最短路 DAG |
| 025 | [隣どうしの合体](problems/025-knuth-merge/problem.md) | 2300 | Knuth-Yao の高速化 |
| 026 | [部分木に足してパスで数える](problems/026-subtree-add-path-sum/problem.md) | 2200 | オイラーツアー + BIT |
| 027 | [隣り合わない配置](problems/027-grid-independent-set/problem.md) | 2100 | König の定理 |
| 028 | [最大公約数がちょうど K](problems/028-mobius-coprime-pairs/problem.md) | 2200 | メビウス反転 + 商の列挙 |
| 029 | [最長の共通部分文字列](problems/029-rolling-hash-lcs/problem.md) | 2000 | ローリングハッシュ + 二分探索 |
| 030 | [最も遠い 2 点](problems/030-convex-hull-diameter/problem.md) | 2100 | 凸包 + 回転キャリパー法 |
| 031 | [二つの和が三つ目](problems/031-convolution-triples/problem.md) | 2100 | 畳み込み |
| 032 | [班分けの相性](problems/032-subset-partition/problem.md) | 2000 | O(3^N) の bit DP |
| 033 | [区間の同色ペア](problems/033-mo-equal-pairs/problem.md) | 2000 | Mo's algorithm |
| 034 | [駅の閉鎖](problems/034-articulation-pairs/problem.md) | 2000 | lowlink（関節点） |
| 035 | [一方通行の宝集め](problems/035-scc-collect/problem.md) | 2000 | 強連結成分分解 + DAG DP |
| 036 | [となりは違う数字](problems/036-digit-dp-zigzag/problem.md) | 2000 | 桁 DP |
| 037 | [一枚抜けたら](problems/037-knapsack-undo/problem.md) | 2000 | 戻す DP |
| 038 | [枝切りゲームの必勝手](problems/038-hackenbush-winning-moves/problem.md) | 2300 | Green Hackenbush（Grundy 数） |
| 039 | [等差数列の余りの和](problems/039-floor-sum-mod/problem.md) | 2200 | floor sum |
| 040 | [歯車のそろう時刻](problems/040-linear-congruences/problem.md) | 2100 | 中国剰余定理（法が互いに素でない場合） |
| 041 | [区間の k 番目](problems/041-persistent-kth/problem.md) | 2200 | 永続セグメント木 |
| 042 | [括弧の反転と判定](problems/042-bracket-flip/problem.md) | 2100 | 遅延評価セグメント木 |
| 043 | [山道の最高地点](problems/043-hld-path-max/problem.md) | 2200 | HL 分解 |
| 044 | [コスパ最強の K 品](problems/044-dinkelbach-ratio/problem.md) | 2200 | 分数計画（Dinkelbach 法） |
| 045 | [気まずくない班分け](problems/045-divide-conquer-dp/problem.md) | 2400 | 分割統治 DP（Monotone Minima） |
| 046 | [辞書順 K 番目の部分文字列](problems/046-suffix-array-kth/problem.md) | 2300 | 接尾辞配列 + LCP 配列 |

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
