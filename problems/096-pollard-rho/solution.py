from math import gcd
import random


def is_prime(n):
    # 64 ビット整数に対して決定的な Miller-Rabin 素数判定
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # n（合成数）の 1 でも n でもない約数を 1 つ返す（Pollard の rho 法、Brent の改良）
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        y = random.randrange(0, n)
        m = 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:  # まとめすぎて n になったら 1 歩ずつやり直す
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factorize(n, res):
    if n == 1:
        return
    if is_prime(n):
        res[n] = res.get(n, 0) + 1
        return
    d = rho(n)
    factorize(d, res)
    factorize(n // d, res)


T = int(input())
for _ in range(T):
    N = int(input())
    res = {}
    # 小さい素因数は先に割っておく
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        while N % p == 0:
            res[p] = res.get(p, 0) + 1
            N //= p
    factorize(N, res)
    ans = 1
    for e in res.values():
        ans *= e + 1
    print(ans)
