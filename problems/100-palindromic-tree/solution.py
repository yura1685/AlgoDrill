S = input()
N = len(S)
# 回文木：頂点 0 は長さ -1 の仮想的な根、頂点 1 は長さ 0 の根
length = [-1, 0]
link = [0, 0]
nxt = [{}, {}]
last = 1  # 現在の文字列の最長の回文接尾辞
ans = []
for i, c in enumerate(S):
    # c で両側を挟めるような回文接尾辞を探す
    v = last
    while True:
        j = i - length[v] - 1
        if j >= 0 and S[j] == c:
            break
        v = link[v]
    if c in nxt[v]:
        last = nxt[v][c]
    else:
        # 新しい回文 c + (v の回文) + c が初めて現れた
        w = len(length)
        length.append(length[v] + 2)
        nxt.append({})
        if length[w] == 1:
            link.append(1)
        else:
            u = link[v]
            while True:
                j = i - length[u] - 1
                if j >= 0 and S[j] == c:
                    break
                u = link[u]
            link.append(nxt[u][c])
        nxt[v][c] = w
        last = w
    ans.append(len(length) - 2)
print(*ans, sep='\n')
