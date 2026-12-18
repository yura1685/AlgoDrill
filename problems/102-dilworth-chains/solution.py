from bisect import bisect_left

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
P.sort()  # x の昇順、x が同じなら y の昇順

# 答え = y の狭義単調減少部分列の最大長（-y の狭義単調増加部分列の最大長）
tails = []
for _, y in P:
    k = bisect_left(tails, -y)
    if k == len(tails):
        tails.append(-y)
    else:
        tails[k] = -y
print(len(tails))
