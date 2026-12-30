#!/usr/bin/env python3
"""Check both static physics pages against their reviewed manifest.

Run from any directory: python3 scripts/check_physics_links.py
This checks local files and markup; it does not contact the release server.
"""
import hashlib
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.tree = {'tag': 'document', 'attrs': {}, 'children': []}
        self.stack = [self.tree]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = {'tag': tag, 'attrs': dict(attrs), 'children': []}
        self.stack[-1]['children'].append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index]['tag'] == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1]['children'].append(data)


def nodes(node):
    yield node
    for child in node['children']:
        if isinstance(child, dict):
            yield from nodes(child)


def visible_text(node):
    if node['tag'] in ('script', 'style'):
        return ''
    return ' '.join(child if isinstance(child, str) else visible_text(child)
                    for child in node['children'])


def normalize(text):
    return ' '.join(unicodedata.normalize('NFC', text).split())


def local_path(reference, page):
    url = urlsplit(reference)
    if url.scheme or url.netloc or not url.path:
        return None
    path = unquote(url.path)
    return ((ROOT / path.lstrip('/')) if path.startswith('/') else page.parent / path).resolve()


def main():
    manifest = json.loads((ROOT / 'scripts/physics.json').read_text())
    problems = []
    topics = [entry for subject in manifest['subjects'] for entry in subject['entries']]
    extras = [entry for entry in manifest['audit']['unlinked_files']
              if entry.get('title') and entry['format'] in ('pdf', 'pptx')]
    expected = {entry['file']: entry for entry in topics + extras}
    if len(expected) != len(topics) + len(extras):
        problems.append('Manifest contains duplicate document paths')
    view_counts = {'source': 0, 'converted': 0}
    for entry in expected.values():
        if not entry.get('exists', True):
            continue
        kind = 'source' if entry['format'] == 'pdf' else 'converted'
        view_counts[kind] += 1
        view_url = urlsplit(entry.get('view_url', ''))
        complete = (entry.get('view_kind') == kind
                    and view_url.scheme == 'https'
                    and unquote(view_url.path).lower().endswith('.pdf')
                    and entry.get('view_file', '').lower().endswith('.pdf')
                    and isinstance(entry.get('view_size'), int) and entry['view_size'] > 0
                    and re.fullmatch(r'[0-9a-f]{64}', entry.get('view_sha256', '')))
        if not complete:
            problems.append(f'Manifest has incomplete PDF viewing metadata: {entry["file"]}')
        elif kind == 'source' and (entry['view_sha256'] != entry['sha256']
                                   or entry['view_size'] != entry['size']):
            problems.append(f'Source PDF viewing metadata differs from the original: {entry["file"]}')
    certificate = manifest['certificate']
    pdf = ROOT / 'physics' / certificate['file']
    if not pdf.is_file() or hashlib.sha256(pdf.read_bytes()).hexdigest() != certificate['sha256']:
        problems.append('Local DGU.pdf is missing or differs from the reviewed certificate')
    workshop = json.loads((ROOT / 'scripts/workshop.json').read_text())
    if not workshop.get('published') or workshop.get('certificate_id') != 'dgu-72830':
        problems.append('The practicum must use its own registration DGU 72830')
    for relative in ('workshop/index.html', 'workshop/ru/index.html'):
        source = (ROOT / relative).read_text()
        if 'DGU 72830' not in source or 'DGU 71479' in source or 'dgu-71479.' in source:
            problems.append(f'{relative}: incorrect practicum registration')

    for relative in ('physics/index.html', 'physics/ru/index.html'):
        page = ROOT / relative
        if not page.is_file():
            problems.append(f'{relative}: page missing')
            continue
        source = page.read_text()
        tree = Page(source).tree
        elements = list(nodes(tree))
        text = normalize(visible_text(tree))
        if 'DGU 71479' not in text or 'DGU 72830' in source or 'dgu-72830.' in source:
            problems.append(f'{relative}: incorrect study guide registration')
        for field in ('title', 'authors', 'university', 'audience'):
            if normalize(manifest['source'][field]) not in text:
                problems.append(f'{relative}: original {field} changed or missing')
        rows = [node for node in elements if node['attrs'].get('data-file')]
        paths = [row['attrs']['data-file'] for row in rows]
        if len(paths) != len(set(paths)):
            problems.append(f'{relative}: duplicate document rows')
        for file in sorted(set(expected) ^ set(paths)):
            problems.append(f'{relative}: missing or unexpected document row: {file}')
        for row in rows:
            file = row['attrs']['data-file']
            if file not in expected:
                continue
            entry = expected[file]
            children = list(nodes(row))
            titles = [normalize(visible_text(node)) for node in children if node['tag'] == 'h3']
            if titles != [normalize(entry['title'])]:
                problems.append(f'{relative}: title changed for {file}')
            anchors = [node['attrs'] for node in children
                       if node['tag'] == 'a' and node['attrs'].get('href')]
            links = [attrs['href'] for attrs in anchors]
            if entry.get('exists', True):
                view_url = entry.get('view_url')
                allowed = [[view_url]]
                if entry['format'] == 'pptx':
                    allowed.append([view_url, entry['url']])
                if links not in allowed:
                    problems.append(f'{relative}: incorrect PDF view or original download link for {file}')
                if (not anchors or anchors[0].get('href') != view_url
                        or 'download' in anchors[0]
                        or anchors[0].get('type') != 'application/pdf'):
                    problems.append(f'{relative}: primary action must open the PDF without downloading: {file}')
            elif links:
                problems.append(f'{relative}: unavailable document has a live link: {file}')
            if row['attrs'].get('data-original-file') != entry.get('original_file', file):
                problems.append(f'{relative}: original path metadata changed for {file}')
            if row['attrs'].get('data-source-format') != entry['format'].upper():
                problems.append(f'{relative}: original format metadata changed for {file}')
        preview_found = False
        certificate_link = False
        for node in elements:
            attrs, tag = node['attrs'], node['tag']
            if tag == 'a' and attrs.get('href'):
                certificate_link |= local_path(attrs['href'], page) == pdf.resolve()
            resource = attrs.get('src') if tag in ('script', 'img') else None
            if tag == 'link' and 'stylesheet' in (attrs.get('rel') or '').split():
                resource = attrs.get('href')
            if resource:
                path = local_path(resource, page)
                if path is not None and (not path.is_relative_to(ROOT) or not path.is_file()):
                    problems.append(f'{relative}: local resource missing: {resource}')
                if tag == 'img' and path == (ROOT / 'physics/dgu-71479.webp').resolve():
                    preview_found = path.is_file()
            for attribute in ('href', 'src'):
                reference = attrs.get(attribute, '')
                if re.search(r'(?:einstein|newton)\.(?:jpg|jpeg|png|webp|svg)', reference, re.I):
                    problems.append(f'{relative}: removed portrait referenced: {reference}')
                if (re.search(r'(?:wolfram(?:nb|\+https?)?|mathematica):', reference, re.I)
                        or unquote(urlsplit(reference).path).lower().endswith('.nb')
                        or '/wolfram/' in reference.lower()):
                    problems.append(f'{relative}: notebook action remains: {reference}')
        if not preview_found or not certificate_link:
            problems.append(f'{relative}: local certificate link or preview missing')
        print(f'{relative}: {len(rows)} documents checked')
    if problems:
        print('\n'.join(problems))
        print(f'FAIL: {len(problems)} problem(s)')
        return 1
    print(f'PASS: {len(topics)} source topics and {len(extras)} supplementary documents; '
          f'{view_counts["source"]} source PDFs and {view_counts["converted"]} converted PDFs; '
          'viewing links, original metadata, certificate, assets, and workshop status verified')
    return 0


if __name__ == '__main__':
    sys.exit(main())
