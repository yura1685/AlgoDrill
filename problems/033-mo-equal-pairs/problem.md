---
title: 区間の同色ペア
difficulty: blue
tags: [Mo's algorithm, 平方分割, クエリの先読み]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$N$ 個の玉が一列に並んでいて、左から $i$ 番目の玉の色は $A_i$ です。

$Q$ 個の質問に答えてください。$j$ 番目の質問では整数 $l_j, r_j$ が与えられるので、$l_j \leq x < y \leq r_j$ かつ $A_x = A_y$ を満たす組 $(x, y)$ の個数を答えてください。

## 制約

- $1 \leq N \leq 5 \times 10^4$
- $1 \leq Q \leq 5 \times 10^4$
- $1 \leq A_i \leq N$
- $1 \leq l_j \leq r_j \leq N$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N Q
A_1 A_2 ... A_N
l_1 r_1
l_2 r_2
...
l_Q r_Q
```

## 出力

$Q$ 行出力せよ。$j$ 行目には $j$ 番目の質問の答えを出力せよ。
