#!/usr/bin/env python3
"""Download Google Fonts woff2 subsets for self-hosting and print the @font-face CSS.
Usage: python3 scripts/fetch_fonts.py "PT Serif:ital,wght@0,400;0,700;1,400" "Fira Sans Condensed:wght@400;600" [--out assets/fonts] [--subsets cyrillic-ext,cyrillic,latin-ext,latin,greek]
Writes files to <out>/<family-slug>/ and prints CSS whose src URLs are relative to the site root."""
import sys, re, os, urllib.request, urllib.parse
args = []
skip = False
for a in sys.argv[1:]:
    if skip: skip = False; continue
    if a in ('--out', '--subsets'): skip = True; continue
    if not a.startswith('--'): args.append(a)
out = 'assets/fonts'; subsets = 'cyrillic-ext,cyrillic,latin-ext,latin,greek'
for i, a in enumerate(sys.argv):
    if a == '--out': out = sys.argv[i+1]
    if a == '--subsets': subsets = sys.argv[i+1]
want = set(subsets.split(','))
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
css_out = []
for spec in args:
    fam = spec.split(':')[0]; slug = re.sub(r'[^a-z0-9]+', '-', fam.lower()).strip('-')
    url = 'https://fonts.googleapis.com/css2?family=' + urllib.parse.quote(spec, safe=':@;,') + '&display=swap'
    css = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30).read().decode()
    blocks = re.findall(r'/\* (\w[\w-]*) \*/\s*@font-face \{(.*?)\}', css, flags=re.S)
    os.makedirs(os.path.join(out, slug), exist_ok=True)
    k = 0
    for subset, body in blocks:
        if subset not in want: continue
        style = re.search(r'font-style:\s*(\w+)', body).group(1)
        weight = re.search(r'font-weight:\s*([\d ]+)', body).group(1).strip().replace(' ', '-')
        src = re.search(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', body).group(1)
        ur = re.search(r'unicode-range:\s*([^;]+);', body).group(1)
        fn = f'{slug}-{weight}-{style}-{subset}.woff2'
        path = os.path.join(out, slug, fn)
        if not os.path.exists(path):
            open(path, 'wb').write(urllib.request.urlopen(src, timeout=60).read())
        k += 1
        css_out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight.replace('-', ' ')};font-display:swap;src:url({out}/{slug}/{fn}) format('woff2');unicode-range:{ur};}}")
    sys.stderr.write(f'{fam}: {k} files -> {out}/{slug}/\n')
print('\n'.join(css_out))
