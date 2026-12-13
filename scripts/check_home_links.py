#!/usr/bin/env python3
"""Audit a home-page HTML file against scripts/content.json.

Usage: python3 scripts/check_home_links.py <path/to/index.html>
Exit 0 when every expected href and every entry description is present and no
expected-path bug (files/sh/, trailing spaces) is reintroduced. Prints a report.
"""
import json, re, sys, html, os, unicodedata
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
content = json.load(open(os.path.join(root, 'scripts', 'content.json'), encoding='utf-8'))
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
src_nc = re.sub(r'<!--.*?-->', '', src, flags=re.S)

def norm_href(h):
    h = html.unescape(h.strip())
    h = re.sub(r'^https?://abdikamalov\.com/', '', h)
    return h
found = {norm_href(h) for h in re.findall(r'href\s*=\s*["\']([^"\']+)["\']', src_nc, flags=re.I)}
raw_hrefs = re.findall(r'href\s*=\s*["\']([^"\']+)["\']', src_nc, flags=re.I)

def text_of(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s)
    s = unicodedata.normalize('NFC', s)
    s = re.sub(r'[\s ]+', ' ', s)
    return s
page_text = text_of(src_nc)
page_text_loose = re.sub(r'[\s«»"“”’\'.,;:()\-–—]', '', page_text).lower()

expected, items = set(), []
for s in content['sections']:
    for it in s['items'] + [i for ss in s.get('subsections', []) for i in ss['items']]:
        items.append(it)
        for l in it['links']:
            expected.add(l['href'])
expected.add('mailto:' + content['person']['email'])
expected.add(content['person']['scholar'])

problems = []
missing_hrefs = sorted(expected - found)
for h in missing_hrefs: problems.append(f'MISSING HREF: {h}')
bad = [h for h in raw_hrefs if h != h.strip() or 'files/sh/' in h]
for h in bad: problems.append(f'BAD HREF (whitespace or files/sh/): {h!r}')
missing_desc = []
for it in items:
    key = re.sub(r'[\s«»"“”’\'.,;:()\-–—]', '', unicodedata.normalize('NFC', it['desc'])).lower()
    if key[:60] not in page_text_loose:
        missing_desc.append(it['desc'][:90])
for d in missing_desc: problems.append(f'MISSING ENTRY TEXT: {d}')
if content['counter']['img'] not in src_nc: problems.append('MISSING visitor counter badge img')
if content['person']['phone'] not in page_text: problems.append('MISSING phone number text')
# lost files must not look like normal links: require an attribute marking them (aria-disabled, data-missing, class contains missing)
for h in content['lost_files']:
    m = re.search(r'<a[^>]*href=["\'][^"\']*' + re.escape(h) + r'["\'][^>]*>', src_nc)
    if m and not re.search(r'(aria-disabled|data-missing|missing|unavailable)', m.group(0)):
        problems.append(f'LOST FILE LINKED AS LIVE: {h}')
for h in sorted(found - expected):
    if h in ('media/', 'certificates/', 'workshop/', 'physics/'): continue
    if h.startswith(('#', 'mailto:', 'tel:', 'data:', 'https://', 'http://', 'assets/', 'classic', 'new/', 'km/')): continue
    problems.append(f'EXTRA LOCAL HREF (not in content.json): {h}')
ext_js = re.findall(r'<script[^>]+src=["\'](https?:)?//', src_nc)
if ext_js: problems.append('EXTERNAL SCRIPT present')
print(f'file: {path}\nexpected hrefs: {len(expected)}  found hrefs: {len(found)}  entries: {len(items)}')
if problems:
    print('\n'.join(problems)); print(f'\nFAIL: {len(problems)} problem(s)'); sys.exit(1)
print('PASS: every expected href and entry text present; no path bugs; lost files marked; counter present')
