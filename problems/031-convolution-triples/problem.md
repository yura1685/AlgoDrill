---
title: 二つの和が三つ目
difficulty: yellow
tags: [畳み込み, FFT, 数え上げ, 多倍長整数]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の正整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

相異なる $3$ つの添字 $i, j, k$ であって、$i < j$ かつ $A_i + A_j = A_k$ を満たすものの組 $(i, j, k)$ の個数を求めてください。

## 制約

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 2 \times 10^5$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
A_1 A_2 ... A_N
```

## 出力

答えを出力せよ。
