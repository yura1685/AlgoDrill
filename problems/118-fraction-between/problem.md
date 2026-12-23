---
title: あいだの分数
difficulty: yellow
tags: [Stern–Brocot 木, 連分数, ユークリッドの互除法]
time_limit: 3 sec
memory_limit: 1024 MiB
---

## 問題文

$2$ つの分数 $\dfrac{A}{B}, \dfrac{C}{D}$（$\dfrac{A}{B} < \dfrac{C}{D}$）が与えられます。

$$
\frac{A}{B} < \frac{p}{q} < \frac{C}{D}
$$

を満たす正の整数の組 $(p, q)$ のうち、$q$ が最小のものを求めてください。$q$ が最小のものが複数ある場合は、その中で $p$ が最小のものを求めてください。

$T$ 個のテストケースについて答えてください。

## 制約

- $1 \leq T \leq 10^5$
- $0 \leq A \leq 10^{18}$
- $1 \leq B, C, D \leq 10^{18}$
- $\dfrac{A}{B} < \dfrac{C}{D}$
- 入力はすべて整数

## 入力

入力は以下の形式で標準入力から与えられる。

```
T
case_1
case_2
...
case_T
```

各テストケースは以下の形式で与えられる。

```
A B C D
```

## 出力

$T$ 行出力せよ。$i$ 行目には、$i$ 番目のテストケースについての答えの $p$ と $q$ を、この順に空白区切りで出力せよ。
