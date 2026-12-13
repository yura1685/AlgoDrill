S = input()
T = input()
ans = []
for k in range(1, len(S) + 1):
    p = S[:k]
    ans.append(sum(1 for i in range(len(T) - k + 1) if T[i:i + k] == p))
print(*ans)
