#!/usr/bin/env python3
"""Generate the static English, Russian and Karakalpak media archive pages.

Edit media.json and media.{en,ru,kaa}.json, then run this script manually.
The deployed website has no build step and each translation works without JS.
"""
import argparse
import html
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = 'https://abdikamalov.com/media/'
LANGUAGES = {'en': ('en', 'English'), 'ru': ('ru', 'Русский'), 'kaa': ('kaa-Cyrl', 'Қарақалпақша')}
CATEGORIES = ('film', 'interviews', 'reports', 'talks', 'family')
ENTRY_FIELDS = ('title', 'subtitle', 'description', 'type_label', 'credit', 'date_label')


def esc(value):
    return html.escape(str(value), quote=True)


def asset_url(relative_path, prefix=''):
    path = ROOT / 'media' / relative_path
    version = hashlib.sha256(path.read_bytes()).hexdigest()[:8]
    return f'{prefix}{esc(relative_path)}?v={version}'


def translated_entry(entry, translations, language):
    translated = dict(entry)
    translated['date'] = dict(entry['date'])
    if language != 'en':
        text = translations['entries'][entry['slug']]
        for field in ENTRY_FIELDS:
            assert isinstance(text.get(field), str) and text[field], f'{language}/{entry["slug"]}: missing {field}'
        translated.update({key: text[key] for key in ENTRY_FIELDS if key != 'date_label'})
        translated['date']['label'] = text['date_label']
        translated['title_lang'] = LANGUAGES[language][0]
        if entry.get('jump_label'):
            assert text.get('jump_label'), f'{language}/{entry["slug"]}: missing jump_label'
            translated['jump_label'] = text['jump_label']
        if entry.get('related'):
            assert text.get('related_label'), f'{language}/{entry["slug"]}: missing related_label'
            translated['related'] = {**entry['related'], 'label': text['related_label']}
    return translated


def render_entry(entry, ui, media_path):
    slug = entry['slug']
    assert re.fullmatch(r'[a-z0-9-]+', slug), slug
    assert entry['category'] in CATEGORIES
    date_value = entry['date'].get('value')
    tag = 'time' if date_value and len(date_value) > 4 else 'span'
    datetime = f' datetime="{esc(date_value)}"' if tag == 'time' else ''
    title_lang = f' lang="{esc(entry.get("title_lang", "kaa"))}"'
    featured = ' recording-featured' if entry.get('featured') else ''
    parts = [f'  <article class="recording{featured}" id="{slug}" data-category="{entry["category"]}" aria-labelledby="title-{slug}">',
             '   <div class="recording-body">']
    if entry.get('featured'):
        parts.append(f'    <p class="featured-label">{esc(ui["featured_label"])}</p>')
    parts += [f'    <p class="recording-meta"><span>{esc(entry["type_label"])}</span><{tag}{datetime}>{esc(entry["date"]["label"])}</{tag}></p>',
              f'    <h2 id="title-{slug}"><a href="#{slug}"{title_lang}>{esc(entry["title"])}</a></h2>']
    if entry.get('subtitle'):
        parts.append(f'    <p class="recording-subtitle">{esc(entry["subtitle"])}</p>')
    parts.append(f'    <p class="recording-description">{esc(entry["description"])}</p>')
    if entry.get('credit'):
        parts.append(f'    <p class="recording-credit">{esc(entry["credit"])}</p>')
    if entry.get('jump_seconds') is not None:
        seconds = entry['jump_seconds']
        assert 0 <= seconds < entry['duration_seconds']
        parts.append(f'    <button type="button" class="recording-jump" data-start="{seconds}" hidden>{esc(entry["jump_label"])}</button>')
    if entry.get('related'):
        related = entry['related']
        parts.append(f'    <a class="related" href="#{esc(related["slug"])}">{esc(related["label"])} <span aria-hidden="true">↗</span></a>')
    player_label = ui['video_player'].replace('{title}', entry['title'])
    parts += ['   </div>',
              f'   <div class="player" role="group" aria-label="{esc(player_label)}">',
              f'    <video controls playsinline preload="none" poster="{asset_url(entry["poster"], media_path)}" data-duration="{entry["duration_seconds"]}" controlslist="nodownload noplaybackrate noremoteplayback" disableremoteplayback disablepictureinpicture aria-label="{esc(entry["title"])}">',
              f'     <source src="{esc(entry["video_url"])}" type="video/mp4">',
              f'     <p>{esc(ui["video_fallback"])}</p>',
              '    </video>', '   </div>', '  </article>']
    return '\n'.join(parts)


