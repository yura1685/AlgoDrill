"""自分の解答を手元でジャッジする（PyPy で実行）。

  python tools/judge.py mine/001.py          # ファイル名の先頭 3 桁から問題を判断
  python tools/judge.py mine/a.py -p 001     # 問題番号を指定
  python tools/judge.py mine/001.py -n 300   # ランダムテストの件数（既定 100）
  python tools/judge.py mine/001.py --samples-only

VS Code では、解答ファイルを開いた状態で Ctrl+Shift+B を押すと実行される（.vscode/tasks.json）。

1. 入出力例（samples/*.in）で実行し、出力と実行時間を確認する
2. gen.py で作ったランダムな小さい入力で、naive.py（愚直解）と出力を比べる

解答は PyPy（pypy3 / pypy コマンド）で実行する。見つからない場合はこのスクリプトと同じ Python で実行する。
出力は文字化けを避けるため英語（ASCII）のみ。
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

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'

parser = argparse.ArgumentParser(description='Judge your solution locally with PyPy.')
parser.add_argument('file', help='your solution (e.g. mine/001.py)')
parser.add_argument('-p', '--problem', help='problem number (default: first 3 digits of the file name)')
parser.add_argument('-n', type=int, default=100, help='number of random tests (default 100)')
parser.add_argument('--samples-only', action='store_true', help='run only the sample cases')
parser.add_argument('--python', help='interpreter for your solution (default: pypy3 / pypy)')
args = parser.parse_args()

try:
    sys.stdout.reconfigure(errors='replace')  # 表示できない文字があっても止まらないように
except AttributeError:
    pass

color = sys.stdout.isatty() or os.environ.get('TERM_PROGRAM') == 'vscode'
if color and os.name == 'nt':
    os.system('')  # Windows の端末で色を有効にする


def paint(s, code):
    return f'\033[{code}m{s}\033[0m' if color else s


def verdict(v):
    return paint(v, '32;1' if v == 'AC' else '31;1' if v in ('WA', 'RE') else '33;1')


def show(title, text, limit=30):
    lines = text.rstrip('\n').split('\n')
    print(paint(f'--- {title} ---', '2'))
    print('\n'.join(lines[:limit]))
    if len(lines) > limit:
        print(paint(f'... ({len(lines) - limit} more lines)', '2'))


src = Path(args.file).resolve()
if not src.exists():
    sys.exit(f'File not found: {args.file}')

num = args.problem or (re.match(r'\d{3}', src.stem) or [None])[0]
if not num:
    sys.exit('Cannot tell the problem number. Name the file like 001.py, or pass -p 001.')
num = num.zfill(3)
cands = sorted(PROBLEMS.glob(f'{num}-*'))
if not cands:
    sys.exit(f'Problem {num} not found in problems/.')
prob = cands[0]

# 解答を実行するインタプリタ
if args.python:
    py = args.python
else:
    py = shutil.which('pypy3') or shutil.which('pypy')
    if not py:
        py = sys.executable
        print(paint('PyPy not found (pypy3 / pypy). Using ' + py + ' instead.', '33'))

# 実行時間制限（problem.md の time_limit: 2 sec）
tl = 2.0
head = (prob / 'problem.md').read_text(encoding='utf-8')
m = re.search(r'^time_limit:\s*([\d.]+)', head, re.M)
if m:
    tl = float(m.group(1))

env = dict(os.environ, PYTHONIOENCODING='utf-8')


def run(cmd, inp, timeout):
    """(stdout, stderr, returncode, 秒) を返す。時間切れなら returncode=None"""
    t = time.perf_counter()
    try:
        r = subprocess.run(cmd, input=inp.encode('utf-8'), capture_output=True, timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return '', '', None, time.perf_counter() - t
    dec = lambda b: b.decode('utf-8', errors='replace').replace('\r\n', '\n')
    return dec(r.stdout), dec(r.stderr), r.returncode, time.perf_counter() - t


print(f'Problem {prob.name}  (time limit {tl:g} sec)')
print(paint(f'Solution: {src.name}  /  Interpreter: {py}', '2'))
print()

ok = True
fail_dir = src.parent

# ---------- 1. 入出力例 ----------
for i, inf in enumerate(sorted((prob / 'samples').glob('*.in')), 1):
    inp = inf.read_text(encoding='utf-8')
    exp = inf.with_suffix('.out').read_text(encoding='utf-8')
    out, err, code, sec = run([py, str(src)], inp, tl * 2 + 2)
    if code is None:
        v = 'TLE'
    elif code != 0:
        v = 'RE'
    elif sec > tl:
        v = 'TLE'
    elif out.split() != exp.split():
        v = 'WA'
    else:
        v = 'AC'
    t = '   -   ' if code is None else f'{sec:5.2f}s'
    print(f'Sample {i:<3} {verdict(v):<3}  {t}')
    if v != 'AC' and ok:  # 詳細は最初に落ちたケースだけ表示する
        ok = False
        if v == 'RE':
            show('error', '\n'.join(err.rstrip().split('\n')[-15:]))
        elif v == 'WA':
            show('input', inp)
            show('expected', exp)
            show('your output', out)
        elif code is None:
            print(paint(f'  stopped after {tl * 2 + 2:g} sec', '2'))
        else:
            print(paint(f'  {sec:.2f} sec > time limit {tl:g} sec', '2'))
        print()
    elif v != 'AC':
        ok = False

# ---------- 2. ランダムテスト ----------
gen, naive = prob / 'gen.py', prob / 'naive.py'
if not ok and not args.samples_only:
    print()
    print(paint('Random tests skipped (fix the samples first).', '2'))
elif not args.samples_only and args.n > 0 and gen.exists() and naive.exists():
    print()
    print(f'Random tests: {args.n} small cases, compared with naive.py ...')

    def check(seed):
        case, gerr, gcode, _ = run([sys.executable, str(gen), str(seed)], '', 60)
        if gcode != 0:
            return seed, case, 'GEN', gerr, ''
        out, err, code, _ = run([py, str(src)], case, 30)
        if code is None:
            return seed, case, 'TLE', '', ''
        if code != 0:
            return seed, case, 'RE', err, ''
        exp, nerr, ncode, _ = run([sys.executable, str(naive)], case, 120)
        if ncode != 0:
            return seed, case, 'NAIVE', nerr, ''
        return seed, case, 'AC' if out.split() == exp.split() else 'WA', exp, out

    passed = 0
    failed = None
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) - 1)) as ex:
        for seed, case, v, a, b in ex.map(check, range(args.n)):
            if v != 'AC':
                failed = (seed, case, v, a, b)
                ex.shutdown(wait=False, cancel_futures=True)
                break
            passed += 1
    if failed is None:
        print(f'Random    {verdict("AC")}   {passed}/{args.n}')
    else:
        ok = False
        seed, case, v, a, b = failed
        if v in ('GEN', 'NAIVE'):
            print(paint(f'Random    error in {"gen.py" if v == "GEN" else "naive.py"} (seed {seed})', '31'))
            show('error', a)
        else:
            print(f'Random    {verdict(v)}   failed on case #{passed + 1} (seed {seed})')
            show('input', case)
            if v == 'WA':
                show('expected (naive.py)', a)
                show('your output', b)
            elif v == 'RE':
                show('error', '\n'.join(a.rstrip().split('\n')[-15:]))
            saved = fail_dir / f'{num}-failed-input.txt'
            saved.write_text(case, encoding='utf-8')
            try:
                saved = saved.relative_to(ROOT)
            except ValueError:
                pass
            print(paint(f'(input saved to {saved})', '2'))

print()
print('Result:', verdict('AC') if ok else verdict('NG'))
if ok:
    print(paint('Times are measured on this PC, so treat TLE as a rough guide.', '2'))
sys.exit(0 if ok else 1)
