// 問題ページの「Copy」ボタン（AI に質問するときに貼り付ける用）。
// 問題文・制約・入出力形式・入出力例を Markdown（数式は TeX のまま）でクリップボードに入れる。
(function () {
  var btn = document.querySelector('.copy-problem');
  if (!btn || typeof window.PROBLEM_TEXT !== 'string') return;
  var label = btn.querySelector('.label');
  var original = label.textContent;
  var timer = null;

  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
    return ok;
  }

  function show(ok) {
    label.textContent = ok ? 'Copied' : 'Failed';
    btn.classList.toggle('done', ok);
    clearTimeout(timer);
    timer = setTimeout(function () { label.textContent = original; btn.classList.remove('done'); }, 2000);
  }

  btn.addEventListener('click', function () {
    var text = window.PROBLEM_TEXT;
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { show(true); }, function () { show(fallbackCopy(text)); });
    } else {
      show(fallbackCopy(text));
    }
  });
})();
