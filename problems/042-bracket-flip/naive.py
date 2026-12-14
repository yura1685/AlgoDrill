N, Q = map(int, input().split())
S = list(input())
for _ in range(Q):
    t, l, r = map(int, input().split())
    if t == 1:
        for i in range(l - 1, r):
            S[i] = '(' if S[i] == ')' else ')'
    else:
        d = 0
        ok = True
        for i in range(l - 1, r):
            d += 1 if S[i] == '(' else -1
            if d < 0:
                ok = False
        print('Yes' if ok and d == 0 else 'No')
