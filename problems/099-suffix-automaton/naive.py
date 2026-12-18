S = input()
seen = set()
for k in range(1, len(S) + 1):
    for i in range(k):
        seen.add(S[i:k])
    print(len(seen))
