#!/usr/bin/env python3
"""Render the workshop and its self-contained offline ZIP from reviewed source data."""
import base64
import hashlib
import html
import io
import json
import re
import zipfile
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'scripts/workshop.json').read_text())
CERTIFICATES = json.loads((ROOT / 'scripts/certificates.json').read_text())['entries']
CERT = next(item for item in CERTIFICATES if item['id'] == DATA['certificate_id'])
UPDATED = date.fromisoformat(DATA['updated'])
TOTAL = sum(len(s['entries']) for s in DATA['subjects'])
UI = {
    'en': {
        'title': 'Physics practicum', 'library': 'Library', 'media': 'Interviews & media', 'short_media': 'Media',
        'intro': 'Wolfram Mathematica notebooks for practical study in six areas of physics.',
        'meta': '{n} Mathematica notebooks in Karakalpak across 6 subjects',
        'download_all': 'Download all notebooks · ZIP',
        'browse': 'Browse notebooks', 'skip': 'Skip to notebooks',
        'navigation': 'Main navigation', 'language': 'Language', 'subjects': 'Subjects',
        'all': 'All notebooks', 'count': 'Notebooks: {n}', 'search': 'Find a notebook',
        'placeholder': 'Topic, keyword, or filename…', 'search_hint': 'Search all six subjects. Topic descriptions keep the authors’ original wording.',
        'clear': 'Clear', 'empty': 'No notebooks match this search.', 'show_all': 'Show all notebooks',
        'download': 'Download .nb', 'open': 'Open in Mathematica',
        'help': 'How to open notebooks in Mathematica', 'standard_title': 'Download and open',
        'standard': 'Download a .nb file and open it in Wolfram Mathematica. Mathematica must be installed on your computer.',
        'standard_more': 'On Windows, macOS, or Linux, use File → Open in Mathematica if the file does not open automatically.',
        'windows_title': 'Windows: open directly from this page',
        'step1': 'Download the complete practicum ZIP and extract the whole folder to a permanent location.',
        'step2': 'Inside the extracted folder, open wolfram/install.cmd once. This sets up the notebook opener for your Windows account.',
        'step3': 'Return to this page or open the extracted index.html. Confirm setup below, then select “Open in Mathematica”.',
        'local_copy': 'Direct opening uses the notebook in your extracted folder. If you move the folder, run install.cmd again.',
        'ready_check': 'I installed the Windows opener on this computer.',
        'setup_needed': 'Complete the Windows setup below before using direct opening. You can also download the .nb file.',
        'ready': 'Direct opening is enabled. Select a notebook’s “Open in Mathematica” link.',
        'instructions': 'Full setup instructions',
        'cert_heading': 'Registration certificate',
        'cert_details': 'Document details and authors',
        'cert_authors': 'Authors', 'cert_rights': 'Rights holders', 'cert_application': 'Application',
        'cert_open': 'Open PDF',
        'return': 'Return to the library', 'updated': 'Updated 30 December 2026',
        'subject_titles': ['Mechanics', 'Molecular physics', 'Electricity & magnetism', 'Optics', 'Atomic physics', 'Nuclear & particle physics'],
    },
    'ru': {
        'title': 'Компьютерный практикум', 'library': 'Библиотека', 'media': 'Интервью и медиа', 'short_media': 'Медиа',
        'intro': 'Учебные блокноты Wolfram Mathematica по шести разделам физики.',
        'meta': '{n} блокнотов Mathematica по 6 разделам физики на каракалпакском языке',
        'download_all': 'Скачать практикум · ZIP',
        'browse': 'К темам практикума', 'skip': 'Перейти к блокнотам',
        'navigation': 'Основная навигация', 'language': 'Язык', 'subjects': 'Разделы',
        'all': 'Все блокноты', 'count': 'Блокнотов: {n}', 'search': 'Найти блокнот',
        'placeholder': 'Тема, ключевое слово или имя файла…',
        'search_hint': 'Поиск по всем шести разделам. Названия и описания тем сохранены в авторской редакции.',
        'clear': 'Очистить', 'empty': 'По этому запросу блокноты не найдены.', 'show_all': 'Показать все блокноты',
        'download': 'Скачать .nb', 'open': 'Открыть в Mathematica',
        'help': 'Как открыть блокноты в Mathematica', 'standard_title': 'Скачать и открыть',
        'standard': 'Скачайте файл .nb и откройте его в Wolfram Mathematica. На компьютере должна быть установлена Mathematica.',
        'standard_more': 'В Windows, macOS и Linux можно выбрать File → Open в Mathematica, если файл не открывается автоматически.',
        'windows_title': 'Windows: открытие прямо с этой страницы',
        'step1': 'Скачайте ZIP со всем практикумом и распакуйте всю папку в постоянное место на компьютере.',
        'step2': 'В распакованной папке один раз откройте wolfram/install.cmd. Он настроит запуск блокнотов для вашей учётной записи Windows.',
        'step3': 'Вернитесь на эту страницу или откройте распакованный index.html. Подтвердите настройку ниже и нажмите «Открыть в Mathematica».',
        'local_copy': 'Кнопка открывает блокнот из распакованной папки. Если вы переместите папку, снова запустите install.cmd.',
        'ready_check': 'Я установил средство запуска для Windows на этом компьютере.',
        'setup_needed': 'Для прямого открытия сначала выполните настройку Windows ниже. Также можно скачать файл .nb.',
        'ready': 'Прямое открытие включено. Выберите «Открыть в Mathematica» рядом с нужной темой.',
        'instructions': 'Подробная инструкция',
        'cert_heading': 'Свидетельство о регистрации',
        'cert_details': 'Сведения о документе и авторах',
        'cert_authors': 'Авторы', 'cert_rights': 'Правообладатели', 'cert_application': 'Заявка',
        'cert_open': 'Открыть PDF',
        'return': 'Вернуться в библиотеку', 'updated': 'Обновлено 30 декабря 2026 года',
        'subject_titles': ['Механика', 'Молекулярная физика', 'Электричество и магнетизм', 'Оптика', 'Атомная физика', 'Физика ядра и элементарных частиц'],
    },
}


