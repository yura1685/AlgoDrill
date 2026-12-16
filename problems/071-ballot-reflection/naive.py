from itertools import product

T = int(input())
for _ in range(T):
    n, P = input().split()
    N = int(n)
    m = 2 * N - len(P)
    cnt = 0
    for rest in product('()', repeat=m):
        d = 0
        ok = True
        for c in P + ''.join(rest):
            d += 1 if c == '(' else -1
            if d < 0:
                ok = False
                break
        if ok and d == 0:
            cnt += 1
    print(cnt % 998244353)
