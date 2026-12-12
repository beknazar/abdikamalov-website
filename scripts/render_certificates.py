#!/usr/bin/env python3
"""Keep previously shared certificate URLs pointed at the workshop document."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
WORKSHOP_PUBLISHED = json.loads((ROOT / 'scripts/workshop.json').read_text()).get('published', False)


def render(language):
    russian = language == 'ru'
    destination = ('../../workshop/ru/' if russian else '../workshop/') + '#certificate'
    canonical = 'https://abdikamalov.com/workshop/' + ('ru/' if russian else '') + '#certificate'
    title = 'Свидетельство о регистрации' if russian else 'Registration document'
    label = 'Открыть документ в компьютерном практикуме' if russian else 'Open the document in the computer workshop'
    if not WORKSHOP_PUBLISHED:
        destination = '../../' if russian else '../'
        canonical = 'https://abdikamalov.com/'
        title = 'Библиотека' if russian else 'Library'
        label = 'Вернуться в библиотеку' if russian else 'Return to the library'
    page = f'''<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={destination}">
<link rel="canonical" href="{canonical}">
<title>{title} — Bakhtiyar Abdikamalov</title>
</head>
<body><p><a href="{destination}">{label}</a></p></body>
</html>
'''
    path = ROOT / 'certificates' / ('ru' if russian else '') / 'index.html'
    path.write_text(page)
    print(path.relative_to(ROOT))


if __name__ == '__main__':
    for language in ('en', 'ru'):
        render(language)
