---
title: 区間の中の値の範囲
difficulty: yellow
tags: [ウェーブレット行列, 完備辞書, 座標圧縮, オンラインクエリ]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

長さ $N$ の非負整数列 $A = (A_1, A_2, \ldots, A_N)$ が与えられます。

$Q$ 個の質問に **順に** 答えてください。$j$ 番目の質問は $4$ つの整数 $l'_j, r'_j, a'_j, b'_j$ で与えられます。直前の質問の答えを $\mathrm{last}$（$1$ 番目の質問では $\mathrm{last} = 0$）として

$$
l = l'_j \oplus \mathrm{last},\quad r = r'_j \oplus \mathrm{last},\quad a = a'_j \oplus \mathrm{last},\quad b = b'_j \oplus \mathrm{last}
$$

とします（$\oplus$ はビットごとの排他的論理和）。$l \leq i \leq r$ かつ $a \leq A_i \leq b$ を満たす $i$ の個数を答えてください。

## 制約

- $1 \leq N \leq 5 \times 10^4$
- $1 \leq Q \leq 5 \times 10^4$
- $0 \leq A_i \leq 10^9$
- 復元した値は $1 \leq l \leq r \leq N$、$0 \leq a \leq b \leq 10^9$ を満たす
- $0 \leq l'_j, r'_j, a'_j, b'_j < 2^{30}$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
N Q
A_1 A_2 ... A_N
l'_1 r'_1 a'_1 b'_1
l'_2 r'_2 a'_2 b'_2
...
l'_Q r'_Q a'_Q b'_Q
```

## 出力

$Q$ 行出力せよ。$j$ 行目には $j$ 番目の質問の答えを出力せよ。
