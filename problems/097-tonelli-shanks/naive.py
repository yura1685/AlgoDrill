T = int(input())
for _ in range(T):
    A, P = map(int, input().split())
    ans = -1
    for x in range(P):
        if x * x % P == A:
            ans = x
            break
    print(ans)
