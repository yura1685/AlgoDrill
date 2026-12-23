---
title: 区間の k 番目
difficulty: yellow
tags: [永続セグメント木, 座標圧縮, セグメント木上の二分探索]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

$Q$ 個の質問に答えてください。$j$ 番目の質問では整数 $l_j, r_j, k_j$ が与えられるので、$A_{l_j}, A_{l_j + 1}, \ldots, A_{r_j}$ を小さい順に並べたときの $k_j$ 番目の値を答えてください。

## 制約

- $1 \leq N \leq 5 \times 10^4$
- $1 \leq Q \leq 5 \times 10^4$
- $-10^9 \leq A_i \leq 10^9$
- $1 \leq l_j \leq r_j \leq N$
- $1 \leq k_j \leq r_j - l_j + 1$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N Q
A_1 A_2 ... A_N
l_1 r_1 k_1
l_2 r_2 k_2
...
l_Q r_Q k_Q
```

## 出力

$Q$ 行出力せよ。$j$ 行目には $j$ 番目の質問の答えを出力せよ。
