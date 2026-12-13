P, A, Q = map(int, input().split())
first = {}
cur = 1
for x in range(P):
    first.setdefault(cur, x)
    cur = cur * A % P
for _ in range(Q):
    print(first.get(int(input()), -1))
