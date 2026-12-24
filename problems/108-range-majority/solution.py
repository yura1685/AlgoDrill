from bisect import bisect_left, bisect_right

N, Q = map(int, input().split())
A = list(map(int, input().split()))

where = {}  # 値ごとの、現れる位置のリスト（昇順）
for i in range(N):
    if A[i] not in where:
        where[A[i]] = []
    where[A[i]].append(i)

# セグメント木：異なる値の組を取り除いていったときに残る値と個数
size = 1
while size < N:
    size *= 2
val = [0] * (2 * size)
num = [0] * (2 * size)
for i in range(N):
    val[size + i], num[size + i] = A[i], 1
for v in range(size - 1, 0, -1):
    a, b = 2 * v, 2 * v + 1
    if val[a] == val[b]:
        val[v], num[v] = val[a], num[a] + num[b]
    elif num[a] >= num[b]:
        val[v], num[v] = val[a], num[a] - num[b]
    else:
        val[v], num[v] = val[b], num[b] - num[a]

ans = []
for _ in range(Q):
    l, r = map(int, input().split())
    l -= 1  # 半開区間 [l, r)
    c, k = 0, 0
    a, b = l + size, r + size
    while a < b:
        nodes = []
        if a & 1:
            nodes.append(a)
            a += 1
        if b & 1:
            b -= 1
            nodes.append(b)
        for v in nodes:  # この合わせ方は順番によらず正しいので、左右を気にしなくてよい
            if val[v] == c:
                k += num[v]
            elif num[v] > k:
                c, k = val[v], num[v] - k
            else:
                k -= num[v]
        a //= 2
        b //= 2
    # 候補 c が本当に過半数かどうかを確かめる
    if k > 0:
        pos = where[c]
        if 2 * (bisect_right(pos, r - 1) - bisect_left(pos, l)) > r - l:
            ans.append(c)
            continue
    ans.append(-1)
print(*ans, sep='\n')
