## ヒント 1

答えを $x = im + j$（$0 \le j < m$）と書くと、$A^j \equiv B \cdot (A^{-m})^i$ です。$A^j$ の値をあらかじめ辞書にしておけば、$i$ を順に試すだけで済みます。$m$ はいくつにするのがよいでしょうか。

## ヒント 2

Baby-step Giant-step で、前計算（baby-step）は $O(m)$、クエリ 1 回（giant-step）は $O(P / m)$ です。クエリが $Q$ 個あるので、$m \approx \sqrt{PQ}$ と大きめに取って前計算を 1 回だけ行い、合計 $O(m + QP/m)$ を最小にします。
