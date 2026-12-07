#!/usr/bin/env python3
"""Refresh static media entries from the reviewed media.json inventory.

Run manually after editing the inventory. The deployed site needs no build step.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def esc(value):
    return html.escape(str(value), quote=True)


def render(entry):
    slug = entry['slug']
    assert re.fullmatch(r'[a-z0-9-]+', slug), slug
    assert entry['category'] in {'interviews', 'reports', 'talks', 'family'}
    date = entry['date']
    date_value = date.get('value')
    tag = 'time' if date_value and len(date_value) > 4 else 'span'
    datetime = f' datetime="{esc(date_value)}"' if tag == 'time' else ''
    title_lang = f' lang="{esc(entry.get("title_lang", "kaa"))}"'
    featured = ' recording-featured' if entry.get('featured') else ''
    parts = [f'  <article class="recording{featured}" id="{slug}" data-category="{entry["category"]}" aria-labelledby="title-{slug}">',
             '   <div class="recording-body">',
             f'    <p class="recording-meta"><span>{esc(entry["type_label"])}</span><{tag}{datetime}>{esc(date["label"])}</{tag}></p>',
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
    parts += ['   </div>',
              f'   <div class="player" role="group" aria-label="{esc(entry["title"])} video player">',
              f'    <video controls playsinline preload="none" poster="{esc(entry["poster"])}" data-duration="{entry["duration_seconds"]}" controlslist="nodownload noplaybackrate noremoteplayback" disableremoteplayback disablepictureinpicture aria-label="{esc(entry["title"])}">',
              f'     <source src="{esc(entry["video_url"])}" type="video/mp4">',
              '     <p>Your browser does not support this video. Try a recent browser.</p>',
              '    </video>', '   </div>', '  </article>']
    return '\n'.join(parts)


def main():
    inventory = json.loads((ROOT / 'scripts/media.json').read_text())
    entries = inventory['entries']
    assert len({e['slug'] for e in entries}) == len(entries), 'Duplicate media slug'
    path = ROOT / 'media/index.html'
    page = path.read_text()
    start = ' <div class="archive" id="archive">'
    end = ' <aside class="archive-note"'
    before, remaining = page.split(start, 1)
    _, after = remaining.split(end, 1)
    page = before + start + '\n' + '\n'.join(render(e) for e in entries) + '\n </div>\n' + end + after
    page = re.sub(r'(<p class="archive-count"[^>]*>).*?(</p>)', rf'\g<1>{len(entries)} recordings\2', page)
    path.write_text(page)
    print(f'Rendered {len(entries)} static media entries.')


if __name__ == '__main__':
    main()
