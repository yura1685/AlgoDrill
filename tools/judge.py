"""自分の解答を手元でジャッジする（PyPy で実行）。

  python tools/judge.py mine/001.py          # ファイル名の先頭 3 桁から問題を判断
  python tools/judge.py mine/a.py -p 001     # 問題番号を指定
  python tools/judge.py mine/001.py -n 300   # Small（小さいランダムテスト）の件数（既定 100）
  python tools/judge.py mine/001.py --samples-only
  python tools/judge.py mine/001.py --no-large      # Large（制約いっぱいの入力）を飛ばす
  python tools/judge.py mine/001.py --shrink        # 反例を時間をかけて探し、小さくする

VS Code では、解答ファイルを開いた状態で Ctrl+Shift+B を押すと実行される（.vscode/tasks.json）。

1. 入出力例（samples/*.in）で実行し、出力と実行時間を確認する
2. Small: gen.py で作ったランダムな小さい入力で、naive.py（愚直解）と出力を比べる
3. Small で落ちたら、seed を変えて gen.py の入力をたくさん作り、落ちる入力のうち
   一番小さいもの（数などの個数 → 文字数の順で比べる）を探して表示する（反例の縮小）。
   入力そのものは書き換えないので、縮小した入力も必ず問題の制約を満たす。
4. Large: gen_large.py <seed> で作った制約いっぱいの入力で、solution.py（想定解）と出力を比べ、
   実行時間を測る。gen_large.py は標準エラー出力にケースの説明を出し、ケースがない seed では何も出力しない。

解答は PyPy（pypy3 / pypy コマンド）で実行する。見つからない場合はこのスクリプトと同じ Python で実行する。
出力は文字化けを避けるため英語（ASCII）のみ。
"""
import argparse
import contextlib
import hashlib
import io
import itertools
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'

parser = argparse.ArgumentParser(description='Judge your solution locally with PyPy.')
parser.add_argument('file', help='your solution (e.g. mine/001.py)')
parser.add_argument('-p', '--problem', help='problem number (default: first 3 digits of the file name)')
parser.add_argument('-n', type=int, default=100, help='number of small random tests (default 100)')
parser.add_argument('--samples-only', action='store_true', help='run only the sample cases')
parser.add_argument('--no-large', action='store_true', help='skip the large (max-size) tests')
parser.add_argument('--python', help='interpreter for your solution (default: pypy3 / pypy)')
parser.add_argument('--shrink', action='store_true',
                    help='skip the samples, search for a failing case for up to 60 sec, then shrink it for up to 60 sec')
parser.add_argument('--shrink-time', type=float,
                    help='seconds spent shrinking a failing case (default 10, or 60 with --shrink; 0 = off)')
args = parser.parse_args()
if args.shrink_time is None:
    args.shrink_time = 60.0 if args.shrink else 10.0
if args.shrink:
    args.samples_only = False
SEARCH_TIME = 60.0  # --shrink で最初の反例を探す時間の上限（秒）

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
for i, inf in enumerate([] if args.shrink else sorted((prob / 'samples').glob('*.in')), 1):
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
workers = max(1, (os.cpu_count() or 2) - 1)
gen_lock = threading.Lock()
gen_code = None  # gen.py をこのプロセスの中で実行する（毎回 Python を起動するより速い）


def gen_sub(seed):
    """gen.py を別プロセスで実行する。(入力, エラー) を返す"""
    case, gerr, gcode, _ = run([sys.executable, str(gen), str(seed)], '', 60)
    return (case, None) if gcode == 0 else (None, gerr)


def gen_inproc(seed):
    buf = io.StringIO()
    with gen_lock:  # sys.argv と標準出力を一時的に差し替えるので、同時には 1 つだけ
        saved = sys.argv
        sys.argv = [str(gen), str(seed)]
        try:
            with contextlib.redirect_stdout(buf):
                exec(gen_code, {'__name__': '__main__', '__file__': str(gen)})
        finally:
            sys.argv = saved
    return buf.getvalue()


def make_case(seed):
    """(入力, gen.py のエラー) を返す。うまくいかなければ別プロセスで実行し直す"""
    if gen_code is not None:
        try:
            return gen_inproc(seed), None
        except (Exception, SystemExit):
            pass
    return gen_sub(seed)


def judge_case(case, limit=None, tle_at=30):
    """(判定, a, b) を返す。WA なら a=naive.py の出力, b=自分の出力。RE / NAIVE なら a=エラー。
    解答が tle_at 秒で終わらなければ TLE。
    limit（秒）を付けたときは、その時間で終わらなければ判定 None（分からない）"""
    t = tle_at if limit is None else min(tle_at, limit)
    out, err, code, _ = run([py, str(src)], case, t)
    if code is None:
        return ('TLE' if t >= tle_at else None), '', ''
    if code != 0:
        return 'RE', err, ''
    t = 120 if limit is None else min(120, limit)
    exp, nerr, ncode, _ = run([sys.executable, str(naive)], case, t)
    if ncode is None and limit is not None:
        return None, '', ''
    if ncode != 0:
        return 'NAIVE', nerr, ''
    return ('AC' if out.split() == exp.split() else 'WA'), exp, out


