# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project Overview

Static academic website of Professor Bakhtiyar Abdikamalov, hosted on GitHub Pages at abdikamalov.com (push to `main` = deploy, 1–2 min).
- `index.html` — the home page (redesigned 2026-11-04: black band-and-rail frame, one HTML file, inline CSS/JS, English chrome by default with kaa/ru dictionaries kept but the switch hidden, search + format filters, self-hosted Fira Sans in `assets/fonts/`).
- `classic.htm` — the previous home page (kept for reference and linked from the footer). Not maintained.
- `new/index.html` — an older "modern" prototype, unused.
- `files/` (≈250 PDF/DjVu/HTM documents) and `sh/` (Shakespeare sonnet pages) — the content. Never rename or move files here; links point at them from everywhere.
- `PRODUCT.md` — product truth (who the visitors are, what must be preserved). `DESIGN.md` — the visual system of index.html and the maintenance recipe.
- `scripts/content.json` — audited inventory of every entry and link shown on the home page; `scripts/check_home_links.py <html>` verifies a page against it.
- `media/` — static interviews and media archive, with local CSS/JS and WebP posters. English is the default; `media/ru/` and `media/kaa/` provide Russian and Karakalpak Cyrillic. Reviewed entries and date evidence live in `scripts/media.json`; translations and interface labels live in `scripts/media.{en,ru,kaa}.json`. Regenerate all three pages with `python3 scripts/render_media.py`.
- Media MP4s are H.264/AAC with fast-start metadata, hosted as assets of GitHub release `media-2026-12-07`. Do not commit video binaries to the website repository. Verify published asset playback and byte ranges before linking new files.
- `physics/` and `physics/ru/` contain the correct electronic physics study guide supplied in `physics.zip` on 13 December 2026. Preserve the source titles, authors, and subjects in `scripts/physics.json`. The original index has 183 topic rows; four astronomy file mappings were corrected against PDF headings. One additional crystal-physics course pack is included. Every primary action opens a PDF directly in the browser through `view_url`. Original PDFs retain their bytes; all 46 PPTX presentations also have faithful PDF editions, with their original PPTX downloads available separately. PDF viewing files live in the public `beknazar/abdikamalov-physics-files` Pages repository; the local checkout is alongside this repository. Original PDF/PPTX bytes remain in GitHub release `physics-2026-12-13`. Do not add the teaching files to this already large Pages repository. Run `python3 scripts/render_physics.py` to refresh both pages.
- The physics practicum at `/workshop/` and `/workshop/ru/` uses DGU 72830. Keep its Karakalpak title and six authors from `scripts/workshop.json`. The certificate lists two rights holders. Keep its PDF and preview in `certificates/`. Run `python3 scripts/render_workshop.py` to rebuild both pages and the ZIP with all 105 notebooks.
- Software registration DGU 71479 belongs with `physics/#certificate`. Keep both named authors, the Uzbek title, original PDF, and preview. The new page uses `physics/DGU.pdf` and `physics/dgu-71479.webp`. Source details remain in `scripts/certificates.json`. Old `certificates/` URLs redirect to the physics guide registration section; `scripts/render_certificates.py` maintains these redirects. There is no separate awards category.
- The offline ZIP includes notebooks, the English/Russian index, fonts, the registration document, and the optional Windows opener. Direct opening requires extracting the whole ZIP and running `wolfram/install.cmd` once. The opener accepts only exact local paths from `wolfram/notebooks.txt`. Keep ordinary `.nb` downloads available for all platforms. Native Windows launch requires validation on Windows with Mathematica installed.

## Common commands

```bash
# Verify the home page still has every document link and entry text
python3 scripts/check_home_links.py index.html

# Regenerate and verify the physics study guide
python3 scripts/render_physics.py
python3 scripts/check_physics_links.py

# Regenerate workshop pages and the complete offline package
python3 scripts/render_workshop.py

# Regenerate the catalogue markup from scripts/content.json (reference only; index.html is hand-maintained)
python3 scripts/render_catalog.py kaa > dev/catalog-fragment.html

# Check that a font covers Karakalpak letters before using it
python3 scripts/check_font_coverage.py font.ttf
# Fetch self-hosted woff2 subsets + @font-face CSS
python3 scripts/fetch_fonts.py "Fira Sans:wght@400" --out assets/fonts

# Screenshots with headless Chrome (desktop + mobile)
dev/shot.sh index.html dev/shots/check

# Legacy content scripts
python3 scripts/download_main_files.py; python3 scripts/download_sh_files.py; python3 scripts/check_missing_files.py
```

## How to edit the home page

1. Add a document: copy one `<li class="entry">` inside the right `<section class="cat">` in index.html, change the text and href; add the same entry to `scripts/content.json`; run `check_home_links.py`.
2. A lost file that comes back: remove `is-missing`, `data-missing`, `aria-disabled`, `tabindex` and the `<span class="missing-label">` from its link; delete it from `lost_files` in content.json.
3. Chrome text (headings, buttons, footer) lives in the embedded i18n JSON in index.html in three languages (en is the default and the static markup; the language switch is hidden with the `hidden` attribute on `.lang`, do not delete it); keep the three dictionaries in sync.
   No ornament, flags or folk motifs: the owner wants the page neutral and global.
4. Never remove the visitor counter image (self-hosted badge at abdikamalov-counter.vercel.app) or the Google Scholar link.
5. Surname spelling is «Абдикамалов». Section titles in Karakalpak use Karakalpak orthography (ҳәм, -ыў), never Kazakh forms.
6. Media dates must distinguish programme dates, public publication dates, and archive-copy dates. Never present a Drive upload date as a broadcast date. Keep source evidence in `scripts/media.json` and retain only one copy of identical footage.
7. Media playback loads only after interaction. Preserve keyboard controls, mobile playback, error retries, and the native fallback. The interface has no download button; this is not copy protection.
8. Keep one featured biographical film first, then the other recordings in descending displayed-date order. Category filters must include the film, interviews, news and reports, talks and tributes, and family programmes. Keep recording IDs identical across languages so language links retain their destination.

## Constraints

- Pure static site: no build step, no frameworks, no external JS/CSS. Fonts are self-hosted; verify Karakalpak glyph coverage (Ә Ғ Қ Ң Ө Ү Ў Ҳ, Latin ǵ ń ı) before changing a font.
- `dev/` holds working files for redesign rounds (briefs, screenshots) and is git-ignored except what is needed to regenerate the catalogue.
- Preserve access to every document: any change to index.html must pass `scripts/check_home_links.py`.
- Verify the live site after each push (curl + screenshot); the professor relays fixes through Bek and cannot check himself.
