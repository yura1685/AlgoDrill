"""problems/ 以下の Markdown から静的 HTML サイトを site/ に生成する。

  python tools/build.py          # site/ に出力
  python tools/build.py -o out   # 出力先を指定

外部ライブラリは不要（標準ライブラリのみ）。Markdown と数式はブラウザ側で
marked.js と KaTeX によって描画する。
"""
import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(errors='replace')  # 表示できない文字があっても止まらないように
except AttributeError:
    pass

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / 'problems'
ASSETS = Path(__file__).resolve().parent / 'assets'
SITE_TITLE = 'AlgoDrill'

HEAD = '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<script>
(function () {{
  var t = null;
  try {{ t = localStorage.getItem('sakumon-theme'); }} catch (e) {{}}
  if (t !== 'light' && t !== 'dark') t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  document.documentElement.dataset.theme = t;
}})();
</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<div class="paper">
<header class="topbar">
<nav class="crumbs">{crumbs}</nav>
<button type="button" id="theme-toggle" aria-label="ダークモード切り替え" title="ダークモード切り替え"><span class="sun">☀</span><span class="moon">☾</span></button>
</header>
<main class="{main_class}">
'''

FOOT = '''</main>
<footer class="site-footer">AlgoDrill</footer>
</div>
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


def mark_input_format(statement):
    """「## 入力」節のコードブロックを ```format にして、ブラウザ側で数式として描画させる"""
    parts = re.split(r'(?m)^(?=## )', statement)
    for k, sec in enumerate(parts):
        if sec.startswith('## 入力') and not sec.startswith('## 入力例'):
            # 言語指定のないフェンスだけを対象に、開きフェンスにだけ format を付ける
            out, opening = [], True
            for line in sec.split('\n'):
                if line.strip() == '```':
                    out.append('```format' if opening else '```')
                    opening = not opening
                else:
                    out.append(line)
            parts[k] = '\n'.join(out)
    return ''.join(parts)


def md_block(src):
    """Markdown を埋め込む。中身はブラウザで描画される。"""
    data = json.dumps(src, ensure_ascii=False).replace('</', '<\\/')
    return f'<div class="md"></div><script>MD_QUEUE.push({data});</script>\n'


def page(title, root, body, main_class='doc', scripts=None, crumbs=()):
    """crumbs: (表示名, リンク先 or None) の列。先頭にサイト名が付く"""
    if scripts is None:
        scripts = MD_SCRIPTS.format(root=root)
    items = [(SITE_TITLE, f'{root}index.html')] + list(crumbs) if crumbs else []
    crumb_html = '<span class="sep">/</span>'.join(
        (f'<a class="home" href="{href}">{html.escape(label)}</a>' if k == 0 else f'<a href="{href}">{html.escape(label)}</a>')
        if href else f'<span>{html.escape(label)}</span>'
        for k, (label, href) in enumerate(items))
    return (HEAD.format(title=html.escape(title), root=root, site=SITE_TITLE, main_class=main_class, crumbs=crumb_html)
            + '<script>window.MD_QUEUE = [];</script>\n' + body + FOOT.format(root=root, scripts=scripts))


def info_line(meta):
    parts = []
    for key, label in [('time_limit', 'Time Limit'), ('memory_limit', 'Memory Limit'), ('difficulty', 'Difficulty')]:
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


def sample_block(f, raw_html):
    """入力例・出力例のファイルを、末尾の空行も含めてそのままコードブロックにする。
    raw_html=True ならページ用の HTML にする（marked はフェンスの中の末尾の空行を消してしまうため）"""
    text = f.read_text(encoding='utf-8')
    if not text.endswith('\n'):
        text += '\n'
    if raw_html:
        # $ と ` は render.js が数式・コードの目印に使うので文字参照にしておく
        code = html.escape(text).replace('$', '&#36;').replace('`', '&#96;')
        return f'<pre><code>{code}</code></pre>'
    return f'```\n{text}```'