def check(seed):
    case, gerr = make_case(seed)
    if case is None:
        return seed, '', 'GEN', gerr, ''
    return (seed, case) + judge_case(case)


def search(seeds, stop_at):
    """seeds を順に試し、最初に落ちたケースを返す。(落ちたケース or None, 通った件数)"""
    passed = 0
    it = iter(seeds)
    q = deque()
    with ThreadPoolExecutor(workers) as ex:
        def fill():
            while len(q) < workers * 2 and time.perf_counter() < stop_at:
                seed = next(it, None)
                if seed is None:
                    return
                q.append(ex.submit(check, seed))

        fill()
        while q:
            r = q.popleft().result()
            if r[2] != 'AC':
                for f in q:
                    f.cancel()
                return r, passed
            passed += 1
            fill()
    return None, passed


def size(case):
    """入力の大きさ。(数などの個数, その文字数の合計) で比べる"""
    t = case.split()
    return len(t), sum(map(len, t))


IDLE_LIMIT = 20000  # これだけ続けて小さい入力が出なければ、もう縮まないとみなす


def shrink(failed, first_seed, budget):
    """seed を変えて入力をたくさん作り、今の反例より小さい入力だけを試す。
    ((大きさ, seed, 入力, 判定, a, b), 試した seed の数) を返す"""
    seed0, case0, v0, a0, b0 = failed
    best = (size(case0), seed0, case0, v0, a0, b0)
    deadline = time.perf_counter() + budget
    tle_at = tl * 2 + 2 if v0 == 'TLE' else 30  # TLE の反例を縮めるときは短めに打ち切る
    seen = {case0}
    seen_lock = threading.Lock()

    def trial(seed):
        # None: 小さい入力ではなかった / 'pass': 試したが通った / タプル: 落ちた
        case, _ = make_case(seed)
        if case is None:
            return None
        k = size(case)
        with seen_lock:
            if k >= best[0] or case in seen:
                return None
            seen.add(case)
        left = deadline - time.perf_counter()
        if left <= 0:
            return None
        v, a, b = judge_case(case, left + 1, tle_at)
        if v in (None, 'AC', 'NAIVE'):
            return 'pass'
        return k, seed, case, v, a, b

    tried = idle = 0
    seed = first_seed
    pending = set()
    with ThreadPoolExecutor(workers) as ex:
        while True:
            while len(pending) < workers * 2 and idle < IDLE_LIMIT and time.perf_counter() < deadline:
                pending.add(ex.submit(trial, seed))
                seed += 1
            if not pending:
                break
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for f in done:
                tried += 1
                r = f.result()
                if r is None:
                    idle += 1
                    continue
                idle = 0
                if r != 'pass' and r[0] < best[0]:
                    best = r
    return best, tried


if not ok and not args.samples_only:
    print()
    print(paint('Small tests skipped (fix the samples first).', '2'))
elif not args.samples_only and args.n > 0 and gen.exists() and naive.exists():
    try:
        gen_code = compile(gen.read_text(encoding='utf-8'), str(gen), 'exec')
        if gen_inproc(0) != gen_sub(0)[0]:  # 別プロセスで実行したときと同じ入力になるか確かめる
            gen_code = None
    except (Exception, SystemExit):
        gen_code = None

    if not args.shrink:
        print()
    if args.shrink:
        print(f'Searching for a failing case (up to {SEARCH_TIME:g} sec), compared with naive.py ...')
        failed, passed = search(itertools.count(), time.perf_counter() + SEARCH_TIME)
    else:
        print(f'Small tests: {args.n} random cases, compared with naive.py ...')
        failed, passed = search(range(args.n), float('inf'))
    if failed is None:
        if args.shrink:
            print(f'Small     {verdict("AC")}   no failing case in {passed} cases')
        else:
            print(f'Small     {verdict("AC")}   {passed}/{args.n}')
    else:
        ok = False
        seed, case, v, a, b = failed
        if v in ('GEN', 'NAIVE'):
            print(paint(f'Small     error in {"gen.py" if v == "GEN" else "naive.py"} (seed {seed})', '31'))
            show('error', a)
        else:
            print(f'Small     {verdict(v)}   failed on case #{passed + 1} (seed {seed})')
            if args.shrink_time > 0:
                print(paint(f'Shrinking the failing case (up to {args.shrink_time:g} sec) ...', '2'), flush=True)
                (k1, seed, case, v, a, b), tried = shrink(failed, seed + 1, args.shrink_time)
                k0 = size(failed[1])
                if seed != failed[0]:
                    print(f'Shrunk    {verdict(v)}   {k0[0]} tokens ({k0[1]} chars) -> '
                          f'{k1[0]} tokens ({k1[1]} chars)   (seed {seed}, tried {tried} seeds)')
                else:
                    print(paint(f'No smaller failing case found (tried {tried} seeds).', '2'))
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

