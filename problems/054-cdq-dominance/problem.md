---
title: 三つの指標で劣る商品
difficulty: yellow
tags: [CDQ 分割統治, Binary Indexed Tree, 3 次元の支配関係, オフライン]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$N$ 個の商品があり、商品 $i$ の価格は $a_i$、重さは $b_i$、配送日数は $c_i$ です。

$i = 1, 2, \ldots, N$ のそれぞれについて、$j \neq i$ であって

$$
a_j \leq a_i,\quad b_j \leq b_i,\quad c_j \leq c_i
$$

をすべて満たす商品 $j$ の個数を求めてください。

## 制約

- $1 \leq N \leq 5 \times 10^4$
- $1 \leq a_i, b_i, c_i \leq 10^9$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N
a_1 b_1 c_1
a_2 b_2 c_2
...
a_N b_N c_N
```

## 出力

$N$ 行出力せよ。$i$ 行目には商品 $i$ に対する答えを出力せよ。
