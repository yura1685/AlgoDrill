## $K = 1$ に帰着する

$\gcd(a, b) = K$ となるのは、$a = K a'$、$b = K b'$ と書けて $\gcd(a', b') = 1$ のときです。$a' \leq \lfloor N / K \rfloor$、$b' \leq \lfloor M / K \rfloor$ なので、$n = \lfloor N/K \rfloor$、$m = \lfloor M/K \rfloor$ とおけば、**互いに素な組** $(a', b')$ を数える問題になります。

## メビウス関数による包除

$\gcd(a, b) = 1$ を直接数えるのは難しいですが、「$d$ が $a$ と $b$ の両方を割り切る組」なら $\lfloor n/d \rfloor \cdot \lfloor m/d \rfloor$ 個とすぐに数えられます。これを包除原理で組み合わせます。

**メビウス関数** $\mu(d)$ を

$$
\mu(d) = \begin{cases} 1 & (d = 1) \\ (-1)^k & (d \text{ が相異なる } k \text{ 個の素数の積}) \\ 0 & (d \text{ がある素数の } 2 \text{ 乗で割り切れる}) \end{cases}
$$

と定めると、正整数 $g$ について

$$
\sum_{d \mid g} \mu(d) = \begin{cases} 1 & (g = 1) \\ 0 & (g > 1) \end{cases}
$$

が成り立ちます（$g$ の相異なる素因数が $k \geq 1$ 個なら、和は $\sum_{j} \binom{k}{j} (-1)^j = 0$）。$g = \gcd(a, b)$ として足し合わせると

$$
\#\{(a, b) \mid \gcd(a, b) = 1\} = \sum_{a, b} \sum_{d \mid \gcd(a, b)} \mu(d) = \sum_{d \geq 1} \mu(d) \left\lfloor \frac{n}{d} \right\rfloor \left\lfloor \frac{m}{d} \right\rfloor
$$

となります（和の順序を入れ替え、$d$ が両方を割り切る組を数えました）。

$\mu$ は篩で $10^6$ まで前計算できます。各素数 $p$ について、$p$ の倍数の $\mu$ の符号を反転し、$p^2$ の倍数の $\mu$ を $0$ にすればよいです。

## 商の列挙（$O(\sqrt{n})$ 個のブロック）

このままでは $1$ クエリに $O(\min(n, m))$ かかり、全体で $2 \times 10^9$ 回の計算になってしまいます。

ここで、$\lfloor n / d \rfloor$ は $d$ を動かしても **$O(\sqrt{n})$ 種類の値しかとらない** ことを使います（$d \leq \sqrt n$ なら $d$ が $\sqrt n$ 通り、$d > \sqrt n$ なら商が $\sqrt n$ 未満）。商 $q = \lfloor n/d \rfloor$ が同じ $d$ の範囲は $d \leq \lfloor n / q \rfloor$ までです。$\lfloor n/d \rfloor$ と $\lfloor m/d \rfloor$ の両方が一定になる区間 $[d, e]$ は

$$
e = \min\left( \left\lfloor \frac{n}{\lfloor n/d \rfloor} \right\rfloor, \left\lfloor \frac{m}{\lfloor m/d \rfloor} \right\rfloor \right)
$$

で、区間の数は $O(\sqrt{n} + \sqrt{m})$ です。$\mu$ の累積和 $S(x) = \sum_{d \leq x} \mu(d)$ を用意しておけば、区間ごとに $(S(e) - S(d - 1)) \cdot \lfloor n/d \rfloor \cdot \lfloor m/d \rfloor$ を足すだけです。

全体の計算量は、篩が $O(L \log \log L)$（$L = 10^6$）、クエリが $O(Q \sqrt{L})$ です。

## 補足

- 「$\gcd$ が $1$」をメビウス関数の和に置き換えるのは、約数に関する数え上げの定番の変形です（$[\gcd = 1] = \sum_{d \mid \gcd} \mu(d)$）。
- $\lfloor n/d \rfloor$ の値ごとにまとめる「商の列挙」は、$\sum_{d=1}^{n} \lfloor n/d \rfloor$ のような和を $O(\sqrt{n})$ で計算するときにも使います。
- $n = m$ のときの答えは $2 \sum_{k=1}^{n} \varphi(k) - 1$（$\varphi$ はオイラーのトーシェント関数）とも書けます。
