---
title: 等差数列の余りの和
difficulty: yellow
tags: [floor sum, ユークリッドの互除法, 格子点の数え上げ, 数学]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$T$ 個のテストケースが与えられます。各テストケースでは整数 $N, M, A, B$ が与えられるので、

$$
\sum_{i=0}^{N-1} \bigl( (A i + B) \bmod M \bigr)
$$

を求めてください。ここで $x \bmod M$ は $x$ を $M$ で割った余りです。

## 制約

- $1 \leq T \leq 10^5$
- $1 \leq N \leq 10^9$
- $1 \leq M \leq 10^9$
- $0 \leq A, B \leq 10^9$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
T
N_1 M_1 A_1 B_1
N_2 M_2 A_2 B_2
...
N_T M_T A_T B_T
```

## 出力

$T$ 行出力せよ。$k$ 行目には $k$ 番目のテストケースの答えを出力せよ。
