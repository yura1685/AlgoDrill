from bisect import bisect_left
from itertools import repeat

N = int(input())
A = list(map(int, input().split()))
ans = 0
for k in range(max(A).bit_length() + 1):
    mask = (1 << (k + 1)) - 1
    b = sorted(x & mask for x in A)

    def ge(T):
        # b_i + b_j >= T となる順序付きの組 (i, j)（i = j も含む）の個数
        return N * N - sum(map(bisect_left, repeat(b), [T - x for x in b]))

    h = 1 << k
    # 和を 2^{k+1} で割った余りの第 k ビットが立つ <=> 和が [2^k, 2^{k+1}) または [3*2^k, 2^{k+2})
    ordered = ge(h) - ge(2 * h) + ge(3 * h)
    self_pairs = sum(1 for x in b if (2 * x) >> k & 1)
    if (ordered - self_pairs) // 2 % 2 == 1:
        ans |= h
print(ans)
