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
| 047 | [回転した文字列との比較](problems/047-z-rotations/problem.md) | 1800 | Z アルゴリズム |
| 048 | [回文判定クエリ](problems/048-manacher-queries/problem.md) | 1800 | Manacher のアルゴリズム |
| 049 | [キーワードの出現回数](problems/049-aho-corasick-count/problem.md) | 2100 | Aho-Corasick 法 |
| 050 | [収穫の目標達成日](problems/050-parallel-binary-search/problem.md) | 2300 | 並列二分探索 |
| 051 | [ビーズの腕輪](problems/051-burnside-bracelets/problem.md) | 2000 | Burnside の補題 |
| 052 | [交わらない二つの道](problems/052-lgv-two-paths/problem.md) | 2300 | LGV 公式 |
| 053 | [一本だけ道を増やす](problems/053-bridge-tree-diameter/problem.md) | 2000 | 橋木の直径 |
| 054 | [三つの指標で劣る商品](problems/054-cdq-dominance/problem.md) | 2300 | CDQ 分割統治 |
| 055 | [ふりだしに戻るすごろく](problems/055-sugoroku-expectation/problem.md) | 2000 | 期待値 DP（一次式で持つ） |
| 056 | [二つずつ足して XOR](problems/056-xor-of-pair-sums/problem.md) | 2000 | ビットごとの数え上げ |
| 057 | [重すぎるナップサック](problems/057-meet-in-the-middle/problem.md) | 1800 | 半分全列挙 |
| 058 | [街灯の点灯計画](problems/058-sliding-window-dp/problem.md) | 1800 | スライド最小値 |
| 059 | [三人組の友人](problems/059-triangle-counting/problem.md) | 2000 | 三角形の列挙（次数による向き付け） |
| 060 | [標高差の記録](problems/060-weighted-union-find/problem.md) | 1800 | 重み付き Union-Find |
| 061 | [背番号の割り当て](problems/061-reverse-topological-labeling/problem.md) | 2200 | 逆向きのトポロジカルソート |
| 062 | [半額クーポンの旅](problems/062-dijkstra-coupons/problem.md) | 1800 | 拡張グラフ上のダイクストラ法 |
| 063 | [札をつなげて一列に](problems/063-euler-dominoes/problem.md) | 2200 | オイラー路（Hierholzer） |
| 064 | [仲の悪い二人は別のチームに](problems/064-bipartite-team-sizes/problem.md) | 1900 | 二部グラフ + 部分和（二進分解） |
| 065 | [この道を必ず使う送電網](problems/065-mst-with-edge/problem.md) | 2100 | 最小全域木 + ダブリング |
| 066 | [いちばん遠い村](problems/066-farthest-via-diameter/problem.md) | 1800 | 木の直径 |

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
  verify.py         解答の検証（作問用）
  judge.py          自分の解答のジャッジ
mine/               自分の解答を置く場所（GitHub には上がらない）
.vscode/tasks.json  Ctrl+Shift+B でジャッジするための VS Code の設定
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

## 自分の解答をジャッジする（VS Code + PyPy）

解いた問題を手元でジャッジできます。入出力例に加えて、`gen.py` で作ったランダムな入力で愚直解 `naive.py` と答えを比べるので、入出力例だけでは見つからない間違いにも気づけます。解答は PyPy で実行されます。

### 最初に 1 回だけ

1. VS Code で `Ctrl+Shift+P` を押し、「Git: Clone」を選んでこのリポジトリをクローンする（すでにある場合は「ソース管理」から最新に同期する）
2. クローンしたフォルダを VS Code で開く
3. ターミナル（`Ctrl+@`）で `pypy3 --version` か `pypy --version` を実行し、PyPy のバージョンが表示されることを確認する

### 毎回の使い方

1. `mine/` フォルダに、問題番号から始まる名前で解答を作る（例: `mine/001.py`。別解は `mine/001-2.py` など）
2. そのファイルを開いたまま **`Ctrl+Shift+B`** を押す
3. 下のターミナルに結果が出る

```
Sample 1   AC    0.05s
Sample 2   WA    0.04s
--- input ---
...
--- expected ---
...
--- your output ---
...
Random    AC   100/100
Result: AC
```

- `AC` 正解 / `WA` 不正解 / `RE` 実行時エラー / `TLE` 実行時間制限超過（手元のパソコンでの目安）
- 入出力例で落ちた場合は、最初に落ちたケースの入力・正解・自分の出力を表示し、ランダムテストは省略します
- ランダムテストで落ちた場合は、その入力を `mine/001-failed-input.txt` に保存します
- 入出力例だけ試したいときは、`Ctrl+Shift+P` →「タスク: タスクの実行」→「AlgoDrill: 入出力例だけジャッジ」
- `mine/` の中身は GitHub に上がりません（`.gitignore` で除外）

ターミナルから直接実行することもできます。

```sh
pypy3 tools/judge.py mine/001.py          # ファイル名の先頭 3 桁から問題を判断
pypy3 tools/judge.py mine/001.py -n 300   # ランダムテストの件数を変える（既定 100）
pypy3 tools/judge.py mine/a.py -p 001     # 問題番号を指定
```

## 問題の追加

1. `problems/NNN-名前/` を作り、上の構成に沿ってファイルを置く
2. `python tools/verify.py NNN` で検証する
3. README の問題一覧に追記する

## 公開（GitHub Pages）

`.github/workflows/pages.yml` が main への push ごとに `site/` をビルドして Pages にデプロイします。リポジトリの Settings > Pages > Source を「GitHub Actions」にすると有効になります（private リポジトリのままで Pages を使うには有料プランが必要です。public にすれば無料で使えます）。
