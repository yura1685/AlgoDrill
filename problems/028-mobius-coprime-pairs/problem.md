---
title: 最大公約数がちょうど K
difficulty: yellow
tags: [メビウス関数, メビウス反転, 商の列挙, エラトステネスの篩]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$Q$ 個のクエリに答えてください。$i$ 番目のクエリでは正整数 $N_i, M_i, K_i$ が与えられます。

$1 \leq a \leq N_i$、$1 \leq b \leq M_i$ を満たす整数の組 $(a, b)$ であって、$\gcd(a, b) = K_i$ となるものの個数を求めてください。

## 制約

- $1 \leq Q \leq 2000$
- $1 \leq N_i, M_i \leq 10^6$
- $1 \leq K_i \leq 10^6$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
Q
N_1 M_1 K_1
...
N_Q M_Q K_Q
```

## 出力

$Q$ 行出力せよ。$i$ 行目には $i$ 番目のクエリの答えを出力せよ。
