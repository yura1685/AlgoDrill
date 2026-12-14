L, R, M = map(int, input().split())
cnt = 0
for x in range(L, R + 1):
    s = str(x)
    if x % M == 0 and all(s[i] != s[i + 1] for i in range(len(s) - 1)):
        cnt += 1
print(cnt)
