import random
import sys

seed = int(sys.argv[1])
random.seed(seed)
CASES = ['random', 'dense on 500 vertices', 'path add/remove', 'add only']
if seed >= 10:
    sys.exit()
kind = CASES[seed % len(CASES)]
N, Q = 100000, 200000
V = 500 if kind == 'dense on 500 vertices' else N
E = set()
EL = []  # 今ある辺（ランダムに選んで消すためのリスト）
pos = {}
qs = []


def add(u, v):
    E.add((u, v))
    pos[(u, v)] = len(EL)
    EL.append((u, v))


def remove(i):
    e = EL[i]
    last = EL.pop()
    if i < len(EL):
        EL[i] = last
        pos[last] = i
    del pos[e]
    E.discard(e)
    return e


while len(qs) < Q:
    r = random.random()
    if kind == 'path add/remove':
        u = random.randint(1, N - 1)
        e = (u, u + 1)
        if e in E:
            remove(pos[e])
            qs.append(f'2 {u + 1} {u}')
        elif r < 0.7:
            add(*e)
            qs.append(f'1 {u} {u + 1}')
        else:
            a, b = random.sample(range(1, N + 1), 2)
            qs.append(f'3 {a} {b}')
        continue
    p_add, p_rem = (0.5, 0.0) if kind == 'add only' else (0.4, 0.3)
    if r < p_add:
        u, v = sorted(random.sample(range(1, V + 1), 2))
        if (u, v) not in E:
            add(u, v)
            qs.append(f'1 {u} {v}' if random.random() < 0.5 else f'1 {v} {u}')
            continue
    elif r < p_add + p_rem and EL:
        u, v = remove(random.randrange(len(EL)))
        qs.append(f'2 {u} {v}' if random.random() < 0.5 else f'2 {v} {u}')
        continue
    a, b = random.sample(range(1, V + 1), 2)
    qs.append(f'3 {a} {b}')
print(N, Q)
print('\n'.join(qs))
print(f'N={N}, Q={Q}, {kind}', file=sys.stderr)
