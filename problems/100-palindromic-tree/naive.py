S = input()
seen = set()
for k in range(1, len(S) + 1):
    for i in range(k):
        t = S[i:k]
        if t == t[::-1]:
            seen.add(t)
    print(len(seen))
