## 余りを切り捨てに直す

$x \bmod M = x - M \lfloor x / M \rfloor$ なので、

$$
\sum_{i=0}^{N-1} \bigl( (Ai + B) \bmod M \bigr)
= A \cdot \frac{N(N-1)}{2} + BN - M \cdot \underbrace{\sum_{i=0}^{N-1} \left\lfloor \frac{Ai + B}{M} \right\rfloor}_{S(N, M, A, B)}
$$

です。$N$ が最大 $10^9$ なので、$S$ を $1$ 項ずつ足すことはできません。この $S$ を **floor sum** といいます。

## floor sum の計算

### $A \geq M$ や $B \geq M$ の場合

$A = qM + A'$（$0 \leq A' < M$）とすると $\lfloor (Ai + B)/M \rfloor = qi + \lfloor (A'i + B)/M \rfloor$ なので

$$
S(N, M, A, B) = q \cdot \frac{N(N-1)}{2} + S(N, M, A', B)
$$

です。$B$ についても同様に $B = rM + B'$ として $rN$ を取り出せます。以下、$0 \leq A, B < M$ とします。

### 格子点の数え上げとして見る

$S$ は、各 $i = 0, \ldots, N-1$ について $1 \leq y \leq (Ai + B)/M$ を満たす整数 $y$ の個数の和、つまり直線 $y = (Ax + B)/M$ の下にある格子点 $(x, y)$（$0 \leq x < N$、$y \geq 1$）の個数です。

これを **$y$ ごとに数え直します**。$y_{\max} = \lfloor (A(N-1) + B)/M \rfloor$ とし、$x$ の条件 $Ax + B \geq My$ すなわち $x \geq \lceil (My - B)/A \rceil$ を使うと、$y$ ごとの個数は $N - \lceil (My - B)/A \rceil$ です。整理すると、$Y = A N + B$ として

$$
S(N, M, A, B) = S\left(\left\lfloor \frac{Y}{M} \right\rfloor,\ A,\ M,\ Y \bmod M\right)
$$

という形になります（$x$ 軸と $y$ 軸を入れ替えて、端の調整をした形です）。

新しい問題では「割る数」が $M$ から $A$（$< M$）に変わり、次のステップで $M \bmod A$ に減ります。これは **ユークリッドの互除法** と同じ動きなので、ステップ数は $O(\log M)$ です。

## 実装

```python
def floor_sum(n, m, a, b):
    ans = 0
    while True:
        if a >= m:
            ans += (n - 1) * n // 2 * (a // m)
            a %= m
        if b >= m:
            ans += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            break
        n, b = divmod(y, m)
        m, a = a, m
    return ans
```

$1$ ケースあたり $O(\log M)$ で、全体で $O(T \log M)$ です。

## 補足

- この実装は AtCoder Library の `floor_sum` と同じものです。
- 「直線の下の格子点の個数」は、二乗和や $\sum i \lfloor (Ai+B)/M \rfloor$ などの拡張も同じ互除法の形で計算できます。
