## 素直な DP

$\mathrm{cost}(l, r)$ を「生徒 $l+1, \ldots, r$（半開区間 $[l, r)$）を $1$ つの班にしたときの気まずさ」とし、

$$
\mathrm{dp}_k(i) = \min_{j < i} \bigl( \mathrm{dp}_{k-1}(j) + \mathrm{cost}(j, i) \bigr)
$$

を「先頭 $i$ 人を $k$ 個の班に分けたときの最小値」とします。答えは $\mathrm{dp}_K(N)$ です。このままでは $O(KN^2)$ 回の $\mathrm{cost}$ の計算が必要で、間に合いません。

## 最適な区切りの単調性

$\mathrm{opt}_k(i)$ を、$\mathrm{dp}_k(i)$ の最小値を達成する $j$ （複数あれば最小のもの）とします。この問題では

$$
\mathrm{opt}_k(i) \leq \mathrm{opt}_k(i + 1)
$$

が成り立ちます。これは $\mathrm{cost}$ が次の **Monge 性**（四角不等式）を満たすことから従います。$a \leq b \leq c \leq d$ に対して

$$
\mathrm{cost}(a, c) + \mathrm{cost}(b, d) \leq \mathrm{cost}(a, d) + \mathrm{cost}(b, c)
$$

実際、右辺から左辺を引くと、「$[a, b)$ の生徒と $[c, d)$ の生徒からなる同じ中学の組」の個数になり、$0$ 以上です。

（単調性の証明の概略：$i < i'$ で $j' = \mathrm{opt}(i') < j = \mathrm{opt}(i)$ だったとすると、$j' < j \leq i < i'$ に四角不等式を使うと、$i$ で $j'$ を、$i'$ で $j$ を選んでも合計が悪くならないことが示せ、$\mathrm{opt}$ の選び方に矛盾します。）

## 分割統治（Monotone Minima）

$\mathrm{opt}$ が単調なら、各 $k$ について $\mathrm{dp}_k$ を次のように求められます。

- $\mathrm{dp}_k(i)$（$lo \leq i \leq hi$）を、最適な $j$ が $[optlo, opthi]$ にあるとわかっている状態で求める関数 $\mathrm{rec}(lo, hi, optlo, opthi)$ を考えます。
- 中央の $mid$ について $j \in [optlo, \min(mid - 1, opthi)]$ を全部試して $\mathrm{opt}(mid)$ を求めます。
- 左半分は $\mathrm{rec}(lo, mid - 1, optlo, \mathrm{opt}(mid))$、右半分は $\mathrm{rec}(mid + 1, hi, \mathrm{opt}(mid), opthi)$ と再帰します。

再帰の各段で試す $j$ の個数の合計は $O(N)$ で、段数は $O(\log N)$ なので、$1$ つの $k$ あたり $O(N \log N)$ 回の $\mathrm{cost}$ の評価で済みます。

## cost の計算

$\mathrm{cost}(l, r)$ を毎回 $O(1)$ で求めるのは難しいですが、**区間 $[l, r)$ の端を $1$ つ動かしたときの変化は $O(1)$** で計算できます（各中学の人数 $\mathrm{cnt}$ を持っておき、$1$ 人加えるときは $\mathrm{cnt}$ 分増える、など。Mo's algorithm と同じ要領です）。

分割統治の中で $\mathrm{cost}$ を呼ぶ順番を見ると、

- 同じ $mid$ の中では $j$ が $1$ ずつ増えるだけ
- $mid$ から次の再帰先へ移るときの端の移動量は、その再帰の区間の長さ程度

なので、前回の区間から端を動かして計算すると、端の移動量の合計も $1$ つの $k$ あたり $O(N \log N)$ になります。

全体の計算量は $O(KN \log N)$ です。

## 補足

- この問題では区間が $K$ 個と決まっているので分割統治を使いましたが、$\mathrm{dp}_K(N)$ が $K$ について凸であることを使う Alien DP（ラグランジュ緩和）と組み合わせる方法もあります。
- 四角不等式から $\mathrm{opt}$ の単調性が従うことは、Knuth–Yao の高速化と同じ系統の議論です。
