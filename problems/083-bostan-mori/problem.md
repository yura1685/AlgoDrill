---
title: はるか先の項
difficulty: yellow
tags: [線形漸化式, Bostan–Mori 法, 形式的冪級数]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

数列 $a_1, a_2, a_3, \ldots$ は、最初の $K$ 項 $a_1, \ldots, a_K$ が与えられ、$n > K$ については

$$
a_n = c_1 a_{n-1} + c_2 a_{n-2} + \cdots + c_K a_{n-K}
$$

で定められます。

$a_N$ を $998244353$ で割った余りを求めてください。

## 制約

- $1 \leq K \leq 200$
- $1 \leq N \leq 10^{18}$
- $0 \leq a_i < 998244353$
- $0 \leq c_i < 998244353$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
K N
a_1 a_2 ... a_K
c_1 c_2 ... c_K
```

## 出力

$a_N$ を $998244353$ で割った余りを出力せよ。
