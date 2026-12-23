## ヒント 1

$N \bmod i = N - i \lfloor N/i \rfloor$ なので、$\sum_i i \lfloor N/i \rfloor$ が求まれば答えが出ます。$\lfloor N/i \rfloor$ は $i$ を動かしたとき、何種類の値をとるでしょうか。

## ヒント 2

$\lfloor N/i \rfloor$ は $O(\sqrt{N})$ 種類で、同じ商 $q$ を持つ $i$ は連続した区間 $[i, \lfloor N/q \rfloor]$ になります（商の列挙）。区間ごとに $q \times (i \text{ の和})$ を等差数列の和で足します。$M$ を超える部分と $N$ より大きい $i$ に注意します。
