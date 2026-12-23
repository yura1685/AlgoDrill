---
title: 選ばれた頂点の距離の和
difficulty: yellow
tags: [仮想木（Auxiliary Tree）, LCA, オイラーツアー, 寄与の計算]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$N$ 頂点の木があります。頂点には $1$ から $N$ までの番号が付いており、$i$ 番目の辺は頂点 $u_i$ と頂点 $v_i$ を結ぶ長さ $w_i$ の辺です。頂点 $x, y$ の距離 $\mathrm{dist}(x, y)$ を、$x$ と $y$ を結ぶパス上の辺の長さの総和とします。

$Q$ 個のクエリに答えてください。$j$ 番目のクエリでは、相異なる $k_j$ 個の頂点 $c_{j,1}, c_{j,2}, \ldots, c_{j,k_j}$ が与えられます。これらの頂点から $2$ つを選ぶすべての組についての距離の総和

$$
\sum_{1 \leq s < t \leq k_j} \mathrm{dist}(c_{j,s}, c_{j,t})
$$

を求めてください。

## 制約

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq u_i, v_i \leq N$
- $1 \leq w_i \leq 10^9$
- 与えられるグラフは木
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq k_j \leq N$
- $1 \leq c_{j,s} \leq N$
- 各クエリについて、$c_{j,1}, \ldots, c_{j,k_j}$ は相異なる
- $\sum_j k_j \leq 2 \times 10^5$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
u_1 v_1 w_1
...
u_{N-1} v_{N-1} w_{N-1}
Q
k_1 c_{1,1} c_{1,2} ... c_{1,k_1}
...
k_Q c_{Q,1} c_{Q,2} ... c_{Q,k_Q}
```

## 出力

$Q$ 行出力せよ。$j$ 行目には $j$ 番目のクエリの答えを出力せよ。
