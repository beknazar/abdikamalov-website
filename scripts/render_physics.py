#!/usr/bin/env python3
"""Build the physics study guide from the verified archive inventory."""
import hashlib
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'scripts/physics.json').read_text())
CERTIFICATE = json.loads((ROOT / 'scripts/certificates.json').read_text())['entries'][0]
RELEASE = 'https://github.com/beknazar/abdikamalov-website/releases/download/physics-2026-12-13/'
SUBJECT_NAMES = {
    'mexanika': ('Mechanics', 'Механика'),
    'mol': ('Molecular physics & thermodynamics', 'Молекулярная физика и термодинамика'),
    'elmagn': ('Electricity & magnetism', 'Электричество и магнетизм'),
    'optika': ('Optics', 'Оптика'),
    'atom': ('Atomic physics', 'Атомная физика'),
    'yadro': ('Nuclear & particle physics', 'Ядерная физика и физика элементарных частиц'),
    'gr': ('General relativity', 'Общая теория относительности'),
    'astro': ('Astronomy', 'Астрономия'),
    'tariyx': ('History of physics', 'История физики'),
    'krist': ('Crystallography', 'Кристаллография'),
    'qdf': ('Solid-state physics', 'Физика твёрдого тела'),
    'sm': ('Standard Model', 'Стандартная модель'),
    'mat': ('Physical materials science', 'Физическое материаловедение'),
}
UI = {
    'en': {
        'title': 'Physics study guide', 'library': 'Library', 'media': 'Interviews & media',
        'description': 'Physics lectures and teaching materials in Karakalpak, with PDF texts and PowerPoint presentations.',
        'navigation': 'Main navigation', 'language': 'Language', 'skip': 'Skip to study materials',
        'meta': '{subjects} subjects · PDF texts & PPTX presentations',
        'browse': 'Browse study materials', 'subjects': 'Subjects', 'all': 'All materials',
        'search': 'Find a topic', 'placeholder': 'Topic, keyword, or filename…',
        'search_hint': 'Search all subjects. Original topic titles remain in Karakalpak.',
        'count': 'Results: {n}', 'clear': 'Clear', 'empty': 'No materials match this search.',
        'reset': 'Show all materials', 'download': 'Download {format}', 'unavailable': '{format} unavailable',
        'missing_note': 'This file is absent from the supplied archive.',
        'additional': 'Additional material', 'additional_note': 'Further course material from the archive.',
        'certificate': 'Registration certificate', 'certificate_open': 'View certificate',
        'certificate_alt': 'Registration certificate DGU 71479, issued on 9 December 2026',
        'certificate_issuer': 'Ministry of Justice, Republic of Uzbekistan',
        'certificate_details': 'Document details and authors',
        'certificate_authors': 'Authors and rights holders',
        'certificate_application': 'Application DT 202612144 · 6 November 2026',
        'return': 'Return to the library', 'updated': 'Updated 13 December 2026',
    },
    'ru': {
        'title': 'Электронное пособие по физике', 'library': 'Библиотека', 'media': 'Интервью и медиа',
        'description': 'Лекции и учебные материалы по физике на каракалпакском языке: тексты PDF и презентации PowerPoint.',
        'navigation': 'Основная навигация', 'language': 'Язык', 'skip': 'Перейти к учебным материалам',
        'meta': '{subjects} разделов · Тексты PDF и презентации PPTX',
        'browse': 'Перейти к учебным материалам', 'subjects': 'Разделы', 'all': 'Все материалы',
        'search': 'Найти тему', 'placeholder': 'Тема, ключевое слово или имя файла…',
        'search_hint': 'Поиск по всем разделам. Названия тем сохранены на каракалпакском языке.',
        'count': 'Найдено: {n}', 'clear': 'Очистить', 'empty': 'По этому запросу материалы не найдены.',
        'reset': 'Показать все материалы', 'download': 'Скачать {format}', 'unavailable': '{format} недоступен',
        'missing_note': 'Этот файл отсутствует в переданном архиве.',
        'additional': 'Дополнительный материал', 'additional_note': 'Другой учебный материал из архива.',
        'certificate': 'Свидетельство о регистрации', 'certificate_open': 'Открыть свидетельство',
        'certificate_alt': 'Свидетельство о регистрации DGU 71479 от 9 декабря 2026 года',
        'certificate_issuer': 'Министерство юстиции Республики Узбекистан',
        'certificate_details': 'Сведения о документе и авторах',
        'certificate_authors': 'Авторы и правообладатели',
        'certificate_application': 'Заявка DT 202612144 · 6 ноября 2026 года',
        'return': 'Вернуться в библиотеку', 'updated': 'Обновлено 13 декабря 2026 года',
    },
}


def escape(value):
    return html.escape(str(value), quote=True)