def samples_md(d, raw_html=False):
    out = []
    for i, inf in enumerate(sorted((d / 'samples').glob('*.in')), 1):
        outf, note = inf.with_suffix('.out'), inf.with_suffix('.md')
        out.append(f'### 入力例 {i}\n\n{sample_block(inf, raw_html)}\n\n'
                   f'### 出力例 {i}\n\n{sample_block(outf, raw_html)}\n')
        if note.exists():
            out.append(note.read_text(encoding='utf-8').strip() + '\n')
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
    meta, statement = parse_front_matter((d / 'problem.md').read_text(encoding='utf-8'))
    tags = meta.get('tags', [])
    if isinstance(tags, str):
        tags = [tags] if tags else []
    problems.append({'dir': d, 'id': d.name, 'num': d.name.split('-')[0], 'meta': meta,
                     'statement': statement, 'title': meta.get('title', d.name), 'tags': tags,
                     'has_editorial': (d / 'editorial.md').exists()})


def parse_hints(d):
    """hints.md を「## ヒント 1」のような見出しごとに分け、(見出し, 本文) の列を返す"""
    f = d / 'hints.md'
    if not f.exists():
        return []
    parts = re.split(r'(?m)^## +(.+?)\s*$', f.read_text(encoding='utf-8'))
    return [(parts[k], parts[k + 1].strip()) for k in range(1, len(parts), 2)]


def hints_html(hints):
    """ヒントは折りたたんでおき、詰まったら 1 つずつ開けるようにする"""
    if not hints:
        return ''
    items = ''.join(f'<details class="hint"><summary>{html.escape(h)}</summary>\n{md_block(t)}</details>\n'
                    for h, t in hints)
    return f'<h2>ヒント</h2>\n<div class="hints">\n{items}</div>\n'


def solved_button(pid):
    return (f'<button type="button" class="solved-toggle" data-id="{html.escape(pid)}" aria-pressed="false">'
            '<span class="check">✓</span><span class="label">Solved</span></button>')


def copy_button():
    return ('<button type="button" class="copy-problem" title="問題文・制約・入出力形式・入出力例をまとめてコピー">'
            '<span class="label">Copy</span></button>')


def copy_text(pr, samples):
    """AI に質問するとき貼り付ける用のテキスト（難易度・タグはネタバレになるので含めない）"""
    meta = pr['meta']
    limits = ' / '.join(f'{label}: {meta[key]}' for key, label in
                        [('time_limit', '実行時間制限'), ('memory_limit', 'メモリ制限')] if key in meta)
    head = f'# {pr["title"]}\n\n' + (limits + '\n\n' if limits else '')
    return head + pr['statement'].strip() + '\n\n## 入出力例\n\n' + samples.strip() + '\n'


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
    return f'<nav class="pager">{cells[0]}<a class="up" href="../index.html">問題一覧</a>{cells[1]}</nav>\n'


for i, pr in enumerate(problems):
    d, meta, title, tags = pr['dir'], pr['meta'], pr['title'], pr['tags']
    pd = out / pr['id']
    pd.mkdir()

    links = '<a href="editorial.html">Editorial</a>' if pr['has_editorial'] else ''
    copy_data = json.dumps(copy_text(pr, samples_md(d)), ensure_ascii=False).replace('</', '<\\/')
    body = (f'<header class="problem-head"><p class="num">Problem {pr["num"]}</p>'
            f'<h1>{html.escape(title)}</h1>{info_line(meta)}'
            f'<p class="links">{links}{solved_button(pr["id"])}{copy_button()}</p></header>\n'
            f'<script>window.PROBLEM_TEXT = {copy_data};</script>\n')
    body += md_block(mark_input_format(pr['statement']) + '\n\n## 入出力例\n\n' + samples_md(d, raw_html=True))
    body += hints_html(parse_hints(d))
    body += pager(i, 'index.html')
    (pd / 'index.html').write_text(page(f'{pr["num"]} {title} - {SITE_TITLE}', '../', body,
                                        scripts=MD_SCRIPTS.format(root='../') + '<script src="../copy.js"></script>\n',
                                        crumbs=[(f'{pr["num"]} {title}', None)]), encoding='utf-8')

    if pr['has_editorial']:
        _, editorial = parse_front_matter((d / 'editorial.md').read_text(encoding='utf-8'))
        body = (f'<header class="problem-head"><p class="num">Editorial {pr["num"]}</p>'
                f'<h1>{html.escape(title)}</h1>'
                f'<p class="links"><a href="index.html">Problem</a>{solved_button(pr["id"])}</p></header>\n')
        body += md_block(editorial)
        if (d / 'solution.py').exists():
            code = html.escape((d / 'solution.py').read_text(encoding='utf-8'))
            body += f'<h2>解答例（Python）</h2>\n<pre><code class="language-python">{code}</code></pre>\n'
        if tags:
            tag_html = ''.join(f'<span class="tag">{html.escape(t)}</span>' for t in tags)
            body += f'<details class="spoiler"><summary>タグ（ネタバレ注意）</summary>{tag_html}</details>\n'
        body += pager(i, 'editorial.html')
        (pd / 'editorial.html').write_text(page(f'解説: {pr["num"]} {title} - {SITE_TITLE}', '../', body,
                                                crumbs=[(f'{pr["num"]} {title}', 'index.html'), ('解説', None)]),
                                       encoding='utf-8')


