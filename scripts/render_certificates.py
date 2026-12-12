#!/usr/bin/env python3
"""Render the certificate archive from reviewed records. No runtime JavaScript."""
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'scripts/certificates.json').read_text())
UI = {
    'en': {
        'name': 'Bakhtiyar Abdikamalov', 'role': 'Professor of Physics',
        'title': 'Certificates & awards', 'library': 'Library', 'media': 'Interviews & media',
        'intro': 'Certificates, registrations, and awards documenting academic and educational work.',
        'eyebrow': 'Academic record', 'skip': 'Skip to certificates', 'navigation': 'Main navigation',
        'language': 'Language', 'count': 'Documents: {n}', 'original': 'Original title · Uzbek',
        'number': 'Certificate', 'registered': 'Registered', 'issuer': 'Issued by',
        'authors': 'Authors & rights holders', 'application': 'Application',
        'open': 'Open certificate', 'download': 'Download PDF', 'note': 'Original document · Uzbek · PDF · 2.7 MB',
        'preview': 'Original certificate. Select the image to open the full PDF.',
        'alt': 'Software registration certificate DGU 71479, issued on 9 December 2026',
        'return': 'Return to the library', 'updated': 'Updated 12 December 2026',
    },
    'ru': {
        'name': 'Бахтияр Абдикамалов', 'role': 'Профессор физики',
        'title': 'Сертификаты и награды', 'library': 'Библиотека', 'media': 'Интервью и медиа',
        'intro': 'Свидетельства, регистрации и награды, связанные с научной и преподавательской работой.',
        'eyebrow': 'Научная и преподавательская работа', 'skip': 'Перейти к свидетельствам',
        'navigation': 'Основная навигация', 'language': 'Язык', 'count': 'Документов: {n}',
        'original': 'Название в оригинале · узбекский', 'number': 'Свидетельство',
        'registered': 'Регистрация', 'issuer': 'Выдано', 'authors': 'Авторы и правообладатели',
        'application': 'Заявка', 'open': 'Открыть свидетельство', 'download': 'Скачать PDF',
        'note': 'Оригинал · узбекский язык · PDF · 2,7 МБ',
        'preview': 'Оригинал свидетельства. Нажмите на изображение, чтобы открыть полный PDF.',
        'alt': 'Свидетельство о регистрации программы DGU 71479 от 9 декабря 2026 года',
        'return': 'Вернуться в библиотеку', 'updated': 'Обновлено 12 декабря 2026 года',
    },
}


def escape(value):
    return html.escape(str(value), quote=True)


def version(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]


def render(language):
    t = UI[language]
    prefix = '../' if language == 'en' else '../../'
    archive = '' if language == 'en' else '../'
    url = 'https://abdikamalov.com/certificates/' + ('' if language == 'en' else 'ru/')
    title = escape(t['title'] + ' — ' + t['name'])
    alternate = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="https://abdikamalov.com/certificates/{suffix}">' for code, suffix in [('en', ''), ('ru', 'ru/'), ('x-default', '')])
    languages = ''.join(f'<a href="{archive}{suffix}" lang="{code}" hreflang="{code}"' + (' aria-current="page"' if code == language else '') + f'>{label}</a>' for code, suffix, label in [('en', './', 'English'), ('ru', 'ru/', 'Русский')])
    articles = []
    for entry in DATA['entries']:
        local = entry[language]
        pdf = archive + entry['document']
        authors = ''.join(f'<li>{escape(name)}</li>' for name in entry['authors'])
        facts = [
            (t['number'], escape(entry['number'])),
            (t['registered'], f'<time datetime="{entry["date"]}">{escape(local["date_label"])}</time>'),
            (t['issuer'], escape(local['issuer'])),
            (t['authors'], f'<ul lang="uz">{authors}</ul>'),
            (t['application'], f'{escape(entry["application"])}<br><time datetime="{entry["application_date"]}">{escape(local["application_date_label"])}</time>'),
        ]
        rows = ''.join(f'<div><dt>{escape(label)}</dt><dd>{value}</dd></div>' for label, value in facts)
        articles.append(f'''
<article class="certificate" id="{entry['id']}" aria-labelledby="title-{entry['id']}">
 <div class="certificate-copy">
  <p class="certificate-kind">{escape(local['type'])}</p>
  <h2 id="title-{entry['id']}">{escape(local['title'])}</h2>
  <p class="certificate-description">{escape(local['description'])}</p>
  <div class="original-title"><span>{escape(t['original'])}</span><p lang="{entry['original_language']}">{escape(entry['original_title'])}</p></div>
  <dl class="certificate-facts">{rows}</dl>
  <div class="certificate-actions"><a class="document-link" href="{pdf}" type="application/pdf">{escape(t['open'])} <span aria-hidden="true">&nbsp;↗</span></a><a class="document-download" href="{pdf}" download>{escape(t['download'])}</a></div>
  <p class="document-note">{escape(t['note'])}</p>
 </div>
 <figure class="certificate-preview"><a href="{pdf}" type="application/pdf"><img src="{archive}{entry['preview']}" width="{entry['preview_width']}" height="{entry['preview_height']}" alt="{escape(t['alt'])}" fetchpriority="high"></a><figcaption>{escape(t['preview'])}</figcaption></figure>
</article>''')
    links = ''.join(f'<a href="#{e["id"]}">{escape(e["number"])}</a>' for e in DATA['entries'])
    page = f'''<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(t['intro'])}">
<meta name="theme-color" content="#0e1218">
<link rel="canonical" href="{url}">
{alternate}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{escape(t['intro'])}">
<meta property="og:image" content="https://abdikamalov.com/certificates/previews/dgu-71479.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%230e1218'/%3E%3Crect y='12' width='16' height='4' fill='%23a92227'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}media/media.css?v={version('media/media.css')}">
<link rel="stylesheet" href="{archive}certificates.css?v={version('certificates/certificates.css')}">
</head>
<body>
<a class="skip" href="#certificates">{escape(t['skip'])}</a>
<header class="masthead"><div class="wrap masthead-inner">
 <a class="identity" href="{prefix}"><span>{escape(t['name'])}</span><small>{escape(t['role'])}</small></a>
 <div class="masthead-links"><nav class="site-nav" aria-label="{escape(t['navigation'])}"><a href="{prefix}">{escape(t['library'])}</a><a href="{prefix}media/{'ru/' if language == 'ru' else ''}">{escape(t['media'])}</a><a href="./" aria-current="page">{escape(t['title'])}</a></nav><nav class="language-switch" aria-label="{escape(t['language'])}">{languages}</nav></div>
</div></header>
<main class="wrap" id="certificates">
 <div class="certificate-heading"><p class="eyebrow">{escape(t['eyebrow'])}</p><h1>{escape(t['title'])}</h1><p class="intro">{escape(t['intro'])}</p></div>
 <div class="certificate-index"><p>{escape(t['count'].format(n=len(DATA['entries'])))}</p><nav aria-label="{escape(t['title'])}">{links}</nav></div>
{''.join(articles)}
 <footer class="certificate-footer"><a href="{prefix}">← {escape(t['return'])}</a><p>{escape(t['updated'])}</p></footer>
</main>
</body>
</html>
'''
    output = ROOT / 'certificates' / ('' if language == 'en' else language) / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page)
    print(output.relative_to(ROOT))


if __name__ == '__main__':
    for lang in UI:
        render(lang)
