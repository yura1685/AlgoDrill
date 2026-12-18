MOD = 998244353
N, M = map(int, input().split())

# N mod i = N - i * floor(N / i) なので、sum i * floor(N / i) を求める
s = 0
i = 1
end = min(N, M)  # i > N では floor(N / i) = 0
while i <= end:
    q = N // i
    j = min(N // q, end)  # floor(N / k) = q となる k の最大値
    s += q * ((i + j) * (j - i + 1) // 2)
    i = j + 1
print((N * M - s) % MOD)
