H, W = map(int, input().split())
g = [list(input()) for _ in range(H)]


def rec():
    for i in range(H):
        for j in range(W):
            if g[i][j] == '.':
                cnt = 0
                g[i][j] = '#'
                if i + 1 < H and g[i + 1][j] == '.':
                    g[i + 1][j] = '#'
                    cnt += rec()
                    g[i + 1][j] = '.'
                if j + 1 < W and g[i][j + 1] == '.':
                    g[i][j + 1] = '#'
                    cnt += rec()
                    g[i][j + 1] = '.'
                g[i][j] = '.'
                return cnt
    return 1


print(rec() % 998244353)