def version(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


def file_url(entry):
    return entry.get('url') or RELEASE + quote(entry['file'].replace('/', '--'), safe='-._')


def size_label(size):
    if size is None:
        return ''
    if size >= 1_000_000:
        return f'{size / 1_000_000:.1f} MB'
    return f'{max(1, round(size / 1000))} KB'


def additional_entries():
    return [entry for entry in DATA.get('audit', {}).get('unlinked_files', [])
            if entry.get('format', '').lower() in ('pdf', 'pptx')
            and entry['file'] != DATA['certificate']['file']]


def render_entry(entry, section_id, position, t):
    fmt = entry['format'].upper()
    title = entry.get('title') or entry['file']
    description = entry.get('description', '')
    filename = entry['file']
    if entry.get('exists', True):
        label = t['download'].format(format=fmt)
        mime = 'application/pdf' if fmt == 'PDF' else 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
        action = f'<a class="physics-download" href="{escape(file_url(entry))}" type="{mime}" aria-label="{escape(label + ": " + filename)}">{escape(label)}</a><span class="physics-file-size">{escape(size_label(entry.get("size")))}</span>'
        missing = ''
    else:
        action = f'<span class="physics-unavailable" aria-disabled="true">{escape(t["unavailable"].format(format=fmt))}</span>'
        missing = f'<p class="physics-missing-note">{escape(t["missing_note"])}</p>'
    note = f'<p class="physics-section-translation" lang="kaa">{escape(description)}</p>' if description else ''
    original_file = entry.get('original_file', filename)
    return f'''<li class="physics-document" id="document-{escape(section_id)}-{position}" data-file="{escape(filename)}" data-original-file="{escape(original_file)}" data-format="{fmt}">
 <span class="physics-number" aria-hidden="true">{entry.get('number', position):02}</span>
 <div class="physics-document-body"><h3 lang="kaa">{escape(title)}</h3>{note}<p class="physics-file">{escape(filename)}</p>{missing}</div>
 <div class="physics-document-actions">{action}</div>
</li>'''


def render(language):
    t = UI[language]
    rel = '' if language == 'en' else '../'
    home = '../' if language == 'en' else '../../'
    language_index = 0 if language == 'en' else 1
    source = DATA['source']
    extras = additional_entries()
    total = sum(len(section['entries']) for section in DATA['subjects']) + len(extras)
    url = 'https://abdikamalov.com/physics/' + ('' if language == 'en' else 'ru/')
    certificate_url = rel + 'DGU.pdf'
    certificate_preview = rel + 'dgu-71479.webp'
    language_links = ''.join(f'<a href="{rel}{suffix}" lang="{code}" hreflang="{code}"' + (' aria-current="page"' if language == code else '') + f'>{label}</a>' for code, suffix, label in [('en', './', 'English'), ('ru', 'ru/', 'Русский')])
    subject_links = [f'<li><a href="#all" aria-current="true"><span>{escape(t["all"])}</span><small>{total}</small></a></li>']
    sections = []
    for subject in DATA['subjects']:
        subject_id = subject['id']
        names = SUBJECT_NAMES.get(subject_id, (subject['title'], subject['title']))
        translation = names[language_index]
        search_title = ' '.join([subject['title'], subject['heading'], *names])
        subject_links.append(f'<li><a href="#{escape(subject_id)}"><span lang="kaa">{escape(subject["title"])}</span><small>{len(subject["entries"])}</small></a></li>')
        entries = ''.join(render_entry(entry, subject_id, index, t) for index, entry in enumerate(subject['entries'], 1))
        sections.append(f'''<section class="physics-section" id="{escape(subject_id)}" aria-labelledby="heading-{escape(subject_id)}" data-search-title="{escape(search_title)}">
 <div class="physics-section-head"><div><h2 id="heading-{escape(subject_id)}" lang="kaa">{escape(subject['heading'])}</h2><p class="physics-section-translation">{escape(translation)}</p></div><span class="physics-section-count" aria-label="{escape(t['count'].format(n=len(subject['entries'])))}">{len(subject['entries'])}</span></div>
 <ol class="physics-documents">{entries}</ol>
</section>''')
    if extras:
        subject_links.append(f'<li><a href="#additional-documents"><span>{escape(t["additional"])}</span><small>{len(extras)}</small></a></li>')
        entries = ''.join(render_entry(entry, 'additional', index, t) for index, entry in enumerate(extras, 1))
        sections.append(f'''<section class="physics-section" id="additional-documents" aria-labelledby="heading-additional" data-search-title="{escape(t['additional'])}">
 <div class="physics-section-head"><div><h2 id="heading-additional">{escape(t['additional'])}</h2><p class="physics-section-translation">{escape(t['additional_note'])}</p></div><span class="physics-section-count" aria-label="{escape(t['count'].format(n=len(extras)))}">{len(extras)}</span></div>
 <ol class="physics-documents">{entries}</ol>
</section>''')
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="https://abdikamalov.com/physics/{suffix}">' for code, suffix in [('en', ''), ('ru', 'ru/'), ('x-default', '')])
    ui_json = json.dumps({'count': t['count']}, ensure_ascii=False).replace('<', '\\u003c')
    authors = ''.join(f'<li>{escape(author)}</li>' for author in CERTIFICATE['authors'])
    return f'''<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t['title'])} — Abdikamalov &amp; Xojanazarova</title>
<meta name="description" content="{escape(t['description'])}">
<meta name="theme-color" content="#0e1218">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(t['title'])}">
<meta property="og:description" content="{escape(t['description'])}">
<meta property="og:image" content="https://abdikamalov.com/physics/dgu-71479.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%230e1218'/%3E%3Crect y='12' width='16' height='4' fill='%23a92227'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{home}media/media.css?v={version('media/media.css')}">
<link rel="stylesheet" href="{rel}physics.css?v={version('physics/physics.css')}">
<script id="physics-ui" type="application/json">{ui_json}</script>
<script src="{rel}physics.js?v={version('physics/physics.js')}" defer></script>
</head>
<body>
<a class="skip" href="#all">{escape(t['skip'])}</a>
<header class="masthead physics-header"><div class="wrap masthead-inner"><div class="masthead-links"><nav class="site-nav" aria-label="{escape(t['navigation'])}"><a href="{home}">{escape(t['library'])}</a><a href="./" aria-current="page">{escape(t['title'])}</a><a href="{home}media/{'ru/' if language == 'ru' else ''}">{escape(t['media'])}</a></nav><nav class="language-switch" aria-label="{escape(t['language'])}">{language_links}</nav></div></div></header>
<main class="wrap" id="physics">
 <div class="physics-hero">
  <div class="physics-heading"><p class="physics-university" lang="kaa">{escape(source['university'])}</p><h1>{escape(t['title'])}</h1><p class="physics-original-title" lang="kaa">{escape(source['title'])}</p><p class="physics-authors">{escape(source['authors'])}</p><p class="physics-audience" lang="kaa">{escape(source['audience'])}</p><p class="physics-meta">{escape(t['meta'].format(subjects=len(DATA['subjects'])))}</p></div>
  <section class="physics-certificate" id="certificate" aria-labelledby="certificate-heading"><a class="certificate-preview" href="{certificate_url}" type="application/pdf"><img src="{certificate_preview}" width="960" height="1358" alt="{escape(t['certificate_alt'])}" fetchpriority="high"></a><div class="certificate-copy"><p class="eyebrow">DGU 71479 · <time datetime="2026-12-09">09.12.2026</time></p><h2 id="certificate-heading">{escape(t['certificate'])}</h2><p class="certificate-issuer">{escape(t['certificate_issuer'])}</p><a class="certificate-open" href="{certificate_url}" type="application/pdf">{escape(t['certificate_open'])} · PDF <span aria-hidden="true">↗</span></a></div><details class="certificate-details"><summary>{escape(t['certificate_details'])}</summary><p lang="uz">{escape(CERTIFICATE['original_title'])}</p><p>{escape(t['certificate_authors'])}</p><ul class="certificate-authors" lang="uz">{authors}</ul><p>{escape(t['certificate_application'])}</p></details></section>
  <div class="physics-actions"><a class="physics-button" href="#all" data-browse>{escape(t['browse'])} <span aria-hidden="true">↓</span></a></div>
 </div>
 <div class="physics-layout"><details class="physics-subject-menu" id="physics-subject-menu" open><summary>{escape(t['subjects'])}</summary><h2 class="physics-subject-heading">{escape(t['subjects'])}</h2><nav aria-label="{escape(t['subjects'])}"><ul class="physics-subject-links">{''.join(subject_links)}</ul></nav></details>
  <div class="physics-content"><form class="physics-search" id="physics-search" role="search" hidden><div class="physics-search-top"><label for="physics-query">{escape(t['search'])}</label><p class="physics-count" id="physics-count" role="status">{escape(t['count'].format(n=total))}</p></div><div class="physics-search-row"><input type="search" id="physics-query" name="q" placeholder="{escape(t['placeholder'])}" autocomplete="off" spellcheck="false" enterkeyhint="search" aria-describedby="physics-search-hint"><button class="physics-clear" type="button" id="physics-clear" hidden>{escape(t['clear'])}</button></div><p class="physics-search-hint" id="physics-search-hint">{escape(t['search_hint'])}</p></form>
   <div class="physics-results" id="all" tabindex="-1"><div class="physics-empty" id="physics-empty" hidden><p>{escape(t['empty'])}</p><button class="physics-clear" type="button" id="physics-show-all">{escape(t['reset'])}</button></div>{''.join(sections)}</div>
  </div>
 </div>
 <footer class="physics-footer"><a href="{home}">← {escape(t['return'])}</a><p>{escape(t['updated'])}</p></footer>
</main>
</body>
</html>
'''


if __name__ == '__main__':
    for lang in UI:
        path = ROOT / 'physics' / ('' if lang == 'en' else lang) / 'index.html'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(lang))
        print(path.relative_to(ROOT))
