#!/usr/bin/env python3
"""Render the semantic catalogue fragment from scripts/content.json.
Usage: python3 scripts/render_catalog.py [lang] > dev/catalog-fragment.html   (lang = kaa|ru|en, default kaa)
The fragment is the content skeleton every home-page build must embed verbatim (text + hrefs);
wrappers, classes and attributes may be added, text and hrefs may not change."""
import json, sys, os, html
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = json.load(open(os.path.join(root, 'scripts', 'content.json'), encoding='utf-8'))
i18n = json.load(open(os.path.join(root, 'scripts', 'i18n.json'), encoding='utf-8'))
lang = sys.argv[1] if len(sys.argv) > 1 else 'kaa'
T = i18n[lang]
FMT = {'pdf': 'PDF', 'djvu': 'DjVu', 'html': 'HTML'}
MIME = {'pdf': 'application/pdf', 'djvu': 'image/vnd.djvu', 'html': 'text/html'}
e = html.escape
out = []
def entry(it, n):
    fmts = ' '.join(sorted({l['format'] for l in it['links']}))
    out.append(f'  <li class="entry" id="e{n}" data-formats="{fmts}" data-lang="{it["lang"]}">')
    out.append(f'   <p class="entry-desc" lang="{it["lang"]}">{e(it["desc"])}</p>')
    if 'note' in it:
        out.append(f'   <p class="entry-note" data-i18n="note.beruni-kanon">{e(T["note.beruni-kanon"])}</p>')
    out.append('   <ul class="entry-links">')
    for l in it['links']:
        f = l['format']; label = FMT.get(f, f)
        if l.get('missing'):
            out.append(f'    <li><a class="fmt fmt-{f} is-missing" href="{e(l["href"])}" data-missing aria-disabled="true" tabindex="-1" title="{e(T["missing.title"])}">{label} <span class="missing-label" data-i18n="missing.label">{e(T["missing.label"])}</span></a></li>')
        else:
            typ = f' type="{MIME[f]}"' if f in MIME else ''
            out.append(f'    <li><a class="fmt fmt-{f}" href="{e(l["href"])}"{typ}>{label}</a></li>')
    out.append('   </ul>')
    out.append('  </li>')
n = 0
for s in c['sections']:
    out.append(f'<section class="cat" id="{s["id"]}" aria-labelledby="h-{s["id"]}">')
    out.append(f' <h2 id="h-{s["id"]}" data-i18n="sec.{s["id"]}">{e(T["sec." + s["id"]])}</h2>')
    out.append(' <ol class="cat-list">')
    for it in s['items']:
        n += 1; entry(it, n)
    out.append(' </ol>')
    for ss in s.get('subsections', []):
        key = f'sub.{s["id"]}-{ss["title"]["en"]}'
        out.append(f' <h3 id="h-{s["id"]}-{ss["title"]["en"]}" data-i18n="{key}">{e(T[key])}</h3>')
        out.append(' <ol class="cat-list">')
        for it in ss['items']:
            n += 1; entry(it, n)
        out.append(' </ol>')
    out.append('</section>')
sys.stdout.write('\n'.join(out) + '\n')
sys.stderr.write(f'{n} entries, {len(c["sections"])} sections\n')