# ---------- トップページ ----------
def esc(x):
    return html.escape(str(x), quote=True)


cards = []
band_count = {name: 0 for _, name, _ in BANDS}
for pr in problems:
    meta = pr['meta']
    diff = meta.get('difficulty', '')
    band = band_of(diff)
    if band:
        band_count[band] += 1
    tag_html = ''.join(f'<button type="button" class="tag" data-tag="{esc(t)}">{esc(t)}</button>' for t in pr['tags'])
    editorial = (f'<a class="ed" href="{pr["id"]}/editorial.html">解説</a>' if pr['has_editorial'] else '')
    cards.append(
        f'<li class="card" data-id="{esc(pr["id"])}" data-num="{esc(pr["num"])}" data-diff="{esc(diff)}" '
        f'data-band="{band or ""}" data-title="{esc(pr["title"])}" data-tags="{esc(json.dumps(pr["tags"], ensure_ascii=False))}">'
        f'<span class="num">{pr["num"]}</span>'
        f'<a class="title" href="{pr["id"]}/index.html">{esc(pr["title"])}</a>'
        f'<span class="leader" aria-hidden="true"></span>{difficulty_html(diff)}'
        f'<span class="actions">{editorial}{solved_button(pr["id"])}</span>'
        f'<div class="tags">{tag_html}</div></li>')

total = len(problems)
legend = ''.join(
    f'<button type="button" class="band-chip" data-band="{name}"><span class="diff diff-{name}"><span class="dot"></span></span>'
    f'{lo}–{hi - 1 if hi < 10 ** 8 else ""}<span class="count">({band_count[name]})</span></button>'
    for (lo, (hi, name, label)) in zip([0] + [b[0] for b in BANDS], BANDS) if band_count[name])

index = f"""<h1 class="site-title">{SITE_TITLE}</h1>
<p class="subtitle">Problems for learning algorithms</p>
<p class="abstract"><span class="label">Abstract.</span>
Claudeに作成させたアルゴリズム学習用の問題集です。各問題には学習のテーマが一つずつ設定されています。問題文や解説には誤りが含まれている可能性があります。</p>
<p class="stats">Solved <span id="solved-count">0</span> / {total}</p>

<h2 class="contents-head">Contents</h2>
<section class="toolbar" aria-label="絞り込み">
<div class="row">
<label><input type="checkbox" id="unsolved"> 未解決のみ</label>
<label title="タグは解法のヒントになります"><input type="checkbox" id="show-tags"> タグを表示</label>
<select id="sort" aria-label="並べ替え">
<option value="num">番号順</option>
<option value="diff-asc">難易度が低い順</option>
<option value="diff-desc">難易度が高い順</option>
</select>
</div>
<div class="row">
<span class="chips">{legend}</span>
</div>
<div class="tag-filter" id="tag-filter" hidden></div>
</section>

<ol class="cards" id="cards">
{chr(10).join(cards)}
</ol>
<p class="empty" id="empty" hidden>条件に合う問題がありません。</p>
<p class="note"><span id="shown">{total}</span> 問を表示中。難易度はレーティング換算のおおよその目安です。</p>
"""
(out / 'index.html').write_text(page(SITE_TITLE, '', index, main_class='home',
                                     scripts='<script src="index.js"></script>\n'), encoding='utf-8')
print(f'{total} 問を {out} に出力しました')
