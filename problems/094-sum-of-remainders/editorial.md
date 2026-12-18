## 余りを商で書く

$N \bmod i = N - i \left\lfloor \dfrac{N}{i} \right\rfloor$ なので、

$$
\sum_{i=1}^{M} (N \bmod i) = NM - \sum_{i=1}^{M} i \left\lfloor \frac{N}{i} \right\rfloor
$$

です。$i > N$ のとき $\lfloor N / i \rfloor = 0$ なので、右の和は $i \leq \min(N, M)$ の範囲だけ考えれば十分です。それでも $10^{12}$ 項あるので、$1$ 項ずつは計算できません。

## 商は O(√N) 種類しかない

$\lfloor N / i \rfloor$ の値は、$i$ を $1$ から増やしていくと **$2\sqrt{N}$ 種類程度しか現れません**。

- $i \leq \sqrt{N}$ の $i$ は $\sqrt{N}$ 個しかない
- $i > \sqrt{N}$ なら $\lfloor N / i \rfloor < \sqrt{N}$ なので、値は $\sqrt{N}$ 種類以下

さらに、同じ商 $q = \lfloor N / i \rfloor$ を持つ $i$ は連続した区間になり、その右端は

$$
j = \left\lfloor \frac{N}{q} \right\rfloor
$$

です（$\lfloor N / k \rfloor \geq q \iff kq \leq N \iff k \leq \lfloor N / q \rfloor$ より）。

## 区間ごとにまとめて足す

$i$ から始まる区間 $[i, j]$ では商が一定値 $q$ なので、その区間の寄与は

$$
q \cdot (i + (i+1) + \cdots + j) = q \cdot \frac{(i + j)(j - i + 1)}{2}
$$

と $O(1)$ で計算できます。$j$ は $\min(N, M)$ を超えないように切り詰め、次は $i = j + 1$ から続けます。区間の個数は $O(\sqrt{N})$ なので、全体の計算量も $O(\sqrt{N})$ です。

## 補足

- 「$\lfloor N / i \rfloor$ が同じ値をとる区間ごとにまとめる」手法は、約数関数の和 $\sum_{k \leq N} \sigma(k) = \sum_{i \leq N} i \lfloor N / i \rfloor$ や、メビウス関数を使った数え上げなど、数論の問題で頻繁に使われます。
- Python 以外の言語では、$NM$ や途中の和が $64$ ビット整数に収まらないので、こまめに $998244353$ で割った余りをとる必要があります（$\dfrac{(i+j)(j-i+1)}{2}$ は、$2$ で割ってから余りをとるか、$2$ の逆元を掛けます）。
