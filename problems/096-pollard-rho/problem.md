---
title: 大きな数の約数の個数
difficulty: yellow
tags: [素因数分解, Pollard の rho 法, Miller–Rabin 素数判定]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

$T$ 個の正整数 $N_1, N_2, \ldots, N_T$ が与えられます。それぞれについて、正の約数の個数を求めてください。

## 制約

- $1 \leq T \leq 100$
- $1 \leq N_i \leq 10^{18}$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
T
N_1
N_2
...
N_T
```

## 出力

$T$ 行出力せよ。$i$ 行目には $N_i$ の正の約数の個数を出力せよ。