# ---------- 3. Large（制約いっぱいの入力） ----------
glarge, model = prob / 'gen_large.py', prob / 'solution.py'
if args.samples_only or args.shrink or args.no_large:
    pass
elif not glarge.exists():
    print()
    print(paint('Large tests: not available for this problem yet.', '2'))
elif not ok:
    print()
    print(paint('Large tests skipped (fix the failures above first).', '2'))
else:
    print()
    print('Large tests: max-size cases, compared with solution.py ...', flush=True)
    # 想定解の出力は mine/.cache に保存して使い回す（gen_large.py か solution.py が変わったら作り直す）
    cache = ROOT / 'mine' / '.cache'
    key = hashlib.sha1(glarge.read_bytes() + b'\0' + model.read_bytes()).hexdigest()[:12]
    for old in cache.glob(f'{prob.name}-large*.out'):
        if not old.stem.endswith(key):
            old.unlink()

    def prepare(seed):
        """gen_large.py で入力を作り、想定解の出力を用意する。(入力, 説明, 想定解の出力, エラー) を返す"""
        case, label, gcode, _ = run([sys.executable, str(glarge), str(seed)], '', 120)
        if gcode != 0:
            return None, None, None, f'error in gen_large.py (seed {seed})\n' + label
        if not case.strip():  # これ以上ケースがない
            return '', None, None, None
        label = (label.strip().split('\n') or [''])[-1]
        expf = cache / f'{prob.name}-large{seed}-{key}.out'
        if expf.exists():
            return case, label, expf.read_text(encoding='utf-8'), None
        exp, merr, mcode, _ = run([py, str(model)], case, 120)
        if mcode != 0:
            return None, None, None, f'error in solution.py (seed {seed})\n' + '\n'.join(merr.rstrip().split('\n')[-15:])
        cache.mkdir(parents=True, exist_ok=True)
        expf.write_text(exp, encoding='utf-8')
        return case, label, exp, None

    # 入力と想定解の出力は並列に用意し、自分の解答は時間を正しく測るため 1 ケースずつ実行する
    cases = []
    with ThreadPoolExecutor(workers) as ex:
        q = deque(ex.submit(prepare, seed) for seed in range(min(workers, 20)))
        nxt = len(q)
        while q:
            case, label, exp, perr = q.popleft().result()
            if perr is not None or not case:
                for f in q:
                    f.cancel()
                if perr is not None:
                    ok = False
                    head, _, rest = perr.partition('\n')
                    print(paint(f'Large     {head}', '31'))
                    show('error', rest)
                break
            cases.append((case, label, exp))
            if nxt < 20:
                q.append(ex.submit(prepare, nxt))
                nxt += 1
    shown = False
    for seed, (case, label, exp) in enumerate(cases):
        out, err, code, sec = run([py, str(src)], case, tl * 2 + 2)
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
        print(f'Large {seed + 1:<3}  {verdict(v):<3}  {t}   {paint(label, "2")}', flush=True)
        if v == 'AC':
            continue
        ok = False
        if shown:
            continue
        shown = True  # 詳細は最初に落ちたケースだけ表示する
        if v == 'RE':
            show('error', '\n'.join(err.rstrip().split('\n')[-15:]))
        elif v == 'WA':
            e, o = exp.split(), out.split()
            k = next((i for i, (x, y) in enumerate(zip(e, o)) if x != y), min(len(e), len(o)))
            print(paint(f'  first difference at token #{k + 1}:', '2'))
            print(f'  expected     {e[k] if k < len(e) else "(end of output)"}')
            print(f'  your output  {o[k] if k < len(o) else "(end of output)"}')
            if len(e) != len(o):
                print(paint(f'  (expected {len(e)} tokens, your output has {len(o)})', '2'))
        elif code is None:
            print(paint(f'  stopped after {tl * 2 + 2:g} sec', '2'))
        else:
            print(paint(f'  {sec:.2f} sec > time limit {tl:g} sec', '2'))
        saved = fail_dir / f'{num}-large-input.txt'
        saved.write_text(case, encoding='utf-8')
        try:
            saved = saved.relative_to(ROOT)
        except ValueError:
            pass
        print(paint(f'  (input saved to {saved})', '2'))

print()
print('Result:', verdict('AC') if ok else verdict('NG'))
if ok:
    print(paint('Times are measured on this PC, so treat TLE as a rough guide.', '2'))
sys.exit(0 if ok else 1)
