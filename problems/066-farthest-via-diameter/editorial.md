## 直径の端点が最も遠い

木の **直径**（最も遠い $2$ 頂点の組）の端点を $a, b$ とします。このとき、**どの頂点 $v$ についても、$v$ から最も遠い頂点として $a$ か $b$ のどちらかがとれる** という重要な性質があります。したがって答えは

$$
\max\bigl(\mathrm{dist}(v, a),\ \mathrm{dist}(v, b)\bigr)
$$

で、$a$ からの距離と $b$ からの距離を $1$ 回ずつ求めれば、すべての頂点の答えがわかります。

### 性質の証明

任意の頂点 $v, x$ について $\mathrm{dist}(v, x) \leq \max(\mathrm{dist}(v, a), \mathrm{dist}(v, b))$ を示します。直径のパス $a - b$ 上で $v$ に最も近い頂点を $p$、$x$ に最も近い頂点を $q$ とします。

**$p \neq q$ の場合**：$q$ が $p$ より $b$ 側にあるとします（逆も同様）。$v$ から $x$ へは $v \to p \to q \to x$ と進むので

$$
\mathrm{dist}(v, x) = \mathrm{dist}(v, p) + \mathrm{dist}(p, q) + \mathrm{dist}(q, x)
$$

です。もし $\mathrm{dist}(q, x) > \mathrm{dist}(q, b)$ なら、$a \to q \to x$ が直径より長くなり矛盾するので $\mathrm{dist}(q, x) \leq \mathrm{dist}(q, b)$ です。よって $\mathrm{dist}(v, x) \leq \mathrm{dist}(v, p) + \mathrm{dist}(p, b) = \mathrm{dist}(v, b)$ です。

**$p = q$ の場合**：同様に直径の最大性から $\mathrm{dist}(p, x) \leq \mathrm{dist}(p, a)$ なので、

$$
\mathrm{dist}(v, x) \leq \mathrm{dist}(v, p) + \mathrm{dist}(p, x) \leq \mathrm{dist}(v, p) + \mathrm{dist}(p, a) = \mathrm{dist}(v, a)
$$

です。

## 直径の求め方

1. 任意の頂点（例えば頂点 $1$）から最も遠い頂点を $a$ とする
2. $a$ から最も遠い頂点を $b$ とする

とすれば、$a, b$ は直径の端点です（1 で求めた $a$ が直径の端点になることも、上と同様の議論で示せます）。

木なので、距離は BFS（または DFS）で辺の重みを足していけば求まります。全体で BFS $3$ 回、計算量は $O(N)$ です。

## 補足

- 全方位木 DP でも同じ答えが求められますが、「最も遠い頂点」に関しては直径を使う方法が簡潔です。
- この性質は「各頂点からの距離の最大値（離心数）」の最小値、つまり木の中心を求めるときにも使われます。