def e(value):
    return html.escape(str(value), quote=True)


def version(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


def display_date(iso):
    return date.fromisoformat(iso).strftime('%d.%m.%Y')


def render(language, offline=False):
    t = UI[language]
    if not offline and not DATA.get('published', False):
        home = '../' if language == 'en' else '../../'
        return f'''<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={home}">
<link rel="canonical" href="https://abdikamalov.com/">
<title>{e(t['library'])}</title>
</head>
<body><p><a href="{home}">{e(t['return'])}</a></p></body>
</html>
'''
    rel = '' if language == 'en' else '../'
    home = ('../' if language == 'en' else '../../') if not offline else 'https://abdikamalov.com/'
    base_css = (rel + 'assets/base.css') if offline else home + 'media/media.css?v=' + version('media/media.css')
    url = 'https://abdikamalov.com/workshop/' + ('' if language == 'en' else 'ru/')
    zip_url = ('https://abdikamalov.com/workshop/' if offline else rel) + 'downloads/computer-workshop.zip'
    cert_base = rel + 'documents/' if offline else home + 'certificates/'
    cert_pdf = cert_base + (Path(CERT['document']).name if offline else CERT['document'])
    cert_preview = cert_base + (Path(CERT['preview']).name if offline else CERT['preview'])
    authors = ', '.join(f'<span>{e(name)}</span>' for name in DATA['authors'])
    cert_authors = ''.join(f'<li>{e(name)}</li>' for name in CERT['authors'])
    holders = ''.join(f'<li>{e(name)}</li>' for name in CERT['rights_holders'])
    readme = rel + ('README.md' if language == 'en' else 'README_RU.md')
    index_page = 'index.html' if offline else './'
    language_links = ''
    for code, suffix, label in [('en', '', 'English'), ('ru', 'ru/', 'Русский')]:
        link = rel + suffix + ('index.html' if offline else '') or './'
        current = ' aria-current="page"' if language == code else ''
        language_links += f'<a href="{link}" lang="{code}" hreflang="{code}"{current}>{label}</a>'
    subject_links = [f'<li><a href="#all" aria-current="true"><span>{e(t["all"])}</span><small>{TOTAL}</small></a></li>']
    sections = []
    for index, subject in enumerate(DATA['subjects']):
        title = t['subject_titles'][index]
        subject_links.append(f'<li><a href="#{subject["id"]}"><span>{e(title)}</span><small>{len(subject["entries"])}</small></a></li>')
        rows = []
        for entry in subject['entries']:
            file = quote(entry['file'], safe='/')
            filename = Path(entry['file']).name
            download_url = rel + file
            if offline:
                encoded = base64.b64encode((ROOT / 'workshop' / entry['file']).read_bytes()).decode('ascii')
                download_url = 'data:application/vnd.wolfram.mathematica;base64,' + encoded
            rows.append(f'''<li class="notebook" id="nb-{e(Path(filename).stem)}">
 <span class="notebook-number" aria-hidden="true">{entry['number']:02}</span>
 <div><h3 lang="kaa">{e(entry['title'])}</h3><p class="notebook-description" lang="kaa">{e(entry['description'])}</p>
 <div class="notebook-actions"><a class="notebook-download" href="{download_url}" download="{e(filename)}" type="application/vnd.wolfram.mathematica" aria-label="{e(t['download'] + ': ' + filename)}">{e(t['download'])}<small>{round(entry['size'] / 1024)} KB</small></a><a class="open-mathematica" href="wolframnb:{file}" aria-label="{e(t['open'] + ': ' + filename)}">{e(t['open'])} <span aria-hidden="true">&nbsp;↗</span></a><span class="notebook-file">{e(filename)}</span></div></div>
</li>''')
        sections.append(f'''<section class="work-subject" id="{subject['id']}" aria-labelledby="heading-{subject['id']}" data-subject-title="{e(title + ' ' + subject['title'])}"><div class="subject-title"><h2 id="heading-{subject['id']}">{e(title)}</h2><span class="subject-total" aria-label="{e(t['count'].format(n=len(subject['entries'])))}">{len(subject['entries'])}</span></div><ol class="notebooks">{''.join(rows)}</ol></section>''')
    ui_json = json.dumps({key: t[key] for key in ['count', 'setup_needed', 'ready']}, ensure_ascii=False).replace('<', '\\u003c')
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="https://abdikamalov.com/workshop/{suffix}">' for code, suffix in [('en', ''), ('ru', 'ru/'), ('x-default', '')])
    return f'''<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(DATA['title'])} — {e(CERT[language]['title'])}</title>
<meta name="description" content="{e(t['intro'])}">
<meta name="theme-color" content="#0e1218">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(DATA['title'])}">
<meta property="og:description" content="{e(t['meta'].format(n=TOTAL))}">
<meta property="og:image" content="https://abdikamalov.com/certificates/{e(CERT['preview'])}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%230e1218'/%3E%3Crect y='12' width='16' height='4' fill='%23a92227'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{base_css}">
<link rel="stylesheet" href="{rel}workshop.css?v={version('workshop/workshop.css')}">
<script id="workshop-ui" type="application/json">{ui_json}</script>
<script src="{rel}workshop.js?v={version('workshop/workshop.js')}" defer></script>
</head>
<body>
<a class="skip" href="#all">{e(t['skip'])}</a>
<header class="masthead"><div class="wrap masthead-inner">
 <div class="masthead-links"><nav class="site-nav" aria-label="{e(t['navigation'])}"><a href="{home}">{e(t['library'])}</a><a href="{index_page}" aria-current="page">{e(t['title'])}</a><a href="{home}media/{'ru/' if language == 'ru' else ''}"><span class="full-label">{e(t['media'])}</span><span class="short-label">{e(t['short_media'])}</span></a></nav><nav class="language-switch" aria-label="{e(t['language'])}">{language_links}</nav></div>
</div></header>
<main class="wrap" id="workshop">
 <div class="work-hero">
 <div class="work-heading">
  <p class="eyebrow">{e(CERT[language]['title'])}</p>
  <h1 lang="kaa-Cyrl">{e(DATA['title'])}</h1>
  <p class="work-authors">{authors}</p>
  <p class="work-meta">{e(t['meta'].format(n=TOTAL))}</p>
 </div>
 <section class="registration" id="certificate" aria-labelledby="registration-heading">
  <a class="registration-preview" href="{cert_pdf}" type="application/pdf"><img src="{cert_preview}" width="{CERT['preview_width']}" height="{CERT['preview_height']}" alt="{e(t['cert_heading'])} {e(CERT['number'])}" fetchpriority="high"></a>
  <div class="registration-copy">
   <p class="eyebrow">{e(CERT['number'])} · <time datetime="{CERT['date']}">{display_date(CERT['date'])}</time></p>
   <h2 id="registration-heading">{e(t['cert_heading'])}</h2>
   <p class="registration-issuer">{e(CERT[language]['issuer'])}</p>
   <a class="work-button registration-open" href="{cert_pdf}" type="application/pdf" aria-label="{e(t['cert_open'])} · {e(CERT['number'])}">{e(t['cert_open'])} <span aria-hidden="true">↗</span></a>
  </div>
  <details class="registration-details"><summary>{e(t['cert_details'])}</summary>
   <p class="registration-original" lang="uz">{e(CERT['original_title'])}</p>
   <p>{e(t['cert_authors'])}</p><ul lang="uz">{cert_authors}</ul>
   <p>{e(t['cert_rights'])}</p><ul lang="uz">{holders}</ul>
   <p>{e(t['cert_application'])} {e(CERT['application'])} · <time datetime="{CERT['application_date']}">{display_date(CERT['application_date'])}</time></p>
  </details>
 </section>
 <div class="work-actions"><a class="work-button" href="{zip_url}" download>{e(t['download_all'])} <span aria-hidden="true">↓</span></a><a class="work-text-link" href="#all">{e(t['browse'])}</a></div>
 </div>
 <details class="opening-guide" id="mathematica-help"><summary>{e(t['help'])}</summary><div class="opening-content"><div><h2>{e(t['standard_title'])}</h2><p>{e(t['standard'])}</p><p>{e(t['standard_more'])}</p><p><a href="{readme}">{e(t['instructions'])}</a></p></div><div><h2>{e(t['windows_title'])}</h2><p id="launcher-message" class="launcher-message" role="status" hidden></p><ol><li>{e(t['step1'])}</li><li>{e(t['step2'])}</li><li>{e(t['step3'])}</li></ol><div id="launcher-controls" hidden><label class="launcher-check"><input type="checkbox" id="launcher-ready"><span>{e(t['ready_check'])}</span></label></div><p class="opening-note">{e(t['local_copy'])}</p></div></div></details>
 <div class="work-layout">
  <details class="subjects" id="subject-menu" open><summary>{e(t['subjects'])}</summary><h2 class="subjects-heading" id="subjects-heading">{e(t['subjects'])}</h2><nav aria-label="{e(t['subjects'])}"><ul class="subject-links">{''.join(subject_links)}</ul></nav></details>
  <div class="work-content"><form class="work-search" id="notebook-search" role="search" hidden><div class="search-top"><label for="notebook-query">{e(t['search'])}</label><p class="work-count" id="work-count" role="status">{e(t['count'].format(n=TOTAL))}</p></div><div class="work-search-row"><input id="notebook-query" type="search" name="q" placeholder="{e(t['placeholder'])}" aria-describedby="work-search-hint" autocomplete="off" spellcheck="false" enterkeyhint="search"><button type="button" class="work-clear" id="clear-search" hidden>{e(t['clear'])}</button></div><p class="work-search-hint" id="work-search-hint">{e(t['search_hint'])}</p></form>
  <div class="work-results" id="all" tabindex="-1"><div class="work-empty" id="work-empty" hidden><p>{e(t['empty'])}</p><button class="work-clear" type="button" id="show-all">{e(t['show_all'])}</button></div>{''.join(sections)}</div></div>
 </div>
 <footer class="work-footer"><a href="{home}">← {e(t['return'])}</a><p>{e(t['updated'])}</p></footer>
</main>
</body>
</html>
'''


def validate_source():
    pdf = ROOT / 'certificates' / CERT['document']
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == CERT['sha256'], pdf
    assert len(DATA['authors']) == len(CERT['authors']) == 6
    for short, full in zip(DATA['authors'], CERT['authors']):
        surname, first, patronymic, *_ = full.split()
        assert short == f'{surname} {first[0]}. {patronymic[0]}.', short
    files = []
    for subject in DATA['subjects']:
        for entry in subject['entries']:
            path = ROOT / 'workshop' / entry['file']
            data = path.read_bytes()
            assert len(data) == entry['size'], path
            assert hashlib.sha256(data).hexdigest() == entry['sha256'], path
            files.append(entry['file'])
    actual = {p.relative_to(ROOT / 'workshop').as_posix() for p in (ROOT / 'workshop').rglob('*.nb')}
    assert len(files) == len(set(files)) == 105 and set(files) == actual


def build_bundle():
    dest = ROOT / 'workshop/downloads/computer-workshop.zip'
    dest.parent.mkdir(exist_ok=True)
    buffer = io.BytesIO()
    base_css = (ROOT / 'media/media.css').read_text()
    items = {
        'index.html': render('en', offline=True).encode(),
        'ru/index.html': render('ru', offline=True).encode(),
        'assets/base.css': base_css.encode(),
    }
    for key in ('document', 'preview'):
        path = ROOT / 'certificates' / CERT[key]
        items['documents/' + path.name] = path.read_bytes()
    for subject in DATA['subjects']:
        for entry in subject['entries']:
            items[entry['file']] = (ROOT / 'workshop' / entry['file']).read_bytes()
    for name in ['workshop.css', 'workshop.js', 'README.md', 'README_RU.md']:
        items[name] = (ROOT / 'workshop' / name).read_bytes()
    for path in (ROOT / 'workshop/wolfram').iterdir():
        if path.is_file():
            items['wolfram/' + path.name] = path.read_bytes()
    for font in re.findall(r'url\(\.\./(assets/fonts/[^)]+)\)', base_css):
        items[font] = (ROOT / font).read_bytes()
    with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(items.items()):
            info = zipfile.ZipInfo('computer-workshop/' + name, date_time=(UPDATED.year, UPDATED.month, UPDATED.day, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    dest.write_bytes(buffer.getvalue())
    print(f'{dest.relative_to(ROOT)}: {len(items)} files, {dest.stat().st_size:,} bytes')


if __name__ == '__main__':
    validate_source()
    for lang in UI:
        path = ROOT / 'workshop' / ('' if lang == 'en' else lang) / 'index.html'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(lang))
        print(path.relative_to(ROOT))
    build_bundle()
