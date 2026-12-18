---
title: すべての区間の値幅
difficulty: 1800
tags: [単調スタック, 寄与の数え上げ, 主客転倒]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

$1 \leq l \leq r \leq N$ を満たすすべての組 $(l, r)$ について、区間 $A_l, \ldots, A_r$ の最大値から最小値を引いた値を求め、その総和を出力してください。

## 制約

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
A_1 A_2 ... A_N
```

## 出力

答えを出力せよ。
