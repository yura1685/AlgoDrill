N = int(input())
C = [list(map(int, input().split())) for _ in range(N)]
best = None


# 集合分割をすべて列挙する（各人を既存のグループか新しいグループに入れる）
def rec(i, groups):
    global best
    if i == N:
        s = sum(C[a][b] for g in groups for x, a in enumerate(g) for b in g[x + 1:])
        if best is None or s > best:
            best = s
        return
    for g in groups:
        g.append(i)
        rec(i + 1, groups)
        g.pop()
    groups.append([i])
    rec(i + 1, groups)
    groups.pop()


rec(0, [])
print(best)
