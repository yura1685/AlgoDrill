S = input()
T = input()
best = 0
for i in range(len(S)):
    for j in range(len(T)):
        k = 0
        while i + k < len(S) and j + k < len(T) and S[i + k] == T[j + k]:
            k += 1
        best = max(best, k)
print(best)
