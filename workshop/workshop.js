(function () {
  'use strict';
  var ui = JSON.parse(document.getElementById('workshop-ui').textContent);
  var search = document.getElementById('notebook-search');
  var input = document.getElementById('notebook-query');
  var clear = document.getElementById('clear-search');
  var results = document.getElementById('all');
  var empty = document.getElementById('work-empty');
  var count = document.getElementById('work-count');
  var menu = document.getElementById('subject-menu');
  var subjects = Array.prototype.slice.call(document.querySelectorAll('.work-subject'));
  var links = Array.prototype.slice.call(document.querySelectorAll('.subject-links a'));
  var selected = 'all';
  var timer;
  var map = { 'а':'a','ә':'a','б':'b','в':'v','г':'g','ғ':'g','д':'d','е':'e','ё':'yo','ж':'j','з':'z','и':'i','й':'y','к':'k','қ':'q','л':'l','м':'m','н':'n','ң':'n','о':'o','ө':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ү':'u','ў':'w','ф':'f','х':'x','ҳ':'h','ц':'c','ч':'ch','ш':'sh','щ':'sh','ъ':'','ы':'i','ь':'','э':'e','ю':'yu','я':'ya','ı':'i' };
  function fold(value) {
    value = value.toLowerCase().replace(/./g, function (ch) { return map[ch] === undefined ? ch : map[ch]; });
    if (value.normalize) value = value.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    return value.replace(/[’'`ʻʼ]/g, '').replace(/\s+/g, ' ').trim();
  }
  subjects.forEach(function (section) {
    section.rows = Array.prototype.slice.call(section.querySelectorAll('.notebook'));
    section.rows.forEach(function (row) { row.searchText = fold(row.textContent + ' ' + section.getAttribute('data-subject-title')); });
  });
  function render() {
    var query = fold(input.value), terms = query.split(' ').filter(Boolean), total = 0;
    subjects.forEach(function (section) {
      var shown = 0;
      section.rows.forEach(function (row) {
        var match = terms.length ? terms.every(function (term) { return row.searchText.indexOf(term) !== -1; }) : selected === 'all' || selected === section.id;
        row.hidden = !match;
        if (match) shown++;
      });
      section.hidden = shown === 0;
      var subjectCount = section.querySelector('.subject-total');
      subjectCount.textContent = shown;
      subjectCount.setAttribute('aria-label', ui.count.replace('{n}', shown));
      total += shown;
    });
    count.textContent = ui.count.replace('{n}', total);
    empty.hidden = total !== 0;
    clear.hidden = !input.value;
    links.forEach(function (link) {
      if (!query && link.hash === '#' + selected) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  }
  function focusResults() { results.focus({ preventScroll: true }); results.scrollIntoView({ block: 'start' }); }
  function setSubject(id, scroll) {
    if (id !== 'all' && !subjects.some(function (section) { return section.id === id; })) return;
    selected = id; input.value = ''; clearTimeout(timer); render();
    if (window.matchMedia('(max-width:700px)').matches) menu.open = false;
    if (scroll) focusResults();
  }
  links.forEach(function (link) {
    link.addEventListener('click', function (event) {
      event.preventDefault();
      try { history.pushState(null, '', link.hash); } catch (error) { location.hash = link.hash; }
      setSubject(link.hash.slice(1), true);
    });
  });
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(render, 100); });
  search.addEventListener('submit', function (event) { event.preventDefault(); clearTimeout(timer); render(); focusResults(); });
  clear.addEventListener('click', function () { input.value = ''; clearTimeout(timer); render(); input.focus(); });
  document.getElementById('show-all').addEventListener('click', function () {
    try { history.pushState(null, '', '#all'); } catch (error) {}
    setSubject('all', true);
  });
  window.addEventListener('popstate', function () { setSubject(location.hash.slice(1) || 'all', false); });
  window.addEventListener('hashchange', function () { setSubject(location.hash.slice(1) || 'all', false); });
  var media = window.matchMedia('(max-width:700px)');
  if (media.matches) menu.open = false;
  function resizeMenu(event) { menu.open = !event.matches; }
  if (media.addEventListener) media.addEventListener('change', resizeMenu);
  else if (media.addListener) media.addListener(resizeMenu);
  search.hidden = false;
  setSubject(location.hash.slice(1) || 'all', false);
  render();

  var help = document.getElementById('mathematica-help');
  var ready = document.getElementById('launcher-ready');
  var message = document.getElementById('launcher-message');
  document.getElementById('launcher-controls').hidden = false;
  try { ready.checked = localStorage.getItem('workshop-launcher-ready') === 'true'; } catch (error) {}
  ready.addEventListener('change', function () {
    try { localStorage.setItem('workshop-launcher-ready', String(ready.checked)); } catch (error) {}
    message.textContent = ready.checked ? ui.ready : '';
    message.hidden = !ready.checked;
  });
  document.querySelectorAll('.open-mathematica').forEach(function (link) {
    link.addEventListener('click', function (event) {
      if (ready.checked) return;
      event.preventDefault(); help.open = true;
      message.textContent = ui.setup_needed; message.hidden = false;
      help.scrollIntoView({ block: 'start' }); ready.focus({ preventScroll: true });
    });
  });
  document.querySelectorAll('a[href="#mathematica-help"]').forEach(function (link) {
    link.addEventListener('click', function () { help.open = true; });
  });
  if (location.hash === '#mathematica-help') help.open = true;
  document.querySelectorAll('.language-switch a').forEach(function (link) {
    var base = link.getAttribute('href');
    link.addEventListener('click', function () { link.setAttribute('href', base + location.hash); });
  });
})();
