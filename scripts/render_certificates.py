#!/usr/bin/env python3
"""Keep previously shared certificate URLs pointed at the correct physics guide."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def render(language):
    russian = language == 'ru'
    destination = ('../../physics/ru/' if russian else '../physics/') + '#certificate'
    canonical = 'https://abdikamalov.com/physics/' + ('ru/' if russian else '') + '#certificate'
    title = 'Свидетельство о регистрации' if russian else 'Registration document'
    label = 'Открыть свидетельство в электронном пособии по физике' if russian else 'Open the registration document in the physics study guide'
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
