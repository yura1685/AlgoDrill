N, M = map(int, input().split())
S = input()
sw = []
for _ in range(M):
    k, *c = map(int, input().split())
    sw.append(c)
cnt = 0
for X in range(1 << M):
    st = [int(ch) for ch in S]
    for j in range(M):
        if X >> j & 1:
            for i in sw[j]:
                st[i - 1] ^= 1
    if all(st):
        cnt += 1
print(cnt % 998244353)
