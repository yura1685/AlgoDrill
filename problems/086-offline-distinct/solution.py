N, Q = map(int, input().split())
A = list(map(int, input().split()))
queries = [[] for _ in range(N + 1)]  # 右端ごとに質問をまとめる
for j in range(Q):
    l, r = map(int, input().split())
    queries[r].append((l, j))

bit = [0] * (N + 1)


def add(i, x):
    while i <= N:
        bit[i] += x
        i += i & -i


def prefix(i):
    s = 0
    while i:
        s += bit[i]
        i -= i & -i
    return s


last = [0] * (N + 1)  # 各種類が最後に現れた位置
ans = [0] * Q
for r in range(1, N + 1):
    a = A[r - 1]
    if last[a]:
        add(last[a], -1)
    add(r, 1)
    last[a] = r
    if queries[r]:
        total = prefix(r)
        for l, j in queries[r]:
            ans[j] = total - prefix(l - 1)
print(*ans, sep='\n')
