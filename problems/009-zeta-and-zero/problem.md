---
title: 共通ビットなし
difficulty: blue
tags: [高速ゼータ変換, bit DP, 部分集合和]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の非負整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

$i = 1, 2, \ldots, N$ のそれぞれについて、次の条件を満たす整数 $j$ の個数を求めてください。

- $1 \leq j \leq N$ かつ $j \neq i$
- $A_i \mathbin{\&} A_j = 0$

ここで $\&$ はビットごとの論理積を表します。

## 制約

- $1 \leq N \leq 2 \times 10^5$
- $0 \leq A_i < 2^{20}$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
A_1 A_2 ... A_N
```

## 出力

$N$ 行出力せよ。$i$ 行目には $i$ に対する答えを出力せよ。
