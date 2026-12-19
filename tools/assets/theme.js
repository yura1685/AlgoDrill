// ダークモードの切り替えと「Solved」記録（localStorage）。全ページ共通。
(function () {
  var root = document.documentElement;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  function applyHL() {
    var dark = root.dataset.theme === 'dark';
    var l = document.getElementById('hl-light'), d = document.getElementById('hl-dark');
    if (l) l.disabled = dark;
    if (d) d.disabled = !dark;
  }
  applyHL();
  var btn = document.getElementById('theme-toggle');
  if (btn) btn.addEventListener('click', function () {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    store('sakumon-theme', root.dataset.theme);
    applyHL();
  });

  var KEY = 'sakumon-solved';
  function load() { try { return JSON.parse(store(KEY) || '{}') || {}; } catch (e) { return {}; } }
  var solved = load();
  window.SakumonSolved = {
    has: function (id) { return !!solved[id]; },
    count: function () { return Object.keys(solved).length; },
    onChange: null
  };
  function paint() {
    document.querySelectorAll('.solved-toggle').forEach(function (b) {
      var on = !!solved[b.dataset.id];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      var card = b.closest('.card');
      if (card) card.classList.toggle('is-solved', on);
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.solved-toggle');
    if (!b) return;
    var id = b.dataset.id;
    if (solved[id]) delete solved[id]; else solved[id] = Date.now();
    store(KEY, JSON.stringify(solved));
    paint();
    if (window.SakumonSolved.onChange) window.SakumonSolved.onChange();
  });
  paint();
})();
