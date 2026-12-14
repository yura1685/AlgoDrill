N, K = map(int, input().split())
S = input()
subs = sorted({S[i:j] for i in range(N) for j in range(i + 1, N + 1)})
print(subs[K - 1] if K <= len(subs) else -1)
