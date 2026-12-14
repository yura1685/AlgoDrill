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
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github.min.css">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header><a href="{root}index.html">{site}</a></header>
<main>
'''

FOOT = '''</main>
<script src="https://cdn.jsdelivr.net/npm/marked@14.1.3/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/highlight.min.js"></script>
<script src="{root}render.js"></script>
</body>
</html>
'''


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
                    v = [s.strip() for s in v[1:-1].split(',') if s.strip()]
                meta[k.strip()] = v
    return meta, text


def md_block(src):
    """Markdown を埋め込む。中身はブラウザで描画される。"""
    data = json.dumps(src, ensure_ascii=False).replace('</', '<\\/')
    return f'<div class="md"></div><script>MD_QUEUE.push({data});</script>\n'


def page(title, root, body):
    return (HEAD.format(title=html.escape(title), root=root, site=SITE_TITLE)
            + '<script>window.MD_QUEUE = [];</script>\n' + body + FOOT.format(root=root))


def info_line(meta):
    parts = []
    for key, label in [('time_limit', '実行時間制限'), ('memory_limit', 'メモリ制限'), ('difficulty', '難易度目安')]:
        if key in meta:
            parts.append(f'{label}: {html.escape(meta[key])}')
    return '<p class="info">' + ' / '.join(parts) + '</p>\n'


def difficulty_html(diff):
    """レーティング帯ごとに色付けした難易度表示"""
    try:
        r = int(diff)
    except ValueError:
        return html.escape(diff)
    bands = [(400, 'gray'), (800, 'brown'), (1200, 'green'), (1600, 'cyan'),
             (2000, 'blue'), (2400, 'yellow'), (2800, 'orange')]
    color = 'red'
    for limit, name in bands:
        if r < limit:
            color = name
            break
    return f'<span class="diff diff-{color}">●</span> {r}'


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

rows = []
for d in sorted(p for p in PROBLEMS.iterdir() if p.is_dir() and (p / 'problem.md').exists()):
    meta, statement = parse_front_matter((d / 'problem.md').read_text())
    title = meta.get('title', d.name)
    tags = meta.get('tags', [])
    pd = out / d.name
    pd.mkdir()

    body = f'<h1>{html.escape(title)}</h1>\n' + info_line(meta)
    body += md_block(statement + '\n\n## 入出力例\n\n' + samples_md(d))
    if (d / 'editorial.md').exists():
        body += '<p class="nav"><a href="editorial.html">解説を見る</a></p>\n'
    (pd / 'index.html').write_text(page(title, '../', body))

    if (d / 'editorial.md').exists():
        _, editorial = parse_front_matter((d / 'editorial.md').read_text())
        body = f'<h1>解説: {html.escape(title)}</h1>\n<p class="nav"><a href="index.html">問題文に戻る</a></p>\n'
        body += md_block(editorial)
        if (d / 'solution.py').exists():
            code = html.escape((d / 'solution.py').read_text())
            body += f'<h2>解答例（Python）</h2>\n<pre><code class="language-python">{code}</code></pre>\n'
        if tags:
            tag_html = ''.join(f'<span class="tag">{html.escape(t)}</span>' for t in tags)
            body += f'<details><summary>タグ（ネタバレ注意）</summary>{tag_html}</details>\n'
        (pd / 'editorial.html').write_text(page('解説: ' + title, '../', body))

    num = d.name.split('-')[0]
    rows.append(f'<tr><td>{num}</td><td><a href="{d.name}/index.html">{html.escape(title)}</a></td>'
                f'<td>{difficulty_html(meta.get("difficulty", "-"))}</td>'
                f'<td><a href="{d.name}/editorial.html">解説</a></td></tr>')

index = (f'<h1>{SITE_TITLE}</h1>\n<p>Claudeに作らせた、アルゴリズム勉強用の問題集です。'
         f'全 {len(rows)} 問。難易度はレーティング換算のおおよその目安です。</p>\n'
         '<table><thead><tr><th>#</th><th>問題</th><th>難易度目安</th><th></th></tr></thead><tbody>\n'
         + '\n'.join(rows) + '\n</tbody></table>\n')
(out / 'index.html').write_text(page(SITE_TITLE, '', index))
print(f'{len(rows)} 問を {out} に出力しました')
