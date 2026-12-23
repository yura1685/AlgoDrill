# AlgoDrill

Claudeに作らせた競技プログラミングの問題集です。各問題にはアルゴリズムやデータ構造の学習テーマが一つずつ設定されています。問題文・解説・難易度には誤りが含まれている可能性があります。

問題文・ヒント・解説はこちらのサイトで読めます。

**https://yura1685.github.io/AlgoDrill/**

## 問題一覧

難易度は青・黄・橙の 3 段階で、AtCoder / Codeforces のレーティング換算で青が 1600–1999、黄が 2000–2399、橙が 2400–2799 くらいというおおよその目安です。「テーマ」の列は解法のネタバレになるので、解く前に見たくない場合は注意してください。

| # | 問題 | 難易度 | テーマ |
|---|------|--------|--------|
| 001 | [重み付き単調化](problems/001-weighted-monotone/problem.md) | 黄 | Slope Trick |
| 002 | [二乗距離の総和](problems/002-rerooting-squared-distance/problem.md) | 青 | 全方位木DP |
| 003 | [XOR の K 番目](problems/003-xor-kth/problem.md) | 黄 | XOR 基底 |
| 004 | [正負混じりの区間分割](problems/004-li-chao-partition/problem.md) | 黄 | Li Chao Tree |
| 005 | [ちょうど K 個の区間](problems/005-aliens-k-intervals/problem.md) | 橙 | Alien DP（ラグランジュ緩和） |
| 006 | [二つの方式](problems/006-min-cut-technology/problem.md) | 黄 | 最小カット（燃やす埋める） |
| 007 | [部分木の一点もの](problems/007-small-to-large-unique/problem.md) | 青 | マージテク |
| 008 | [全色を使う円環](problems/008-inclusion-exclusion-ring/problem.md) | 黄 | 包除原理 |
| 009 | [共通ビットなし](problems/009-zeta-and-zero/problem.md) | 青 | 高速ゼータ変換 |
| 010 | [制限付きの到達範囲](problems/010-kruskal-tree-online/problem.md) | 黄 | クラスカル再構築木 |
| 011 | [ちょうど K 歩の最短路](problems/011-min-plus-matrix/problem.md) | 青 | (min, +) 行列累乗 |
| 012 | [旅行の予約](problems/012-two-sat-at-most-one/problem.md) | 黄 | 2-SAT（「高々 1 つ」制約） |
| 013 | [区間の中の予定](problems/013-interval-doubling/problem.md) | 黄 | 区間スケジューリング + ダブリング |
| 014 | [選ばれた頂点の距離の和](problems/014-virtual-tree-distance/problem.md) | 黄 | 仮想木 |
| 015 | [最長増加部分列の通り道](problems/015-lis-through-each/problem.md) | 黄 | LIS の数え上げ |
| 016 | [近い頂点の組](problems/016-centroid-close-pairs/problem.md) | 黄 | 重心分解 |
| 017 | [同じ底の離散対数](problems/017-bsgs-many-queries/problem.md) | 黄 | Baby-step Giant-step |
| 018 | [赤い辺の本数ごとの全域木](problems/018-matrix-tree-interpolation/problem.md) | 橙 | 行列木定理 + 多項式補間 |
| 019 | [縦横に重ならない選び方](problems/019-min-cost-flow-all-k/problem.md) | 黄 | 最小費用流 |
| 020 | [長方形の和集合](problems/020-rectangle-union/problem.md) | 黄 | 平面走査 + セグメント木 |
| 021 | [接頭辞の出現回数](problems/021-prefix-occurrences/problem.md) | 黄 | KMP の失敗関数の木 |
| 022 | [開通と通行止め](problems/022-offline-dynamic-connectivity/problem.md) | 橙 | オフライン動的連結性 |
| 023 | [木の上の酔歩](problems/023-tree-random-walk/problem.md) | 黄 | ランダムウォークの到達時間 |
| 024 | [欠かせない道](problems/024-essential-edges/problem.md) | 黄 | 最短路 DAG |
| 025 | [隣どうしの合体](problems/025-knuth-merge/problem.md) | 黄 | Knuth-Yao の高速化 |
| 026 | [部分木に足してパスで数える](problems/026-subtree-add-path-sum/problem.md) | 黄 | オイラーツアー + BIT |
| 027 | [隣り合わない配置](problems/027-grid-independent-set/problem.md) | 黄 | König の定理 |
| 028 | [最大公約数がちょうど K](problems/028-mobius-coprime-pairs/problem.md) | 黄 | メビウス反転 + 商の列挙 |
| 029 | [最長の共通部分文字列](problems/029-rolling-hash-lcs/problem.md) | 青 | ローリングハッシュ + 二分探索 |
| 030 | [最も遠い 2 点](problems/030-convex-hull-diameter/problem.md) | 黄 | 凸包 + 回転キャリパー法 |
| 031 | [二つの和が三つ目](problems/031-convolution-triples/problem.md) | 黄 | 畳み込み |
| 032 | [班分けの相性](problems/032-subset-partition/problem.md) | 青 | O(3^N) の bit DP |
| 033 | [区間の同色ペア](problems/033-mo-equal-pairs/problem.md) | 青 | Mo's algorithm |
| 034 | [駅の閉鎖](problems/034-articulation-pairs/problem.md) | 黄 | lowlink（関節点） |
| 035 | [一方通行の宝集め](problems/035-scc-collect/problem.md) | 青 | 強連結成分分解 + DAG DP |
| 036 | [となりは違う数字](problems/036-digit-dp-zigzag/problem.md) | 青 | 桁 DP |
| 037 | [一枚抜けたら](problems/037-knapsack-undo/problem.md) | 青 | 戻す DP |
| 038 | [枝切りゲームの必勝手](problems/038-hackenbush-winning-moves/problem.md) | 黄 | Green Hackenbush（Grundy 数） |
| 039 | [等差数列の余りの和](problems/039-floor-sum-mod/problem.md) | 黄 | floor sum |
| 040 | [歯車のそろう時刻](problems/040-linear-congruences/problem.md) | 黄 | 中国剰余定理（法が互いに素でない場合） |
| 041 | [区間の k 番目](problems/041-persistent-kth/problem.md) | 黄 | 永続セグメント木 |
| 042 | [括弧の反転と判定](problems/042-bracket-flip/problem.md) | 黄 | 遅延評価セグメント木 |
| 043 | [山道の最高地点](problems/043-hld-path-max/problem.md) | 黄 | HL 分解 |
| 044 | [コスパ最強の K 品](problems/044-dinkelbach-ratio/problem.md) | 黄 | 分数計画（Dinkelbach 法） |
| 045 | [気まずくない班分け](problems/045-divide-conquer-dp/problem.md) | 橙 | 分割統治 DP（Monotone Minima） |
| 046 | [辞書順 K 番目の部分文字列](problems/046-suffix-array-kth/problem.md) | 黄 | 接尾辞配列 + LCP 配列 |
| 047 | [回転した文字列との比較](problems/047-z-rotations/problem.md) | 青 | Z アルゴリズム |
| 048 | [回文判定クエリ](problems/048-manacher-queries/problem.md) | 青 | Manacher のアルゴリズム |
| 049 | [キーワードの出現回数](problems/049-aho-corasick-count/problem.md) | 黄 | Aho-Corasick 法 |
| 050 | [収穫の目標達成日](problems/050-parallel-binary-search/problem.md) | 黄 | 並列二分探索 |
| 051 | [ビーズの腕輪](problems/051-burnside-bracelets/problem.md) | 黄 | Burnside の補題 |
| 052 | [交わらない二つの道](problems/052-lgv-two-paths/problem.md) | 黄 | LGV 公式 |
| 053 | [一本だけ道を増やす](problems/053-bridge-tree-diameter/problem.md) | 黄 | 橋木の直径 |
| 054 | [三つの指標で劣る商品](problems/054-cdq-dominance/problem.md) | 黄 | CDQ 分割統治 |
| 055 | [ふりだしに戻るすごろく](problems/055-sugoroku-expectation/problem.md) | 黄 | 期待値 DP（一次式で持つ） |
| 056 | [二つずつ足して XOR](problems/056-xor-of-pair-sums/problem.md) | 黄 | ビットごとの数え上げ |
| 057 | [重すぎるナップサック](problems/057-meet-in-the-middle/problem.md) | 青 | 半分全列挙 |
| 058 | [街灯の点灯計画](problems/058-sliding-window-dp/problem.md) | 青 | スライド最小値 |
| 059 | [三人組の友人](problems/059-triangle-counting/problem.md) | 黄 | 三角形の列挙（次数による向き付け） |
| 060 | [標高差の記録](problems/060-weighted-union-find/problem.md) | 青 | 重み付き Union-Find |
| 061 | [背番号の割り当て](problems/061-reverse-topological-labeling/problem.md) | 黄 | 逆向きのトポロジカルソート |
| 062 | [半額クーポンの旅](problems/062-dijkstra-coupons/problem.md) | 青 | 拡張グラフ上のダイクストラ法 |
| 063 | [札をつなげて一列に](problems/063-euler-dominoes/problem.md) | 黄 | オイラー路（Hierholzer） |
| 064 | [仲の悪い二人は別のチームに](problems/064-bipartite-team-sizes/problem.md) | 青 | 二部グラフ + 部分和（二進分解） |
| 065 | [この道を必ず使う送電網](problems/065-mst-with-edge/problem.md) | 黄 | 最小全域木 + ダブリング |
| 066 | [いちばん遠い村](problems/066-farthest-via-diameter/problem.md) | 青 | 木の直径 |
| 067 | [停留所のグループ分け](problems/067-convex-hull-trick/problem.md) | 黄 | Convex Hull Trick（単調な deque） |
| 068 | [区間の中の値の範囲](problems/068-wavelet-matrix/problem.md) | 黄 | ウェーブレット行列 |
| 069 | [スタンプラリー](problems/069-bitdp-tsp-grid/problem.md) | 青 | bit DP（巡回セールスマン） |
| 070 | [よく通る交差点](problems/070-tree-imos/problem.md) | 青 | 木上のいもす法 + LCA |
| 071 | [書きかけの括弧列](problems/071-ballot-reflection/problem.md) | 黄 | 鏡像原理 |
| 072 | [巨大な二項係数を小さな素数で](problems/072-lucas-binomial/problem.md) | 青 | Lucas の定理 |
| 073 | [すべての電球をつける](problems/073-gf2-elimination/problem.md) | 黄 | mod 2 のガウスの消去法 |
| 074 | [どの色も偶数個](problems/074-xor-hashing-even/problem.md) | 青 | XOR ハッシュ |
| 075 | [新しい道路ができるたびに](problems/075-floyd-incremental/problem.md) | 青 | ワーシャル–フロイド法の差分更新 |
| 076 | [約数に置き換えるゲーム](problems/076-divisor-game-grundy/problem.md) | 黄 | Grundy 数の規則性 |
| 077 | [つながった町の選び方](problems/077-tree-knapsack/problem.md) | 黄 | 二乗の木 DP |
| 078 | [となり同士の入れ替えで並べ直す](problems/078-adjacent-swaps/problem.md) | 青 | 転倒数（重複あり） |
| 079 | [ちょうど K 回の移動](problems/079-matrix-power-walks/problem.md) | 青 | 行列累乗 |
| 080 | [リンドン分解と最小回転](problems/080-lyndon-min-rotation/problem.md) | 黄 | Lyndon 分解（Duval） |
| 081 | [囲まれた格子点](problems/081-pick-theorem/problem.md) | 青 | ピックの定理 |
| 082 | [すべての区間の値幅](problems/082-monotone-stack-sum/problem.md) | 青 | 単調スタックで寄与を数える |
| 083 | [はるか先の項](problems/083-bostan-mori/problem.md) | 黄 | 線形漸化式（Bostan–Mori 法） |
| 084 | [この駅が止まったら](problems/084-dominator-tree/problem.md) | 橙 | 支配木（Lengauer–Tarjan 法） |
| 085 | [同じ形の木](problems/085-tree-isomorphism/problem.md) | 黄 | 木の同型性判定（中心 + AHU） |
| 086 | [区間の中の種類数](problems/086-offline-distinct/problem.md) | 青 | オフラインクエリ + BIT |
| 087 | [仕事の順番](problems/087-forest-linear-extensions/problem.md) | 青 | 木のフック長公式 |
| 088 | [森をつないで一本の木に](problems/088-cayley-forest/problem.md) | 黄 | Prüfer 列（Cayley の公式の一般化） |
| 089 | [上限つきの配り方](problems/089-bounded-stars-and-bars/problem.md) | 青 | 包除原理 + 重複組合せ |
| 090 | [色の違う道路で森を作る](problems/090-matroid-intersection/problem.md) | 橙 | マトロイド交差 |
| 091 | [杭の位置の制約](problems/091-difference-constraints/problem.md) | 青 | 牛ゲー（差分制約系） |
| 092 | [ドミノを敷き詰める](problems/092-domino-profile-dp/problem.md) | 青 | 輪郭線 DP |
| 093 | [全種類そろうまで](problems/093-min-max-inclusion-exclusion/problem.md) | 黄 | min-max 包除 |
| 094 | [余りの総和](problems/094-sum-of-remainders/problem.md) | 青 | 商の列挙 |
| 095 | [区間から選んで最大の XOR](problems/095-range-xor-basis/problem.md) | 黄 | 位置つき XOR 基底 |
| 096 | [大きな数の約数の個数](problems/096-pollard-rho/problem.md) | 黄 | Pollard の rho 法 + Miller–Rabin 素数判定 |
| 097 | [平方根を mod で](problems/097-tonelli-shanks/problem.md) | 黄 | Tonelli–Shanks 法 |
| 098 | [動けなくなったら負け](problems/098-retrograde-analysis/problem.md) | 黄 | 後退解析 |
| 099 | [増えていく文字列の部分文字列](problems/099-suffix-automaton/problem.md) | 黄 | 接尾辞オートマトン |
| 100 | [回文の種類数](problems/100-palindromic-tree/problem.md) | 黄 | 回文木（Eertree） |
| 101 | [仕事の割り当て](problems/101-hungarian/problem.md) | 黄 | ハンガリアン法 |
| 102 | [右と上にしか進めないロボット](problems/102-dilworth-chains/problem.md) | 青 | Dilworth の定理 + LIS |
| 103 | [はがしてもよい貼り紙](problems/103-removable-posters/problem.md) | 青 | 二次元いもす法 + 二次元累積和 |
| 104 | [アルバイトの最大報酬](problems/104-weighted-intervals/problem.md) | 青 | 重み付き区間スケジューリング（DP + 二分探索） |
| 105 | [等間隔の水やり](problems/105-sqrt-watering/problem.md) | 青 | 平方分割（間隔の大小で使い分け） |
| 106 | [ちょうど S 円になる最短の区間](problems/106-window-subset-sum/problem.md) | 黄 | 二つのスタックによる窓の管理 + bitset |
| 107 | [連勤しないシフト](problems/107-no-adjacent-updates/problem.md) | 青 | DP をのせるセグメント木 |
| 108 | [区間の過半数](problems/108-range-majority/problem.md) | 青 | Boyer–Moore の多数決 + セグメント木 |
| 109 | [K 番目に短い道のり](problems/109-kth-shortest-walk/problem.md) | 青 | K 最短路 |
| 110 | [研究室の配属](problems/110-stable-matching/problem.md) | 青 | 安定マッチング（Gale–Shapley） |
| 111 | [ちょうど K 回の隣り合う入れ替え](problems/111-exactly-k-swaps/problem.md) | 青 | 転倒数ごとの順列の数え上げ |
| 112 | [焚き火を囲む三人](problems/112-triangles-around-origin/problem.md) | 青 | 偏角ソート + 尺取り法 |
| 113 | [番号の近い人は別の班に](problems/113-distant-groups/problem.md) | 黄 | 第 2 種スターリング数 |
| 114 | [すべての数列の最大値の和](problems/114-sum-of-maximums/problem.md) | 黄 | べき乗和（ラグランジュ補間） |
| 115 | [後手が勝つニム](problems/115-nim-losing-positions/problem.md) | 黄 | 高速アダマール変換（XOR 畳み込み） |
| 116 | [必ず通る町](problems/116-must-pass-towns/problem.md) | 黄 | Block-Cut Tree（二重頂点連結成分分解） |
| 117 | [拠点を光ファイバーで結ぶ](problems/117-steiner-tree/problem.md) | 黄 | シュタイナー木 |
| 118 | [あいだの分数](problems/118-fraction-between/problem.md) | 黄 | Stern–Brocot 木（連分数） |
| 119 | [ロボットがぶつかる範囲](problems/119-minkowski-collision/problem.md) | 黄 | ミンコフスキー和 |
| 120 | [貸し出し用のシャツ](problems/120-shirt-rental/problem.md) | 黄 | Hall の結婚定理 + セグメント木 |
| 121 | [一斉値下げ](problems/121-segment-tree-beats/problem.md) | 橙 | Segment Tree Beats |
| 122 | [できるだけ多くのペア](problems/122-tutte-matrix/problem.md) | 橙 | Tutte 行列（一般グラフの最大マッチング） |
| 123 | [すべての町の間の通信量](problems/123-gomory-hu/problem.md) | 橙 | Gomory–Hu 木 |
| 124 | [隣り合わない屋台](problems/124-regret-greedy/problem.md) | 黄 | 後悔できる貪欲法 |
| 125 | [いちばん力のある階層](problems/125-long-path-decomposition/problem.md) | 黄 | 長いパス分解 |
| 126 | [ちょうど L だけ歩く旅](problems/126-components-dp/problem.md) | 橙 | 連結成分 DP |

