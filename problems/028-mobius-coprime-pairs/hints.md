## ヒント 1

$\gcd(a, b) = K$ は、$a = Ka'$、$b = Kb'$ で $\gcd(a', b') = 1$ と言い換えられます。互いに素な組を直接数えるのは難しいですが、「$d$ が $a', b'$ の両方を割り切る組」の数はすぐにわかります。

## ヒント 2

メビウス関数を使うと、互いに素な組の数は $\sum_{d} \mu(d) \lfloor n/d \rfloor \lfloor m/d \rfloor$ です。$\lfloor n/d \rfloor$ と $\lfloor m/d \rfloor$ が変わらない $d$ の範囲をまとめれば（商の列挙）、$\mu$ の累積和を篩で前計算しておくことで、各クエリ $O(\sqrt{n} + \sqrt{m})$ で求まります。
