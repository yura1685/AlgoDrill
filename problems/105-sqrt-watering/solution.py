N, Q = map(int, input().split())
B = int(N**0.5) + 1

water = [0] * (N + 1)                  # m が大きいクエリで、実際に足した水の量
table = [[0] * m for m in range(B)]    # table[m][r] : m が小さいクエリの記録
used = []                              # クエリに出てきた小さい m
is_used = [False] * B
ans = []
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        m, r, x = q[1], q[2], q[3]
        if m < B:
            table[m][r] += x
            if not is_used[m]:
                is_used[m] = True
                used.append(m)
        else:
            for i in range(r, N + 1, m):  # r = 0 のとき water[0] にも足すが、使わないので問題ない
                water[i] += x
    else:
        i = q[1]
        total = water[i]
        for m in used:
            total += table[m][i % m]
        ans.append(total)
print(*ans, sep='\n')
