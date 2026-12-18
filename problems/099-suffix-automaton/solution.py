S = input()
# 接尾辞オートマトン（状態 0 が初期状態）
nxt = [{}]
link = [-1]
length = [0]
last = 0
total = 0
ans = []
for ch in S:
    cur = len(nxt)
    nxt.append({})
    length.append(length[last] + 1)
    link.append(0)
    p = last
    while p != -1 and ch not in nxt[p]:
        nxt[p][ch] = cur
        p = link[p]
    if p != -1:
        q = nxt[p][ch]
        if length[p] + 1 == length[q]:
            link[cur] = q
        else:
            # q を分割する
            clone = len(nxt)
            nxt.append(nxt[q].copy())
            length.append(length[p] + 1)
            link.append(link[q])
            while p != -1 and nxt[p].get(ch) == q:
                nxt[p][ch] = clone
                p = link[p]
            link[q] = clone
            link[cur] = clone
    last = cur
    # 新しく現れた部分文字列は、状態 cur が表す長さ (len(link), len(cur)] の接尾辞
    total += length[cur] - length[link[cur]]
    ans.append(total)
print(*ans, sep='\n')
