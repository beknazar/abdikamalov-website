(function () {
  'use strict';
  var ui = JSON.parse(document.getElementById('physics-ui').textContent);
  var search = document.getElementById('physics-search');
  var input = document.getElementById('physics-query');
  var clear = document.getElementById('physics-clear');
  var results = document.getElementById('all');
  var empty = document.getElementById('physics-empty');
  var count = document.getElementById('physics-count');
  var menu = document.getElementById('physics-subject-menu');
  var sections = Array.prototype.slice.call(document.querySelectorAll('.physics-section'));
  var links = Array.prototype.slice.call(document.querySelectorAll('.physics-subject-links a'));
  var selected = 'all', timer;
  var map = { 'а':'a','ә':'a','б':'b','в':'v','г':'g','ғ':'g','д':'d','е':'e','ё':'yo','ж':'j','з':'z','и':'i','й':'y','к':'k','қ':'q','л':'l','м':'m','н':'n','ң':'n','о':'o','ө':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ү':'u','ў':'w','ф':'f','х':'x','ҳ':'h','ц':'c','ч':'ch','ш':'sh','щ':'sh','ъ':'','ы':'i','ь':'','э':'e','ю':'yu','я':'ya','ı':'i' };
  function fold(value) {
    value = value.toLowerCase().replace(/./g, function (ch) { return map[ch] === undefined ? ch : map[ch]; });
    if (value.normalize) value = value.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    return value.replace(/[’'`ʻʼ]/g, '').replace(/\s+/g, ' ').trim();
  }
  sections.forEach(function (section) {
    section.rows = Array.prototype.slice.call(section.querySelectorAll('.physics-document'));
    section.rows.forEach(function (row) {
      row.searchText = fold(row.querySelector('.physics-document-body').textContent + ' ' + row.getAttribute('data-file') + ' ' + row.getAttribute('data-format') + ' ' + section.getAttribute('data-search-title'));
    });
  });
  function render() {
    var terms = fold(input.value).split(' ').filter(Boolean), total = 0;
    sections.forEach(function (section) {
      var visible = 0;
      section.rows.forEach(function (row) {
        var match = terms.length ? terms.every(function (term) { return row.searchText.indexOf(term) !== -1; }) : selected === 'all' || selected === section.id;
        row.hidden = !match;
        if (match) visible++;
      });
      section.hidden = visible === 0;
      var sectionCount = section.querySelector('.physics-section-count');
      sectionCount.textContent = visible;
      sectionCount.setAttribute('aria-label', ui.count.replace('{n}', visible));
      total += visible;
    });
    count.textContent = ui.count.replace('{n}', total);
    empty.hidden = total !== 0;
    clear.hidden = !input.value;
    links.forEach(function (link) {
      if (!terms.length && link.hash === '#' + selected) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  }
  function focusResults() { results.focus({ preventScroll: true }); results.scrollIntoView({ block: 'start' }); }
  function select(id, scroll) {
    if (id !== 'all' && !sections.some(function (section) { return section.id === id; })) return;
    selected = id; input.value = ''; clearTimeout(timer); render();
    if (window.matchMedia('(max-width:760px)').matches) menu.open = false;
    if (scroll) focusResults();
  }
  links.forEach(function (link) {
    link.addEventListener('click', function (event) {
      event.preventDefault();
      try { history.pushState(null, '', link.hash); } catch (error) { location.hash = link.hash; }
      select(link.hash.slice(1), true);
    });
  });
  document.querySelectorAll('a[data-browse]').forEach(function (link) {
    link.addEventListener('click', function (event) {
      event.preventDefault();
      try { history.pushState(null, '', '#all'); } catch (error) {}
      select('all', true);
    });
  });
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(render, 100); });
  search.addEventListener('submit', function (event) { event.preventDefault(); clearTimeout(timer); render(); focusResults(); });
  clear.addEventListener('click', function () { input.value = ''; clearTimeout(timer); render(); input.focus(); });
  document.getElementById('physics-show-all').addEventListener('click', function () {
    try { history.pushState(null, '', '#all'); } catch (error) {}
    select('all', true);
  });
  window.addEventListener('popstate', function () { select(location.hash.slice(1) || 'all', false); });
  window.addEventListener('hashchange', function () { select(location.hash.slice(1) || 'all', false); });
  var mobile = window.matchMedia('(max-width:760px)');
  if (mobile.matches) menu.open = false;
  function resize(event) { menu.open = !event.matches; }
  if (mobile.addEventListener) mobile.addEventListener('change', resize);
  else if (mobile.addListener) mobile.addListener(resize);
  search.hidden = false;
  select(location.hash.slice(1) || 'all', false); render();
  document.querySelectorAll('.language-switch a').forEach(function (link) {
    var base = link.getAttribute('href');
    link.addEventListener('click', function () { link.setAttribute('href', base + location.hash); });
  });
})();
