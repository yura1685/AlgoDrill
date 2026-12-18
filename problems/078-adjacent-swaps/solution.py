from collections import defaultdict, deque

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
if sorted(A) != sorted(B):
    print(-1)
else:
    pos = defaultdict(deque)
    for i, b in enumerate(B):
        pos[b].append(i + 1)
    # 各値の k 番目の出現どうしを対応させる
    P = [pos[a].popleft() for a in A]
    # 転倒数を BIT で数える
    bit = [0] * (N + 1)
    inv = 0
    for i, p in enumerate(P):
        s = 0
        k = p
        while k:
            s += bit[k]
            k -= k & -k
        inv += i - s  # これまでの i 個のうち p より大きいもの
        k = p
        while k <= N:
            bit[k] += 1
            k += k & -k
    print(inv)
