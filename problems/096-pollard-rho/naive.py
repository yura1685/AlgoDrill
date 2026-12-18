T = int(input())
for _ in range(T):
    N = int(input())
    cnt = 0
    i = 1
    while i * i <= N:
        if N % i == 0:
            cnt += 1 if i * i == N else 2
        i += 1
    print(cnt)
