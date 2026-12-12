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
  const blocks = document.querySelectorAll('div.md');
  blocks.forEach(function (el, i) { el.innerHTML = render(window.MD_QUEUE[i]); });
  if (window.hljs) document.querySelectorAll('pre code[class*="language-"]').forEach(function (el) { hljs.highlightElement(el); });
})();
