// Markdown + 数式（$...$, $$...$$）を描画する。
// コードブロック内の $ は数式として扱わない。
(function () {
  function render(src) {
    const math = [];
    const parts = src.split(/(```[\s\S]*?```|`[^`\n]*`)/);
    for (let i = 0; i < parts.length; i += 2) {
      parts[i] = parts[i].replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, function (_, d, t) {
        math.push(d !== undefined ? [d, true] : [t, false]);
        return 'MATHPLACEHOLDER' + (math.length - 1) + 'END';
      });
    }
    let out = marked.parse(parts.join(''));
    out = out.replace(/MATHPLACEHOLDER(\d+)END/g, function (_, i) {
      const [tex, display] = math[+i];
      return katex.renderToString(tex, { displayMode: display, throwOnError: false });
    });
    return out;
  }

  // 入力形式（```format のブロック）の 1 行を TeX にする。
  //   "A_1 A_2 ... A_N" -> "A_1 \quad A_2 \quad \ldots \quad A_N"
  //   "..." だけの行     -> "\vdots"
  function formatLineToTex(line) {
    const t = line.trim();
    if (/^(\.\.\.|:|⋮|\\vdots)$/.test(t)) return '\\vdots';
    return t.split(/\s+/).map(function (tok) {
      tok = tok.replace(/\.\.\.|…/g, '\\ldots ');
      // 2 文字以上の英字の名前（query_i など）は立体にする
      return tok.replace(/^([A-Za-z]{2,})(?=_|$)/, '\\mathrm{$1}');
    }).join(' \\quad ');
  }
  window.formatLineToTex = formatLineToTex;

  function renderFormats(root) {
    root.querySelectorAll('pre > code.language-format').forEach(function (code) {
      const box = document.createElement('div');
      box.className = 'format';
      code.textContent.replace(/\n+$/, '').split('\n').forEach(function (line) {
        const row = document.createElement('div');
        row.innerHTML = line.trim() ? katex.renderToString(formatLineToTex(line), { throwOnError: false }) : '&nbsp;';
        box.appendChild(row);
      });
      code.parentNode.replaceWith(box);
    });
  }

  if (typeof document === 'undefined') return;
  const blocks = document.querySelectorAll('div.md');
  blocks.forEach(function (el, i) { el.innerHTML = render(window.MD_QUEUE[i]); renderFormats(el); });
  if (window.hljs) document.querySelectorAll('pre code[class*="language-"]').forEach(function (el) { hljs.highlightElement(el); });
})();
