T = int(input())
ans = []
for _ in range(T):
    a, b, c, d = map(int, input().split())
    fs = []  # 引いた整数部分の列
    while True:
        f = a // b
        if (f + 1) * d < c:  # あいだに整数がある（d = 0 は無限大を表す）
            p, q = f + 1, 1
            break
        fs.append(f)
        a, b, c, d = d, c - f * d, b, a - f * b  # f を引いてから逆数を取る
    for f in reversed(fs):
        p, q = f * p + q, p
    ans.append(f'{p} {q}')
print('\n'.join(ans))
