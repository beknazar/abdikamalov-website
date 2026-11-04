#!/usr/bin/env python3
"""Report which required characters a font file lacks.
Usage: python3 scripts/check_font_coverage.py font1.ttf [font2.woff2 ...]
Required set = every non-ASCII character used on the home page (scripts/required_chars.txt) plus
the Karakalpak Latin letters, Greek alpha/beta and typographic quotes."""
import sys, os
from fontTools.ttLib import TTFont
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
req = set(open(os.path.join(root, 'scripts', 'required_chars.txt'), encoding='utf-8').read().replace('\n',''))
req |= set('ÁáÓóÚúÍıİǵŃń ӘәҒғҚқҢңӨөҮүЎўҲҳ «»“”’–—№')
req.discard(' ')
opt = set('αβǴḾḿ')   # used rarely (one Rutherford title has α β); may fall back to another face via unicode-range
req -= opt
rc = 0
for p in sys.argv[1:]:
    try:
        f = TTFont(p); cmap = f.getBestCmap()
    except Exception as e:
        print(f'{p}: ERROR {e}'); rc = 1; continue
    missing = sorted(c for c in req if ord(c) not in cmap)
    warn = sorted(c for c in opt if ord(c) not in cmap)
    name = f['name'].getDebugName(4) or os.path.basename(p)
    tag = 'MISS' if missing else ('WARN' if warn else 'OK  ')
    print(f"{tag} {name} ({os.path.basename(p)}): " + (('missing ' + ''.join(missing)) if missing else 'full coverage') + ((' (optional glyphs absent: ' + ''.join(warn) + ')') if warn else ''))
    if missing: rc = 1
sys.exit(rc)