def render_page(entries, translations, language):
    ui = translations['ui']
    lang_tag = LANGUAGES[language][0]
    media_path = '' if language == 'en' else '../'
    home_path = '../' if language == 'en' else '../../'
    route = '' if language == 'en' else language + '/'
    canonical = BASE_URL + route
    feature = next((entry for entry in entries if entry.get('featured')), entries[0])
    counts = Counter(entry['category'] for entry in entries)
    language_links = []
    alternate_links = []
    for code, (tag, label) in LANGUAGES.items():
        target = '' if code == 'en' else code + '/'
        current = ' aria-current="page"' if code == language else ''
        language_links.append(f'    <a href="{media_path}{target or "./"}" lang="{tag}" hreflang="{tag}"{current}>{label}</a>')
        alternate_links.append(f'<link rel="alternate" hreflang="{tag}" href="{BASE_URL}{target}">')
    alternate_links.append(f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}">')
    filters = []
    for category in ('all', *CATEGORIES):
        count = len(entries) if category == 'all' else counts[category]
        filters.append(f'   <button type="button" data-filter="{category}" aria-pressed="{str(category == "all").lower()}">{esc(ui["filter_" + category])} <span class="filter-count" aria-hidden="true">{count}</span></button>')
    archive_count = ui['recordings_count'].replace('{n}', str(len(entries)))
    rendered = '\n'.join(render_entry(translated_entry(entry, translations, language), ui, media_path) for entry in entries)
    font_subset = 'latin' if language == 'en' else 'cyrillic'
    # Escape '<' so translations cannot terminate this inert JSON element.
    ui_json = json.dumps(ui, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return f'''<!DOCTYPE html>
<html lang="{lang_tag}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(ui['site_title'])}</title>
<meta name="description" content="{esc(ui['meta_description'])}">
<meta name="theme-color" content="#0e1218">
<link rel="canonical" href="{canonical}">
{chr(10).join(alternate_links)}
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{esc(ui['site_title'])}">
<meta property="og:description" content="{esc(ui['meta_description'])}">
<meta property="og:image" content="{BASE_URL}{asset_url(feature['poster'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%230e1218'/%3E%3Crect y='12' width='16' height='4' fill='%23a92227'/%3E%3C/svg%3E">
<link rel="preload" as="font" type="font/woff2" crossorigin href="{home_path}assets/fonts/fira-sans/fira-sans-400-normal-{font_subset}.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="{home_path}assets/fonts/fira-sans-extra-condensed/fira-sans-extra-condensed-800-normal-{font_subset}.woff2">
<link rel="stylesheet" href="{asset_url('media.css', media_path)}">
<script id="media-ui" type="application/json">{ui_json}</script>
<script src="{asset_url('media.js', media_path)}" defer></script>
</head>
<body>
<a class="skip" href="#recordings">{esc(ui['skip'])}</a>
<header class="masthead">
 <div class="wrap masthead-inner">
  <a class="identity" href="{home_path}"><span>{esc(ui['person_name'])}</span><small>{esc(ui['person_role'])}</small></a>
  <div class="masthead-links">
   <nav class="site-nav" aria-label="{esc(ui['navigation'])}"><a href="{home_path}">{esc(ui['library'])}</a><a href="./" aria-current="page">{esc(ui['page_title'])}</a></nav>
   <nav class="language-switch" aria-label="{esc(ui['language'])}">
{chr(10).join(language_links)}
   </nav>
  </div>
 </div>
</header>
<main class="wrap" id="recordings">
 <div class="page-heading">
  <p class="eyebrow">{esc(ui['eyebrow'])}</p>
  <h1>{esc(ui['page_title'])}</h1>
  <p class="intro">{esc(ui['intro'])}</p>
 </div>
 <div class="archive-toolbar">
  <div class="filters" role="group" aria-label="{esc(ui['categories'])}" hidden>
{chr(10).join(filters)}
  </div>
  <p class="archive-count" id="archive-count" role="status">{esc(archive_count)}</p>
 </div>
 <p class="archive-order">{esc(ui['sort_note'])}</p>
 <div class="archive" id="archive">
{rendered}
 </div>
 <aside class="archive-note" aria-label="{esc(ui['archive_note_title'])}">
  <p>{esc(ui['archive_note'])}</p>
 </aside>
</main>
<footer class="footer">
 <div class="wrap footer-inner">
  <p>{esc(ui['person_name'])}<small>{esc(ui['footer_affiliation'])}</small></p>
  <a href="{home_path}">{esc(ui['return_library'])} <span aria-hidden="true">↗</span></a>
 </div>
</footer>
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=LANGUAGES, help='Regenerate one language only (default: all three).')
    args = parser.parse_args()
    inventory = json.loads((ROOT / 'scripts/media.json').read_text())
    entries = inventory['entries']
    assert len({entry['slug'] for entry in entries}) == len(entries), 'Duplicate media slug'
    assert sum(bool(entry.get('featured')) for entry in entries) == 1, 'Select exactly one featured recording'
    assert entries[0].get('featured'), 'Place the featured recording first in media.json'
    assert [entry['date']['value'] for entry in entries[1:]] == sorted((entry['date']['value'] for entry in entries[1:]), reverse=True), 'Order remaining recordings by date, newest first'
    english = json.loads((ROOT / 'scripts/media.en.json').read_text())
    pages = []
    for language in ([args.language] if args.language else LANGUAGES):
        translations = json.loads((ROOT / f'scripts/media.{language}.json').read_text())
        assert translations['ui'].keys() == english['ui'].keys(), f'{language}: UI translation keys differ'
        assert all(isinstance(value, str) and value for value in translations['ui'].values()), f'{language}: empty UI translation'
        for key, text in english['ui'].items():
            assert set(re.findall(r'\{\w+\}', text)) == set(re.findall(r'\{\w+\}', translations['ui'][key])), f'{language}/{key}: placeholders differ'
        if language != 'en':
            assert set(translations['entries']) == {entry['slug'] for entry in entries}, f'{language}: entry translation keys differ'
        folder = ROOT / 'media' / ('' if language == 'en' else language)
        pages.append((folder / 'index.html', render_page(entries, translations, language)))
    for path, page in pages:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page)
        print(f'Rendered {len(entries)} static recordings: {path.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
