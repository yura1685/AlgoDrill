N, Q = map(int, input().split())
S = input()
for _ in range(Q):
    l, r = map(int, input().split())
    t = S[l - 1:r]
    print('Yes' if t == t[::-1] else 'No')