各問題の想定解（Python）は、入出力例との一致と、愚直解とのランダム比較で検証しています。

## 解答を手元でジャッジする

リポジトリをクローンすると、自分で書いた解答を手元でジャッジできます。入出力例に加えて、ランダムに作った小さい入力で愚直解と答えを比べ（Small）、制約いっぱいの大きい入力で実行時間とメモリ使用量を測る（Large）ので、入出力例だけでは見つからない間違いや TLE・MLE にも気づけます。解答は PyPy で実行されます。

### 準備

1. [PyPy](https://pypy.org/download.html)（Python 3 版）をインストールし、ターミナルで `pypy3 --version` か `pypy --version` が動くようにする（PyPy が見つからない場合は、警告を出したうえで通常の Python で実行します）
2. このリポジトリをクローンする

   ```sh
   git clone https://github.com/yura1685/AlgoDrill.git
   ```

   VS Code なら `Ctrl+Shift+P` →「Git: Clone」からでもクローンできます。
3. クローンしたフォルダを VS Code で開く

### ジャッジの仕方（VS Code）

1. `mine/` フォルダに、問題番号から始まる名前で解答を作る（例: `mine/001.py`。別解は `mine/001-2.py` など）
2. そのファイルを開いたまま **`Ctrl+Shift+B`**（Mac は `Cmd+Shift+B`）を押す
3. 下のターミナルに結果が出る

```
Sample 1   AC    0.04s / 2s     45 MiB
Sample 2   AC    0.03s / 2s     44 MiB
Sample 3   AC    0.04s / 2s     45 MiB
Small      ..........W.........W.........  28/30   (. AC  W WA  R RE  T TLE  M MLE)
Large 1    AC    0.64s / 2s    310 MiB   N=200000, random tree
Large 2    TLE     >3s / 2s    290 MiB   N=200000, path
Large 3    AC    0.52s / 2s    305 MiB   N=200000, star
...
Large 10   AC    0.63s / 2s    300 MiB   N=200000, binary tree

==== WA  Small (seed 10) ====
Shrinking the failing case (up to 10 sec) ...
Shrunk: 13 tokens (25 chars) -> 9 tokens (11 chars)   (gen.py seed 179, tried 1051 seeds)
--- input ---
...
--- expected (naive.py) ---
...
--- your output ---
...
(input saved to mine/002-failed-input.txt)

==== TLE  Large 2  N=200000, path ====
stopped after 3 sec
(to get this input: pypy3 problems/002-rerooting-squared-distance/gen_large.py 1 > large.txt)

Result: NG  (40/43 AC, WA 2, TLE 1)
```

- `AC` 正解 / `WA` 不正解 / `RE` 実行時エラー / `TLE` 実行時間制限超過 / `MLE` メモリ制限超過（実行時間とメモリ使用量は手元のパソコンでの目安です）。解答は「制限時間 + 1 秒」で強制終了し、そのときは時間を `>3s` のように表示します
- 時間の右に、解答が使ったメモリの最大値（Windows では最大ワーキングセット、Linux / Mac では最大 RSS）を表示します。問題のメモリ制限（`memory_limit`、ふつうは 1024 MiB）を超えたら、その時点で強制終了して `MLE` にします
- 1 問あたり、入出力例（Sample）・Small 30 件・Large 10 件の計 40 件ほどを、途中で落ちても止めずに全部実行し、最後に件数を集計します
- **Small** は `gen.py` で作った小さい入力（N が 10 前後）で、愚直解 `naive.py` と答えを比べます。入力が小さく時間はほぼかからないので、1 ケースを 1 文字（`.` AC / `W` WA / `R` RE / `T` TLE / `M` MLE）で表して 1 行にまとめます
- **Large** は `gen_large.py` で作った制約いっぱいの入力（ランダムなものと、木ならパスやスターのような重くなりやすい形）で、想定解 `solution.py` と答えを比べ、実行時間とメモリ使用量を測ります。1 ケースずつ判定・時間・メモリを表示します。件数は `tools/judge.py` の `LARGE_CASES` で決めています
- 落ちたケースの詳細は、判定の種類（WA / RE / TLE / MLE）ごとに最初の 1 件だけ、一覧のあとに表示します
  - Sample と Small は、入力・正解・自分の出力（RE ならエラー）を表示します
  - Large は入力が大きいので、最初に答えが食い違った場所だけを表示します。保存しない入力は、作り直すコマンドを表示します
- Small か Large で WA が出たら、WA になる入力（反例）を 1 個だけ `mine/001-failed-input.txt` のように保存します。Small と Large の両方で WA が出たときは、小さい Small の入力（縮小したもの）を保存します。TLE・MLE・RE では保存しません
- Small で落ちた場合は、同じ判定で落ちる入力をもっと小さくできないか自動で探してから（最大 10 秒）、見つかった一番小さい入力を表示します（反例の縮小）。seed を変えながら `gen.py` で入力をたくさん作り、落ちる入力のうち一番小さいもの（数などの個数 → 文字数の順に比べる）を探すしくみです。入力そのものは書き換えないので、縮小した入力も必ず問題の制約を満たします。探す順番は実行のたびに少し変わるため、表示される入力が毎回同じとは限りません
- もっと時間をかけて反例を探したいときは、`Ctrl+Shift+P` →「タスク: タスクの実行」→「AlgoDrill: 反例をじっくり探して縮小」（入出力例を飛ばし、最大 60 秒かけて落ちる入力を探してから、最大 60 秒かけて縮小します。30 件の Small では見つからなかった間違いが見つかることもあります。Large は実行しません）
- 入出力例だけ試したいときは、`Ctrl+Shift+P` →「タスク: タスクの実行」→「AlgoDrill: 入出力例だけジャッジ」。Large を飛ばしたいときは `--no-large` を付けます（下の「ターミナル」を参照）
- `mine/` の中身（`mine/README.md` 以外）は `.gitignore` で Git の管理対象から外してあります

### ジャッジの仕方（ターミナル）

VS Code を使わない場合は、リポジトリのフォルダで次のように実行します。

```sh
pypy3 tools/judge.py mine/001.py          # ファイル名の先頭 3 桁から問題を判断
pypy3 tools/judge.py mine/001.py -n 100   # Small の件数を変える（既定 30）
pypy3 tools/judge.py mine/a.py -p 001     # 問題番号を指定
pypy3 tools/judge.py mine/001.py --samples-only   # 入出力例だけ
pypy3 tools/judge.py mine/001.py --no-large       # Large を飛ばす
pypy3 tools/judge.py mine/001.py --shrink         # 反例をじっくり探して縮小
pypy3 tools/judge.py mine/001.py --shrink-time 30 # 反例の縮小にかける時間（秒、0 で縮小しない）
```

## ディレクトリ構成

```
problems/
  001-weighted-monotone/
    problem.md        問題文（先頭に title / difficulty / tags / time_limit / memory_limit）
    editorial.md      解説
    hints.md          段階的なヒント（「## ヒント 1」「## ヒント 2」。問題ページの下に折りたたんで表示）
    solution.py       解答例（想定解）
    naive.py          愚直解（ランダムテストの答え合わせ用）
    gen.py            小さいランダムケースの生成器（`python gen.py <seed>`）
    gen_large.py      制約いっぱいのケースの生成器（`python gen_large.py <seed>`、ケースの説明を標準エラー出力に出す。ジャッジは seed 0〜9 の 10 回呼ぶ）
    samples/
      01.in 01.out    入出力例
      01.md           入出力例の補足説明（任意）
mine/                 解答を置くフォルダ（Git の管理対象外）
tools/
  judge.py            解答のジャッジ
  judge.cmd           Windows でジャッジを起動するためのスクリプト
  verify.py           想定解の検証（入出力例・愚直解とのランダム比較・最大ケースの実行時間）
  build.py            サイトの HTML を生成
  assets/             サイトの CSS・JavaScript・favicon
.vscode/tasks.json    Ctrl+Shift+B でジャッジするための VS Code の設定
```

## サイトのビルドと検証

```sh
# 想定解の検証（入出力例との一致 + 愚直解とのランダム比較）
python tools/verify.py
python tools/verify.py 003 -n 1000   # 問題を絞って件数を指定
python tools/verify.py --large       # 最大ケースで想定解が制限時間内に終わるか（PyPy で実行、CI では実行しない）

# site/ に HTML を生成（標準ライブラリのみで動作）
python tools/build.py
```

生成された `site/index.html` をブラウザで開くと確認できます。Markdown と数式はブラウザ側で marked.js と KaTeX によって描画されます。
