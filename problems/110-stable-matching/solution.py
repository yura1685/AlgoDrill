N = int(input())
P = [[x - 1 for x in map(int, input().split())] for _ in range(N)]
R = [[x - 1 for x in map(int, input().split())] for _ in range(N)]


def propose(pref, other):
    """pref を持つ側から申し込む。申し込まれる側 j の相手 partner[j] を返す"""
    rank = [[0] * N for _ in range(N)]  # rank[j][i] : j にとって i は何番目か
    for j in range(N):
        for k in range(N):
            rank[j][other[j][k]] = k
    partner = [-1] * N
    nxt = [0] * N  # nxt[i] : i が次に申し込む相手の順位
    for start in range(N):
        i = start  # 相手の決まっていない人
        while i != -1:
            j = pref[i][nxt[i]]
            nxt[i] += 1
            if partner[j] == -1 or rank[j][i] < rank[j][partner[j]]:
                i, partner[j] = partner[j], i  # 断られた人が次に申し込む
    return partner


best = [0] * N
student_of = propose(P, R)  # 学生から申し込む -> 学生にとって最善
for j in range(N):
    best[student_of[j]] = j
worst = propose(R, P)       # 研究室から申し込む -> 学生にとって最悪
for i in range(N):
    print(best[i] + 1, worst[i] + 1)
