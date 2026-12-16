// トップページの検索・絞り込み・並べ替え
(function () {
  var list = document.getElementById('cards');
  var cards = Array.prototype.slice.call(list.children);
  var $ = function (id) { return document.getElementById(id); };
  var q = $('q'), sort = $('sort'), unsolved = $('unsolved'), showTags = $('show-tags');
  var tagBox = $('tag-filter'), reset = $('reset');
  var bands = {}, tags = {};

  cards.forEach(function (c) {
    c._tags = JSON.parse(c.dataset.tags || '[]');
    c._text = (c.dataset.num + ' ' + c.dataset.title).toLowerCase();
    c._tagText = c._tags.join(' ').toLowerCase();
  });

  function pref(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  showTags.checked = pref('sakumon-show-tags') === '1';
  if (pref('sakumon-sort')) sort.value = pref('sakumon-sort');

  // タグ一覧（出現数の多い順）
  var count = {};
  cards.forEach(function (c) { c._tags.forEach(function (t) { count[t] = (count[t] || 0) + 1; }); });
  Object.keys(count).sort(function (a, b) { return count[b] - count[a] || a.localeCompare(b, 'ja'); }).forEach(function (t) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'tag'; b.dataset.tag = t;
    b.innerHTML = '';
    b.appendChild(document.createTextNode(t));
    var s = document.createElement('span'); s.className = 'count'; s.textContent = count[t];
    b.appendChild(s);
    if (count[t] < 2) b.classList.add('minor');
    tagBox.appendChild(b);
  });
  // 1 問だけのタグは折りたたむ
  var minor = tagBox.querySelectorAll('.tag.minor').length;
  if (minor) {
    var more = document.createElement('button');
    more.type = 'button'; more.className = 'tag-more';
    more.textContent = 'ほか ' + minor + ' 個のタグを表示';
    more.addEventListener('click', function () {
      var ex = tagBox.classList.toggle('expanded');
      more.textContent = ex ? '折りたたむ' : 'ほか ' + minor + ' 個のタグを表示';
      tagBox.appendChild(more);
    });
    tagBox.appendChild(more);
  }

  function update() {
    var words = q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    var bandOn = Object.keys(bands).length > 0, tagOn = Object.keys(tags).length > 0;
    var st = showTags.checked;
    document.body.classList.toggle('show-tags', st);
    tagBox.hidden = !st;
    var shown = 0;
    cards.forEach(function (c) {
      var text = st ? c._text + ' ' + c._tagText : c._text;
      var ok = words.every(function (w) { return text.indexOf(w) >= 0; })
        && (!bandOn || bands[c.dataset.band])
        && (!st || !tagOn || Object.keys(tags).every(function (t) { return c._tags.indexOf(t) >= 0; }))
        && (!unsolved.checked || !window.SakumonSolved.has(c.dataset.id));
      c.hidden = !ok;
      if (ok) shown++;
    });
    var key = sort.value;
    var sorted = cards.slice().sort(function (a, b) {
      var d = (+a.dataset.diff || 0) - (+b.dataset.diff || 0);
      if (key === 'diff-asc' && d) return d;
      if (key === 'diff-desc' && d) return -d;
      return a.dataset.num.localeCompare(b.dataset.num);
    });
    sorted.forEach(function (c) { list.appendChild(c); });
    document.querySelectorAll('.band-chip').forEach(function (b) { b.classList.toggle('on', !!bands[b.dataset.band]); });
    document.querySelectorAll('.tag[data-tag]').forEach(function (b) { b.classList.toggle('on', !!tags[b.dataset.tag]); });
    tagBox.querySelectorAll('.tag.minor').forEach(function (b) { b.style.display = tags[b.dataset.tag] ? 'inline-flex' : ''; });
    $('shown').textContent = shown;
    $('empty').hidden = shown > 0;
    reset.hidden = !(words.length || bandOn || (st && tagOn) || unsolved.checked);
    var n = window.SakumonSolved.count ? cards.filter(function (c) { return window.SakumonSolved.has(c.dataset.id); }).length : 0;
    $('solved-count').textContent = n;
    if ($('solved-bar')) $('solved-bar').style.width = (cards.length ? 100 * n / cards.length : 0) + '%';
  }

  q.addEventListener('input', update);
  sort.addEventListener('change', function () { pref('sakumon-sort', sort.value); update(); });
  unsolved.addEventListener('change', update);
  showTags.addEventListener('change', function () { pref('sakumon-show-tags', showTags.checked ? '1' : '0'); update(); });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.band-chip');
    if (b) { if (bands[b.dataset.band]) delete bands[b.dataset.band]; else bands[b.dataset.band] = 1; update(); return; }
    var t = e.target.closest('.tag[data-tag]');
    if (t) { if (tags[t.dataset.tag]) delete tags[t.dataset.tag]; else tags[t.dataset.tag] = 1; update(); }
  });
  reset.addEventListener('click', function () {
    q.value = ''; bands = {}; tags = {}; unsolved.checked = false; update();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && document.activeElement !== q && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
      e.preventDefault(); q.focus();
    }
  });
  window.SakumonSolved.onChange = update;
  update();
})();
