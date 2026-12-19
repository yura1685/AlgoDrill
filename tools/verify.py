"""各問題の解答を検証する。

  python tools/verify.py            # 全問題
  python tools/verify.py 001 -n 300 # 番号（またはディレクトリ名の先頭）で絞り込み、ランダムテスト 300 件
  python tools/verify.py --large    # 制約いっぱいのケースで solution.py の実行時間を測る（CI では実行しない）

1. samples/*.in に対して solution.py の出力が samples/*.out と一致するか
2. gen.py <seed> で作った小さいケースで solution.py と naive.py の出力が一致するか
3. （--large のときだけ）gen_large.py <seed> で作った最大ケースで solution.py が制限時間内に終わるか。
   PyPy（pypy3 / pypy）があれば PyPy で実行する
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    sys.stdout.reconfigure(errors='replace')  # 表示できない文字があっても止まらないように
except AttributeError:
    pass

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'
LARGE_CASES = 10  # judge.py と同じ。gen_large.py を seed 0〜9 で呼ぶ
PY = sys.executable  # このスクリプトを動かしている Python で各スクリプトを実行する（Windows には python3 がないことが多い）
TEXT = {'encoding': 'utf-8', 'errors': 'replace'}  # 子プロセスとのやりとりは UTF-8（Windows の既定の文字コードに左右されないように）


def run(script, inp):
    r = subprocess.run([PY, str(script)], input=inp, capture_output=True, timeout=60, **TEXT)
    if r.returncode != 0:
        raise RuntimeError(f'{script.name} が異常終了しました:\n{r.stderr}')
    return r.stdout


parser = argparse.ArgumentParser()
parser.add_argument('names', nargs='*')
parser.add_argument('-n', type=int, default=100, help='ランダムテストの件数')
parser.add_argument('--large', action='store_true', help='最大ケースでの実行時間だけを測る')
parser.add_argument('--python', help='--large で solution.py を実行するインタプリタ（既定: pypy3 / pypy / このスクリプトを動かしている Python）')
args = parser.parse_args()


def check_large(d):
    """gen_large.py の各ケースで solution.py の実行時間を測る。制限時間内なら True"""
    gen = d / 'gen_large.py'
    if not gen.exists():
        print('  large: no gen_large.py')
        return True
    py = args.python or shutil.which('pypy3') or shutil.which('pypy') or PY
    m = re.search(r'^time_limit:\s*([\d.]+)', (d / 'problem.md').read_text(encoding='utf-8'), re.M)
    tl = float(m.group(1)) if m else 2.0
    good = True
    for seed in range(LARGE_CASES):
        g = subprocess.run([PY, str(gen), str(seed)], capture_output=True, **TEXT)
        if g.returncode != 0 or not g.stdout.strip():
            print(f'  NG large {seed}: gen_large.py が異常終了したか、何も出力しませんでした\n{g.stderr}')
            return False
        label = (g.stderr.strip().split('\n') or [''])[-1]
        t = time.perf_counter()
        try:
            r = subprocess.run([py, str(d / 'solution.py')], input=g.stdout, capture_output=True,
                               timeout=tl * 5 + 5, **TEXT)
            sec = time.perf_counter() - t
        except subprocess.TimeoutExpired:
            print(f'  NG large {seed}: stopped after {tl * 5 + 5:g}s  ({label})')
            good = False
            continue
        if r.returncode != 0:
            print(f'  NG large {seed}: solution.py が異常終了しました  ({label})\n{r.stderr[-2000:]}')
            good = False
        elif sec > tl:
            print(f'  NG large {seed}: {sec:.2f}s > {tl:g}s  ({label})')
            good = False
        else:
            print(f'  OK large {seed}: {sec:.2f}s / {tl:g}s  ({label})')
    return good


ok = True
for d in sorted(p for p in PROBLEMS.iterdir() if p.is_dir()):
    if args.names and not any(d.name.startswith(n) for n in args.names):
        continue
    sol = d / 'solution.py'
    print(f'== {d.name}')
    if args.large:
        ok &= check_large(d)
        continue
    for inf in sorted((d / 'samples').glob('*.in')):
        exp = inf.with_suffix('.out').read_text(encoding='utf-8')
        got = run(sol, inf.read_text(encoding='utf-8'))
        if got.split() != exp.split():
            ok = False
            print(f'  NG sample {inf.name}\n  expected: {exp.split()}\n  got:      {got.split()}')
        else:
            print(f'  OK sample {inf.name}')
    gen, naive = d / 'gen.py', d / 'naive.py'
    if gen.exists() and naive.exists():
        def check(seed):
            case = subprocess.run(
                [PY, str(gen), str(seed)], capture_output=True, check=True, **TEXT).stdout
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
