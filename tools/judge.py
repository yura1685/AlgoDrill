"""自分の解答を手元でジャッジする（PyPy で実行）。

  python tools/judge.py mine/001.py          # ファイル名の先頭 3 桁から問題を判断
  python tools/judge.py mine/a.py -p 001     # 問題番号を指定
  python tools/judge.py mine/001.py -n 100   # Small（小さいランダムテスト）の件数（既定 30）
  python tools/judge.py mine/001.py --samples-only
  python tools/judge.py mine/001.py --no-large      # Large（制約いっぱいの入力）を飛ばす
  python tools/judge.py mine/001.py --shrink        # 反例を時間をかけて探し、小さくする

VS Code では、解答ファイルを開いた状態で Ctrl+Shift+B を押すと実行される（.vscode/tasks.json）。

1. Sample: 入出力例（samples/*.in）で実行し、出力と実行時間を確認する
2. Small: gen.py で作ったランダムな小さい入力で、naive.py（愚直解）と出力を比べる
3. Large: gen_large.py <seed> で作った制約いっぱいの入力で、solution.py（想定解）と出力を比べ、
   実行時間を測る。gen_large.py は標準エラー出力にケースの説明を出し、ケースがない seed では何も出力しない。
4. 途中で落ちても止めずに全部実行し、最後に件数を集計する。落ちたケースの詳細は、判定の種類
   （WA / RE / TLE）ごとに最初の 1 件だけ表示する。
5. Small で落ちたケースを表示するときは、seed を変えて gen.py の入力をたくさん作り、同じ判定で落ちる入力のうち
   一番小さいもの（数などの個数 → 文字数の順で比べる）を探して表示する（反例の縮小）。
   入力そのものは書き換えないので、縮小した入力も必ず問題の制約を満たす。

解答は「制限時間 + 1 秒」で強制終了する。制限時間を超えたら TLE。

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
parser.add_argument('-n', type=int, default=30, help='number of small random tests (default 30)')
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
# gen.py をプロセス内で実行するあいだ sys.stdout が差し替わるので、表示はこちらに書く
OUT = sys.stdout


def say(*a, end='\n'):
    print(*a, end=end, file=OUT, flush=True)


color = sys.stdout.isatty() or os.environ.get('TERM_PROGRAM') == 'vscode'
if color and os.name == 'nt':
    os.system('')  # Windows の端末で色を有効にする


def paint(s, code):
    return f'\033[{code}m{s}\033[0m' if color else s


COLOR = {'AC': '32;1', 'WA': '31;1', 'RE': '31;1', 'TLE': '33;1'}


def verdict(v, width=3):
    return paint(v.ljust(width), COLOR.get(v, '31;1'))


def show(title, text, limit=30):
    lines = text.rstrip('\n').split('\n')
    say(paint(f'--- {title} ---', '2'))
    say('\n'.join(lines[:limit]))
    if len(lines) > limit:
        say(paint(f'... ({len(lines) - limit} more lines)', '2'))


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
        say(paint('PyPy not found (pypy3 / pypy). Using ' + py + ' instead.', '33'))

# 実行時間制限（problem.md の time_limit: 2 sec）
tl = 2.0
head = (prob / 'problem.md').read_text(encoding='utf-8')
m = re.search(r'^time_limit:\s*([\d.]+)', head, re.M)
if m:
    tl = float(m.group(1))
KILL = tl + 1  # 解答をこの秒数で強制終了する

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


# ---------- Small / Large の準備 ----------
gen, naive = prob / 'gen.py', prob / 'naive.py'
glarge, model = prob / 'gen_large.py', prob / 'solution.py'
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


def judge_case(case, limit=None):
    """(判定, a, b) を返す。WA なら a=naive.py の出力, b=自分の出力。RE / NAIVE なら a=エラー。
    TLE なら a=説明。limit（秒）を付けたときは、その時間で終わらなければ判定 None（分からない）"""
    t = KILL if limit is None else min(KILL, limit)
    out, err, code, sec = run([py, str(src)], case, t)
    if code is None:
        return ('TLE' if t >= KILL else None), f'stopped after {KILL:g} sec', ''
    if code != 0:
        return 'RE', err, ''
    if sec > tl:
        return 'TLE', f'{sec:.2f} sec > time limit {tl:g} sec', ''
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


def run_ordered(seeds, stop_at=float('inf')):
    """seeds を並列に試し、seed の順に check の結果を返す（ジェネレータ）"""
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
        try:
            while q:
                yield q.popleft().result()
                fill()
        finally:
            for f in q:
                f.cancel()


def size(case):
    """入力の大きさ。(数などの個数, その文字数の合計) で比べる"""
    t = case.split()
    return len(t), sum(map(len, t))


IDLE_LIMIT = 20000  # これだけ続けて小さい入力が出なければ、もう縮まないとみなす


def shrink(failed, first_seed, budget):
    """seed を変えて入力をたくさん作り、今の反例より小さい入力だけを試して、同じ判定で落ちるものを探す。
    ((大きさ, seed, 入力, 判定, a, b), 試した seed の数) を返す"""
    seed0, case0, v0, a0, b0 = failed
    best = (size(case0), seed0, case0, v0, a0, b0)
    deadline = time.perf_counter() + budget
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
        v, a, b = judge_case(case, left + 1)
        if v != v0:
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


def setup_gen():
    """gen.py をプロセス内で実行できるか確かめる（別プロセスで実行したときと同じ入力になるか）"""
    global gen_code
    try:
        gen_code = compile(gen.read_text(encoding='utf-8'), str(gen), 'exec')
        if gen_inproc(0) != gen_sub(0)[0]:
            gen_code = None
    except (Exception, SystemExit):
        gen_code = None


MARK = {'AC': '.', 'WA': 'W', 'RE': 'R', 'TLE': 'T'}
results = []     # 各ケースの判定
first_fail = {}  # 判定の種類 -> 最初に落ちたケースの詳細
broken = False   # gen.py / naive.py / gen_large.py / solution.py のエラー（問題側の不具合）


def record(v, detail):
    results.append(v)
    if v != 'AC' and v not in first_fail:
        first_fail[v] = detail


def decide(out, code, sec, exp):
    if code is None:
        return 'TLE'
    if code != 0:
        return 'RE'
    if sec > tl:
        return 'TLE'
    return 'AC' if out.split() == exp.split() else 'WA'


def time_col(code, sec):
    t = f'>{KILL:g}s' if code is None else f'{sec:.2f}s'
    return f'{t:>6} / {tl:g}s'


def tle_reason(code, sec):
    return f'stopped after {KILL:g} sec' if code is None else f'{sec:.2f} sec > time limit {tl:g} sec'


def save_input(name, case):
    saved = fail_dir / name
    saved.write_text(case, encoding='utf-8')
    try:
        saved = saved.relative_to(ROOT)
    except ValueError:
        pass
    say(paint(f'(input saved to {saved})', '2'))


say(f'Problem {prob.name}  (time limit {tl:g} sec)')
say(paint(f'Solution: {src.name}  /  Interpreter: {py}', '2'))
say()
fail_dir = src.parent

# ---------- 1. Sample（入出力例） ----------
for i, inf in enumerate([] if args.shrink else sorted((prob / 'samples').glob('*.in')), 1):
    inp = inf.read_text(encoding='utf-8')
    exp = inf.with_suffix('.out').read_text(encoding='utf-8')
    out, err, code, sec = run([py, str(src)], inp, KILL)
    v = decide(out, code, sec, exp)
    say(f'{"Sample " + str(i):<11}{verdict(v)}  {time_col(code, sec)}')
    record(v, ('sample', i, inp, exp, out, err, code, sec))

# ---------- 2. Small（小さいランダムテスト。naive.py と比べる） ----------
has_small = gen.exists() and naive.exists()
if args.shrink and has_small:
    setup_gen()
    say(f'Searching for a failing case (up to {SEARCH_TIME:g} sec), compared with naive.py ...')
    passed = 0
    for seed, case, v, a, b in run_ordered(itertools.count(), time.perf_counter() + SEARCH_TIME):
        if v in ('GEN', 'NAIVE'):
            broken = True
            say(paint(f'Small      error in {"gen.py" if v == "GEN" else "naive.py"} (seed {seed})', '31'))
            show('error', a)
            break
        if v != 'AC':
            say(f'{"Small":<11}{verdict(v)}  failed on case #{passed + 1} (seed {seed})')
            record(v, ('small', seed, case, v, a, b))
            break
        passed += 1
        results.append('AC')
    else:
        say(f'{"Small":<11}{verdict("AC")}  no failing case in {passed} cases')
elif not args.samples_only and args.n > 0 and has_small:
    setup_gen()
    say(f'{"Small":<11}', end='')
    done = 0
    small = []
    for seed, case, v, a, b in run_ordered(range(args.n)):
        if v in ('GEN', 'NAIVE'):
            broken = True
            say()
            say(paint(f'Small      error in {"gen.py" if v == "GEN" else "naive.py"} (seed {seed})', '31'))
            show('error', a)
            break
        if done and done % 50 == 0:
            say('\n' + ' ' * 11, end='')
        say(paint(MARK[v], COLOR[v]), end='')
        record(v, ('small', seed, case, v, a, b))
        small.append(v)
        done += 1
    else:
        legend = '' if all(v == 'AC' for v in small) else paint('   (. AC  W WA  R RE  T TLE)', '2')
        say(f'  {small.count("AC")}/{done}{legend}')

# ---------- 3. Large（制約いっぱいの入力。solution.py と比べ、時間を測る） ----------
if args.samples_only or args.shrink or args.no_large:
    pass
elif not glarge.exists():
    say(paint(f'{"Large":<11}not available for this problem yet', '2'))
else:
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
                    broken = True
                    head, _, rest = perr.partition('\n')
                    say(paint(f'Large      {head}', '31'))
                    show('error', rest)
                break
            cases.append((case, label, exp))
            if nxt < 20:
                q.append(ex.submit(prepare, nxt))
                nxt += 1
    for seed, (case, label, exp) in enumerate(cases):
        out, err, code, sec = run([py, str(src)], case, KILL)
        v = decide(out, code, sec, exp)
        say(f'{"Large " + str(seed + 1):<11}{verdict(v)}  {time_col(code, sec)}   {paint(label, "2")}')
        record(v, ('large', seed, label, case, exp, out, err, code, sec))

# ---------- 4. 落ちたケースの詳細（判定の種類ごとに最初の 1 件） ----------
saved_small = False
for v, d in first_fail.items():
    say()
    where = {'sample': f'Sample {d[1]}', 'small': f'Small (seed {d[1]})', 'large': f'Large {d[1] + 1}  {d[2]}'}[d[0]]
    say(paint('==== ', '2') + verdict(v, 0) + f'  {where}' + paint(' ====', '2'))
    if d[0] == 'sample':
        _, i, inp, exp, out, err, code, sec = d
        if v == 'TLE':
            say(paint(tle_reason(code, sec), '2'))
        show('input', inp)
        if v == 'WA':
            show('expected', exp)
            show('your output', out)
        elif v == 'RE':
            show('error', '\n'.join(err.rstrip().split('\n')[-15:]))
    elif d[0] == 'small':
        _, seed, case, v0, a, b = d
        if args.shrink_time > 0:
            say(paint(f'Shrinking the failing case (up to {args.shrink_time:g} sec) ...', '2'))
            (k1, seed1, case, _, a, b), tried = shrink((seed, case, v0, a, b), max(args.n, seed + 1), args.shrink_time)
            k0 = size(d[2])
            if seed1 != seed:
                say(f'Shrunk: {k0[0]} tokens ({k0[1]} chars) -> {k1[0]} tokens ({k1[1]} chars)'
                    + paint(f'   (gen.py seed {seed1}, tried {tried} seeds)', '2'))
            else:
                say(paint(f'No smaller failing case found (tried {tried} seeds).', '2'))
        if v == 'TLE':
            say(paint(a, '2'))
        show('input', case)
        if v == 'WA':
            show('expected (naive.py)', a)
            show('your output', b)
        elif v == 'RE':
            show('error', '\n'.join(a.rstrip().split('\n')[-15:]))
        if not saved_small:
            saved_small = True
            save_input(f'{num}-failed-input.txt', case)
    else:
        _, seed, label, case, exp, out, err, code, sec = d
        if v == 'TLE':
            say(tle_reason(code, sec))
        elif v == 'RE':
            show('error', '\n'.join(err.rstrip().split('\n')[-15:]))
        else:  # 入力が大きいので、最初に食い違った場所だけ表示する
            e, o = exp.split(), out.split()
            k = next((j for j, (x, y) in enumerate(zip(e, o)) if x != y), min(len(e), len(o)))
            say(paint(f'first difference at token #{k + 1}:', '2'))
            say(f'  expected     {e[k] if k < len(e) else "(end of output)"}')
            say(f'  your output  {o[k] if k < len(o) else "(end of output)"}')
            if len(e) != len(o):
                say(paint(f'  (expected {len(e)} tokens, your output has {len(o)})', '2'))
        # 入力は大きいので保存しない。同じ入力は gen_large.py で作り直せる
        gl = glarge.relative_to(ROOT)
        say(paint(f'(to get this input: {Path(sys.executable).stem} {gl} {seed} > large.txt)', '2'))

# ---------- 5. 集計 ----------
ac = results.count('AC')
ok = not broken and ac == len(results)
fails = ', '.join(f'{v} {results.count(v)}' for v in ('WA', 'RE', 'TLE') if v in results)
say()
say('Result: ' + verdict('AC' if ok else 'NG', 0) + f'  ({ac}/{len(results)} AC' + (f', {fails})' if fails else ')'))
if ok or 'TLE' in results:
    say(paint('Times are measured on this PC, so treat TLE as a rough guide.', '2'))
sys.exit(0 if ok else 1)
