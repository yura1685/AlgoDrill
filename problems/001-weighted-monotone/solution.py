import heapq

N = int(input())
A = list(map(int, input().split()))
W = list(map(int, input().split()))

# L: 傾きの変化点を管理する max-heap（値を負にして格納）。要素は (−値, 個数)
L = []
ans = 0
for a, w in zip(A, W):
    # w|x-a| の左右の変化点を w 個ずつ追加（2w 個）
    heapq.heappush(L, (-a, 2 * w))
    rem = w
    # 大きい方から w 個の変化点を取り除く（累積 min で右側の傾きを 0 に戻す）
    while rem:
        v, c = L[0]
        v = -v
        take = min(c, rem)
        ans += (v - a) * take
        rem -= take
        if take == c:
            heapq.heappop(L)
        else:
            heapq.heapreplace(L, (-v, c - take))
print(ans)
