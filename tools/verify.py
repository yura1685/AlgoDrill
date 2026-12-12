"""各問題の解答を検証する。

  python tools/verify.py            # 全問題
  python tools/verify.py 001 -n 300 # 番号（またはディレクトリ名の先頭）で絞り込み、ランダムテスト 300 件

1. samples/*.in に対して solution.py の出力が samples/*.out と一致するか
2. gen.py <seed> で作った小さいケースで solution.py と naive.py の出力が一致するか
"""
import argparse
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'


def run(script, inp):
    r = subprocess.run(['python3', str(script)], input=inp, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f'{script.name} が異常終了しました:\n{r.stderr}')
    return r.stdout


parser = argparse.ArgumentParser()
parser.add_argument('names', nargs='*')
parser.add_argument('-n', type=int, default=100, help='ランダムテストの件数')
args = parser.parse_args()

ok = True
for d in sorted(p for p in PROBLEMS.iterdir() if p.is_dir()):
    if args.names and not any(d.name.startswith(n) for n in args.names):
        continue
    sol = d / 'solution.py'
    print(f'== {d.name}')
    for inf in sorted((d / 'samples').glob('*.in')):
        exp = inf.with_suffix('.out').read_text()
        got = run(sol, inf.read_text())
        if got.split() != exp.split():
            ok = False
            print(f'  NG sample {inf.name}\n  expected: {exp.split()}\n  got:      {got.split()}')
        else:
            print(f'  OK sample {inf.name}')
    gen, naive = d / 'gen.py', d / 'naive.py'
    if gen.exists() and naive.exists():
        def check(seed):
            case = subprocess.run(
                ['python3', str(gen), str(seed)], capture_output=True, text=True, check=True).stdout
            a, b = run(sol, case), run(naive, case)
            return seed, case, a, b, a.split() == b.split()

        bad = 0
        with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
            for seed, case, a, b, same in ex.map(check, range(args.n)):
                if not same:
                    bad += 1
                    if bad == 1:
                        print(f'  NG random seed={seed}\n--- input\n{case}--- solution\n{a}--- naive\n{b}')
        ok &= bad == 0
        print(f'  random: {args.n - bad}/{args.n} OK')

raise SystemExit(0 if ok else 1)
