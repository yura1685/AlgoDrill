---
title: 余りの総和
difficulty: blue
tags: [商の列挙, 数論, 区間ごとにまとめる]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

正整数 $N, M$ が与えられます。

$$
\sum_{i=1}^{M} (N \bmod i) = (N \bmod 1) + (N \bmod 2) + \cdots + (N \bmod M)
$$

を $998244353$ で割った余りを求めてください。ここで $N \bmod i$ は $N$ を $i$ で割った余りです。

## 制約

- $1 \leq N, M \leq 10^{12}$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N M
```

## 出力

答えを $998244353$ で割った余りを出力せよ。
