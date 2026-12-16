"""problems/ 以下の Markdown から静的 HTML サイトを site/ に生成する。

  python tools/build.py          # site/ に出力
  python tools/build.py -o out   # 出力先を指定

外部ライブラリは不要（標準ライブラリのみ）。Markdown と数式はブラウザ側で
marked.js と KaTeX によって描画する。
"""
import argparse
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'
ASSETS = Path(__file__).resolve().parent / 'assets'
SITE_TITLE = 'sakumon'

HEAD = '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script>
(function () {{
  var t = null;
  try {{ t = localStorage.getItem('sakumon-theme'); }} catch (e) {{}}
  if (t !== 'light' && t !== 'dark') t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  document.documentElement.dataset.theme = t;
}})();
</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" id="hl-light" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github.min.css">
<link rel="stylesheet" id="hl-dark" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github-dark.min.css">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header class="site-header"><div class="inner">
<a class="brand" href="{root}index.html"><svg class="logo" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5.5 6 17.5M12 5.5l6 12" /><circle cx="12" cy="5" r="2.6" /><circle cx="6" cy="18" r="2.6" /><circle cx="18" cy="18" r="2.6" /></svg>{site}</a>
<nav>
<a href="{root}index.html">問題一覧</a>
<button type="button" id="theme-toggle" aria-label="ダークモード切り替え" title="ダークモード切り替え"><span class="sun">☀</span><span class="moon">☾</span></button>
</nav>
</div></header>
<main class="{main_class}">
'''

FOOT = '''</main>
<footer class="site-footer">sakumon — Claude と作ったアルゴリズム問題集</footer>
<script src="{root}theme.js"></script>
{scripts}</body>
</html>
'''

MD_SCRIPTS = '''<script src="https://cdn.jsdelivr.net/npm/marked@14.1.3/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/highlight.min.js"></script>
<script src="{root}render.js"></script>
'''

# (上限, 色名, 表示名)
BANDS = [(400, 'gray', '灰'), (800, 'brown', '茶'), (1200, 'green', '緑'), (1600, 'cyan', '水'),
         (2000, 'blue', '青'), (2400, 'yellow', '黄'), (2800, 'orange', '橙'), (10 ** 9, 'red', '赤')]


def split_list(s):
    """カンマ区切りのリスト。括弧の中のカンマでは区切らない（例: (min,+) 半環）"""
    items, depth, cur = [], 0, ''
    for ch in s:
        if ch in '([{（':
            depth += 1
        elif ch in ')]}）':
            depth -= 1
        if ch == ',' and depth == 0:
            items.append(cur)
            cur = ''
        else:
            cur += ch
    items.append(cur)
    return [x.strip() for x in items if x.strip()]


def parse_front_matter(text):
    """先頭の --- で囲まれた簡易 YAML（key: value のみ）を読む。"""
    meta = {}
    if text.startswith('---\n'):
        head, _, text = text[4:].partition('\n---\n')
        for line in head.splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                v = v.strip()
                if v.startswith('[') and v.endswith(']'):
                    v = split_list(v[1:-1])
                meta[k.strip()] = v
    return meta, text


def md_block(src):
    """Markdown を埋め込む。中身はブラウザで描画される。"""
    data = json.dumps(src, ensure_ascii=False).replace('</', '<\\/')
    return f'<div class="md"></div><script>MD_QUEUE.push({data});</script>\n'


def page(title, root, body, main_class='doc', scripts=None):
    if scripts is None:
        scripts = MD_SCRIPTS.format(root=root)
    return (HEAD.format(title=html.escape(title), root=root, site=SITE_TITLE, main_class=main_class)
            + '<script>window.MD_QUEUE = [];</script>\n' + body + FOOT.format(root=root, scripts=scripts))


def info_line(meta):
    parts = []
    for key, label in [('time_limit', '実行時間制限'), ('memory_limit', 'メモリ制限'), ('difficulty', '難易度目安')]:
        if key in meta:
            parts.append(f'{label}: {html.escape(meta[key])}')
    return '<p class="info">' + ' / '.join(parts) + '</p>\n'


def band_of(diff):
    try:
        r = int(diff)
    except (TypeError, ValueError):
        return None
    for limit, name, _ in BANDS:
        if r < limit:
            return name


def difficulty_html(diff):
    """レーティング帯ごとに色付けした難易度表示"""
    band = band_of(diff)
    if band is None:
        return html.escape(str(diff))
    return f'<span class="diff diff-{band}"><span class="dot"></span>{int(diff)}</span>'


def samples_md(d):
    out = []
    for i, inf in enumerate(sorted((d / 'samples').glob('*.in')), 1):
        outf, note = inf.with_suffix('.out'), inf.with_suffix('.md')
        out.append(f'### 入力例 {i}\n\n```\n{inf.read_text().rstrip()}\n```\n\n'
                   f'### 出力例 {i}\n\n```\n{outf.read_text().rstrip()}\n```\n')
        if note.exists():
            out.append(note.read_text().strip() + '\n')
    return '\n'.join(out)


parser = argparse.ArgumentParser()
parser.add_argument('-o', '--out', default=str(ROOT / 'site'))
args = parser.parse_args()
out = Path(args.out)
if out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True)
for f in ASSETS.iterdir():
    shutil.copy(f, out / f.name)

problems = []
for d in sorted(p for p in PROBLEMS.iterdir() if p.is_dir() and (p / 'problem.md').exists()):
    meta, statement = parse_front_matter((d / 'problem.md').read_text())
    tags = meta.get('tags', [])
    if isinstance(tags, str):
        tags = [tags] if tags else []
    problems.append({'dir': d, 'id': d.name, 'num': d.name.split('-')[0], 'meta': meta,
                     'statement': statement, 'title': meta.get('title', d.name), 'tags': tags,
                     'has_editorial': (d / 'editorial.md').exists()})


def solved_button(pid):
    return (f'<button type="button" class="solved-toggle" data-id="{html.escape(pid)}" aria-pressed="false">'
            '<span class="check">✓</span><span class="label">解いた</span></button>')


def pager(i, page_name):
    """前後の問題へのリンク"""
    cells = []
    for j, cls, arrow in [(i - 1, 'prev', '←'), (i + 1, 'next', '→')]:
        if 0 <= j < len(problems):
            q = problems[j]
            label = f'{arrow} {q["num"]} {html.escape(q["title"])}' if cls == 'prev' else f'{q["num"]} {html.escape(q["title"])} {arrow}'
            cells.append(f'<a class="{cls}" href="../{q["id"]}/{page_name}">{label}</a>')
        else:
            cells.append(f'<span class="{cls}"></span>')
    return f'<nav class="pager">{cells[0]}<a class="up" href="../index.html">一覧</a>{cells[1]}</nav>\n'


for i, pr in enumerate(problems):
    d, meta, title, tags = pr['dir'], pr['meta'], pr['title'], pr['tags']
    pd = out / pr['id']
    pd.mkdir()

    head = (f'<div class="problem-head"><span class="num">{pr["num"]}</span>'
            f'<h1>{html.escape(title)}</h1>{solved_button(pr["id"])}</div>\n')
    body = head + info_line(meta)
    if pr['has_editorial']:
        body += '<p class="nav"><a href="editorial.html">解説を見る</a></p>\n'
    body += md_block(pr['statement'] + '\n\n## 入出力例\n\n' + samples_md(d))
    body += pager(i, 'index.html')
    (pd / 'index.html').write_text(page(f'{pr["num"]} {title} - {SITE_TITLE}', '../', body))

    if pr['has_editorial']:
        _, editorial = parse_front_matter((d / 'editorial.md').read_text())
        body = (f'<div class="problem-head"><span class="num">{pr["num"]}</span>'
                f'<h1>解説: {html.escape(title)}</h1>{solved_button(pr["id"])}</div>\n'
                '<p class="nav"><a href="index.html">問題文に戻る</a></p>\n')
        body += md_block(editorial)
        if (d / 'solution.py').exists():
            code = html.escape((d / 'solution.py').read_text())
            body += f'<h2>解答例（Python）</h2>\n<pre><code class="language-python">{code}</code></pre>\n'
        if tags:
            tag_html = ''.join(f'<span class="tag">{html.escape(t)}</span>' for t in tags)
            body += f'<details class="spoiler"><summary>タグ（ネタバレ注意）</summary>{tag_html}</details>\n'
        body += pager(i, 'editorial.html')
        (pd / 'editorial.html').write_text(page(f'解説: {pr["num"]} {title} - {SITE_TITLE}', '../', body))


# ---------- トップページ ----------
def esc(x):
    return html.escape(str(x), quote=True)


cards = []
band_count = {name: 0 for _, name, _ in BANDS}
diffs = []
for pr in problems:
    meta = pr['meta']
    diff = meta.get('difficulty', '')
    band = band_of(diff)
    if band:
        band_count[band] += 1
        diffs.append(int(diff))
    tag_html = ''.join(f'<button type="button" class="tag" data-tag="{esc(t)}">{esc(t)}</button>' for t in pr['tags'])
    limits = ' / '.join(meta[k] for k in ('time_limit', 'memory_limit') if k in meta)
    editorial = (f'<a class="btn-ghost" href="{pr["id"]}/editorial.html">解説</a>' if pr['has_editorial'] else '')
    cards.append(
        f'<li class="card" data-id="{esc(pr["id"])}" data-num="{esc(pr["num"])}" data-diff="{esc(diff)}" '
        f'data-band="{band or ""}" data-title="{esc(pr["title"])}" data-tags="{esc(json.dumps(pr["tags"], ensure_ascii=False))}">'
        f'<span class="num">{pr["num"]}</span>'
        f'<div class="main"><a class="title" href="{pr["id"]}/index.html">{esc(pr["title"])}</a>'
        f'<div class="sub">{difficulty_html(diff)}<span class="limits">{esc(limits)}</span></div>'
        f'<div class="tags">{tag_html}</div></div>'
        f'<div class="actions">{editorial}{solved_button(pr["id"])}</div></li>')

total = len(problems)
dist = ''.join(
    f'<span class="seg diff-bg-{name}" style="flex:{c}" title="{label} ({lo}–): {c} 問"></span>'
    for (lo, (_, name, label)) in zip([0] + [b[0] for b in BANDS], BANDS) if (c := band_count[name]))
legend = ''.join(
    f'<button type="button" class="band-chip" data-band="{name}"><span class="diff diff-{name}"><span class="dot"></span></span>'
    f'{lo}–{hi - 1 if hi < 10 ** 8 else ""}<span class="count">{band_count[name]}</span></button>'
    for (lo, (hi, name, label)) in zip([0] + [b[0] for b in BANDS], BANDS) if band_count[name])
avg = round(sum(diffs) / len(diffs)) if diffs else '-'
lo_hi = f'{min(diffs)}–{max(diffs)}' if diffs else '-'

index = f"""<section class="hero">
<div class="hero-text">
<h1>{SITE_TITLE}</h1>
<p class="lead">Claude と作った、アルゴリズムを学ぶための競技プログラミング問題集。<br>
一問ごとに「これを学ぶ」という典型テーマがあり、解説と Python の解答例が付いています。</p>
</div>
<dl class="stats">
<div><dt>問題数</dt><dd>{total}</dd></div>
<div><dt>難易度</dt><dd>{lo_hi}</dd></div>
<div><dt>平均</dt><dd>{avg}</dd></div>
<div><dt>解いた</dt><dd><span id="solved-count">0</span><small> / {total}</small></dd></div>
</dl>
<div class="bars">
<span class="bar-label">進捗</span><div class="progress" aria-hidden="true"><span id="solved-bar"></span></div>
<span class="bar-label">難易度分布</span><div class="dist">{dist}</div>
</div>
</section>

<section class="toolbar" aria-label="絞り込み">
<input type="search" id="q" placeholder="番号・タイトルで検索" autocomplete="off">
<select id="sort" aria-label="並べ替え">
<option value="num">番号順</option>
<option value="diff-asc">難易度が低い順</option>
<option value="diff-desc">難易度が高い順</option>
</select>
<div class="chips">{legend}</div>
<div class="switches">
<label><input type="checkbox" id="unsolved"> 未解決のみ</label>
<label title="タグは解法のヒントになります"><input type="checkbox" id="show-tags"> タグを表示（ネタバレ）</label>
</div>
<div class="tag-filter" id="tag-filter" hidden></div>
</section>

<p class="result-line"><span id="shown">{total}</span> 問を表示 <button type="button" id="reset" hidden>条件をクリア</button></p>
<ol class="cards" id="cards">
{chr(10).join(cards)}
</ol>
<p class="empty" id="empty" hidden>条件に合う問題がありません。</p>
<p class="note">難易度はレーティング換算のおおよその目安です。「解いた」の記録はこのブラウザにだけ保存されます。</p>
"""
(out / 'index.html').write_text(page(SITE_TITLE, '', index, main_class='home',
                                     scripts='<script src="index.js"></script>\n'))
print(f'{total} 問を {out} に出力しました')
