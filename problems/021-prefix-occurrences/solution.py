S = input()
T = input()
N = len(S)

# 失敗関数: fail[k] = S[:k] の（自分自身を除く）最長の接頭辞かつ接尾辞の長さ
fail = [0] * (N + 1)
fail[0] = -1
j = -1
for i in range(N):
    while j >= 0 and S[j] != S[i]:
        j = fail[j]
    j += 1
    fail[i + 1] = j

# T の各位置で終わる「S の接頭辞」のうち最長のものの長さを KMP で求め、その長さに 1 を足す
cnt = [0] * (N + 1)
j = 0
for c in T:
    while j >= 0 and (j == N or S[j] != c):
        j = fail[j]
    j += 1
    cnt[j] += 1

# T のある位置で S[:k] が終わるなら、S[:fail[k]] もそこで終わる。
# 失敗関数の木（k の親が fail[k]）で、葉側から根側へ個数を足し込む
for k in range(N, 0, -1):
    cnt[fail[k]] += cnt[k]
print(*cnt[1:])
