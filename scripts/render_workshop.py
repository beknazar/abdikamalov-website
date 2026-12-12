#!/usr/bin/env python3
"""Render the workshop and its self-contained offline ZIP from reviewed source data."""
import base64
import hashlib
import html
import io
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'scripts/workshop.json').read_text())
CERT = json.loads((ROOT / 'scripts/certificates.json').read_text())['entries'][0]
TOTAL = sum(len(s['entries']) for s in DATA['subjects'])
UI = {
    'en': {
        'name': 'Bakhtiyar Abdikamalov',
        'title': 'Computer workshop', 'library': 'Library', 'media': 'Interviews & media',
        'intro': 'Wolfram Mathematica notebooks for practical study in six areas of physics.',
        'eyebrow': 'General physics · practical study',
        'meta': '{n} notebooks · 6 subjects · Course materials in Karakalpak',
        'download_all': 'Download the complete workshop · ZIP',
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
        'step1': 'Download the complete workshop ZIP and extract the whole folder to a permanent location.',
        'step2': 'Inside the extracted folder, open wolfram/install.cmd once. This sets up the notebook opener for your Windows account.',
        'step3': 'Return to this page or open the extracted index.html. Confirm setup below, then select “Open in Mathematica”.',
        'local_copy': 'Direct opening uses the notebook in your extracted folder. If you move the folder, run install.cmd again.',
        'ready_check': 'I installed the Windows opener on this computer.',
        'setup_needed': 'Complete the Windows setup below before using direct opening. You can also download the .nb file.',
        'ready': 'Direct opening is enabled. Select a notebook’s “Open in Mathematica” link.',
        'instructions': 'Full setup instructions',
        'cert_heading': 'Registration certificate',
        'cert_issuer': 'Ministry of Justice, Republic of Uzbekistan',
        'cert_details': 'Document details and authors',
        'cert_text': 'Software registration certificate DGU 71479, issued by the Ministry of Justice of the Republic of Uzbekistan on 9 December 2026.',
        'cert_authors': 'Authors and rights holders: BAXTIYAR ABDIRAZAKOVICH ABDIKAMALOV and RAYGUL MURATBAEVNA XOJANAZAROVA.',
        'cert_open': 'View certificate', 'cert_alt': 'Registration certificate DGU 71479',
        'return': 'Return to the library', 'updated': 'Updated 12 December 2026',
        'subject_titles': ['Mechanics', 'Molecular physics', 'Electricity & magnetism', 'Optics', 'Atomic physics', 'Nuclear & particle physics'],
    },
    'ru': {
        'name': 'Бахтияр Абдикамалов',
        'title': 'Компьютерный практикум', 'library': 'Библиотека', 'media': 'Интервью и медиа',
        'intro': 'Учебные блокноты Wolfram Mathematica по шести разделам физики.',
        'eyebrow': 'Общая физика · практические занятия',
        'meta': '{n} блокнотов · 6 разделов · Материалы на каракалпакском языке',
        'download_all': 'Скачать практикум целиком · ZIP',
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
        'cert_issuer': 'Министерство юстиции Республики Узбекистан',
        'cert_details': 'Сведения о документе и авторах',
        'cert_text': 'Свидетельство о регистрации программы DGU 71479 выдано Министерством юстиции Республики Узбекистан 9 декабря 2026 года.',
        'cert_authors': 'Авторы и правообладатели: BAXTIYAR ABDIRAZAKOVICH ABDIKAMALOV и RAYGUL MURATBAEVNA XOJANAZAROVA.',
        'cert_open': 'Открыть свидетельство', 'cert_alt': 'Свидетельство о регистрации DGU 71479',
        'return': 'Вернуться в библиотеку', 'updated': 'Обновлено 12 декабря 2026 года',
        'subject_titles': ['Механика', 'Молекулярная физика', 'Электричество и магнетизм', 'Оптика', 'Атомная физика', 'Физика ядра и элементарных частиц'],
    },
}


def e(value):
    return html.escape(str(value), quote=True)


def version(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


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
    cert_pdf = rel + 'documents/dgu-71479.pdf' if offline else home + 'certificates/documents/dgu-71479.pdf'
    cert_preview = rel + 'documents/dgu-71479.webp' if offline else home + 'certificates/previews/dgu-71479.webp'
    readme = rel + ('README.md' if language == 'en' else 'README_RU.md')
    language_links = ''.join(f'<a href="{rel}{suffix}" lang="{code}" hreflang="{code}"' + (' aria-current="page"' if language == code else '') + f'>{label}</a>' for code, suffix, label in [('en', './', 'English'), ('ru', 'ru/', 'Русский')])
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
<title>{e(t['title'])} — {e(t['name'])}</title>
<meta name="description" content="{e(t['intro'])}">
<meta name="theme-color" content="#0e1218">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(t['title'])} — {e(t['name'])}">
<meta property="og:description" content="{e(t['meta'].format(n=TOTAL))}">
<meta property="og:image" content="https://abdikamalov.com/assets/img/abdikamalov-640.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%230e1218'/%3E%3Crect y='12' width='16' height='4' fill='%23a92227'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{base_css}">
<link rel="stylesheet" href="{rel}workshop.css?v={version('workshop/workshop.css')}">
<script id="workshop-ui" type="application/json">{ui_json}</script>
<script src="{rel}workshop.js?v={version('workshop/workshop.js')}" defer></script>
</head>
<body>
<a class="skip" href="#all">{e(t['skip'])}</a>
<header class="masthead"><div class="wrap masthead-inner">
 <div class="masthead-links"><nav class="site-nav" aria-label="{e(t['navigation'])}"><a href="{home}">{e(t['library'])}</a><a href="./" aria-current="page">{e(t['title'])}</a><a href="{home}media/{'ru/' if language == 'ru' else ''}">{e(t['media'])}</a></nav><nav class="language-switch" aria-label="{e(t['language'])}">{language_links}</nav></div>
</div></header>
<main class="wrap" id="workshop">
 <div class="work-hero">
 <div class="work-heading"><p class="eyebrow">{e(t['eyebrow'])}</p><h1>{e(t['title'])}</h1><p class="intro">{e(t['intro'])}</p><p class="work-authors">{e(DATA['authors_display'])}</p><p class="work-meta">{e(t['meta'].format(n=TOTAL))}</p></div>
 <section class="registration" id="certificate" aria-labelledby="registration-heading">
  <a class="registration-preview" href="{cert_pdf}" type="application/pdf"><img src="{cert_preview}" width="960" height="1358" alt="{e(t['cert_alt'])}" fetchpriority="high"></a>
  <div class="registration-copy"><p class="eyebrow">DGU 71479 · 09.12.2026</p><h2 id="registration-heading">{e(t['cert_heading'])}</h2><p class="registration-issuer">{e(t['cert_issuer'])}</p><a class="work-button registration-open" href="{cert_pdf}" type="application/pdf">{e(t['cert_open'])} · PDF <span aria-hidden="true">↗</span></a></div>
  <details class="registration-details"><summary>{e(t['cert_details'])}</summary><p>{e(t['cert_text'])}</p><p class="registration-original" lang="uz">{e(CERT['original_title'])}</p><p>{e(t['cert_authors'])}</p></details>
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
        'documents/dgu-71479.pdf': (ROOT / 'certificates/documents/dgu-71479.pdf').read_bytes(),
        'documents/dgu-71479.webp': (ROOT / 'certificates/previews/dgu-71479.webp').read_bytes(),
    }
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
            info = zipfile.ZipInfo('computer-workshop/' + name, date_time=(2026, 12, 12, 0, 0, 0))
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
