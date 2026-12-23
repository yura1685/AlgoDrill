---
title: 二つずつ足して XOR
difficulty: yellow
tags: [ビットごとに考える, 二分探索, XOR, 数え上げ]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の非負整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

$1 \leq i < j \leq N$ を満たすすべての組 $(i, j)$ について $A_i + A_j$ を計算し、それら $\dfrac{N(N-1)}{2}$ 個の値すべての排他的論理和（XOR）を求めてください。

## 制約

- $2 \leq N \leq 10^5$
- $0 \leq A_i \leq 10^8$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
A_1 A_2 ... A_N
```

## 出力

答えを出力せよ。
