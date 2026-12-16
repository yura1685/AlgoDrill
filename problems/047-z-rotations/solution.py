N = int(input())
S = input()
T = S + S
M = 2 * N

# Z[i] = T と T[i:] の最長共通接頭辞の長さ
Z = [0] * M
Z[0] = M
l = r = 0
for i in range(1, M):
    if i < r:
        z = Z[i - l]
        if z < r - i:
            Z[i] = z
            continue
        z = r - i
    else:
        z = 0
    while i + z < M and T[z] == T[i + z]:
        z += 1
    Z[i] = z
    l, r = i, i + z

less = equal = greater = 0
for i in range(N):
    k = min(Z[i], N)
    if k == N:
        equal += 1
    elif T[i + k] < S[k]:
        less += 1
    else:
        greater += 1
print(less, equal, greater)
