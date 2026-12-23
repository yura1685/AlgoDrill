N, S = map(int, input().split())
A = list(map(int, input().split()))

mask = (1 << (S + 1)) - 1
front = []       # front[-1] : 窓の左端から区切りまでの部分和の集合（j ビット目 = j 円が作れるか）
back = 1 << S    # 区切りの右側の部分和の集合（j ビット目 = S-j 円が作れるか）
best = N + 1
l = 0            # 窓は A[l..r]
for r in range(N):
    back |= back >> A[r]
    while True:
        if not (front[-1] if front else 1) & back:
            break
        # A[l..r] はよい区間なので、記録して左端を取り除く
        best = min(best, r - l + 1)
        if not front:
            # 右側の商品をすべて左側へ移す
            x = 1
            for i in range(r, l - 1, -1):
                x |= (x << A[i]) & mask
                front.append(x)
            back = 1 << S
        front.pop()
        l += 1
print(best if best <= N else -1)
