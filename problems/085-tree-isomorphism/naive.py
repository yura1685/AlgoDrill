from itertools import permutations

T = int(input())
for _ in range(T):
    N = int(input())
    A = set()
    for _ in range(N - 1):
        a, b = map(int, input().split())
        A.add((min(a, b) - 1, max(a, b) - 1))
    B = set()
    for _ in range(N - 1):
        c, d = map(int, input().split())
        B.add((min(c, d) - 1, max(c, d) - 1))
    ok = False
    for p in permutations(range(N)):
        if all((min(p[a], p[b]), max(p[a], p[b])) in B for a, b in A):
            ok = True
            break
    print('Yes' if ok else 'No')
