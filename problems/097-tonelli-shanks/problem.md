---
title: 平方根を mod で
difficulty: yellow
tags: [平方剰余, Tonelli–Shanks 法, オイラーの規準]
time_limit: 2 sec
memory_limit: 1024 MiB
---

## 問題文

$T$ 個の質問に答えてください。$i$ 番目の質問では、整数 $A_i$ と素数 $P_i$ が与えられます。

$$
x^2 \equiv A_i \pmod{P_i}
$$

を満たす整数 $x$（$0 \leq x < P_i$）のうち最小のものを出力してください。そのような $x$ が存在しない場合は `-1` を出力してください。

## 制約

- $1 \leq T \leq 5 \times 10^4$
- $2 \leq P_i \leq 10^9$
- $P_i$ は素数
- $0 \leq A_i < P_i$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
T
A_1 P_1
A_2 P_2
...
A_T P_T
```

## 出力

$T$ 行出力せよ。$i$ 行目には $i$ 番目の質問の答えを出力せよ。
