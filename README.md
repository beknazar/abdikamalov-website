# Professor Bakhtiyar Abdikamalov - Academic Website

This repository hosts the personal website of Professor Bakhtiyar Abdikamalov, featuring academic works, publications, and resources in physics and Karakalpak literature.

## 🌐 Website URLs

- **Main Website:** https://abdikamalov.com (home page redesigned 2026-11-04)
- **Previous home page:** https://abdikamalov.com/classic.htm
- **GitHub Pages:** https://beknazar.github.io/abdikamalov-website/

## 📁 Project Structure

```
├── index.html             # Home page (2026 redesign: one file, inline CSS/JS, English chrome, search)
├── media/index.html       # Interviews and media recordings
├── classic.htm            # Previous home page (original design, kept for reference)
├── new/index.html         # Older prototype, unused
├── files/                 # Academic documents (PDFs, DJVU, etc.)
├── sh/                    # Shakespeare sonnets (HTML files)
├── assets/                # Self-hosted fonts (Fira Sans, Karakalpak-verified) and portrait images
├── PRODUCT.md / DESIGN.md # Product truth and the visual system + maintenance recipe
├── scripts/
│   ├── content.json              # Audited inventory of every entry/link on the home page
│   ├── check_home_links.py       # Verify a home page against content.json
│   ├── render_catalog.py         # Catalogue markup from content.json (+ i18n.json)
│   ├── check_font_coverage.py    # Karakalpak glyph coverage of a font
│   ├── fetch_fonts.py            # Self-host Google Fonts woff2 subsets
│   ├── download_main_files.py    # Download files from files.json
│   ├── download_sh_files.py      # Download sh/ content
│   ├── update_links.py           # Update narod.ru links
│   ├── fix_links.py              # Fix file paths
│   └── check_missing_files.py    # Check for missing files
├── abdikamalov_profile.jpg       # Profile image (original)
├── files.json             # Main files manifest
├── sh_files.json          # Poetry files manifest
└── DNS_SETUP.md          # DNS configuration guide
```

## 🚀 Features

### Home page (index.html)
- Black band-and-rail frame with one red accent, Fira Sans self-hosted with full Karakalpak Cyrillic coverage
- 168 entries / 194 files in 12 sections, every link of the previous page preserved; 8 files lost with the old host are shown as unavailable
- Search (Cyrillic and Latin spellings match), PDF / DjVu / HTML filters, section rail; works without JavaScript
- English interface by default (Karakalpak and Russian dictionaries kept in the code, switch hidden); entries stay in their original language
- Responsive from 320px phones to wide desktops; WCAG AA contrast; keyboard accessible
- Direct access to Interviews & media from the introduction and section navigation
- Direct access to the Physics study guide, with the correct registration document and PDF/PPTX materials
- A separate search row below the profile, with larger phone controls and Enter-to-results navigation

### Interviews & media (media/index.html)
- A dedicated recording archive at https://abdikamalov.com/media/
- The media archive remains accessible while visitors search or filter the document library
- Original programme titles, dated source records, descriptions, and WebP thumbnails
- H.264/AAC MP4 playback with fast start; videos load only when played
- Keyboard and touch controls, seeking, volume, fullscreen, and loading retries; no download button
- Video files live in the `media-2026-12-07` GitHub release, outside the website's Git history
- English is the default; `/media/ru/` and `/media/kaa/` provide complete Russian and Karakalpak Cyrillic pages
- The biographical film appears first; other recordings follow by date and can be filtered by category
- Reviewed content lives in `scripts/media.json`; translations live in `scripts/media.{en,ru,kaa}.json`
- Run `python3 scripts/render_media.py` after editing content, translations, shared assets, or posters to refresh all three pages and asset versions
- Dates marked **Published** refer to a public edition. **Archived** identifies a saved copy when the broadcast date is unknown.
- The site serves static HTML. No build service or JavaScript framework is required.

### Classic Version (classic.htm)
- The original design, kept unchanged for reference

### Physics study guide (physics/index.html)
- Published at https://abdikamalov.com/physics/ with a Russian interface at `/physics/ru/`, linked from the homepage.
- The owner supplied `physics.zip` as the correct materials for registration document DGU 71479 on 13 December 2026.
- The registration document replaces both scientist portraits. The original Karakalpak title, authors, university, subjects, and topic wording remain intact.
- All 183 original topic rows are retained. Four astronomy paths were corrected using matching first-page PDF headings; evidence and original paths remain in `scripts/physics.json`.
- Every topic has an **Open PDF** action. The browser displays the file and offers its own save controls. All 46 PowerPoint presentations have PDF viewing editions and secondary links to their original PPTX files. One previously unlinked crystal-physics course pack is included as additional material.
- PDFs are served directly from the separate [PDF files repository](https://github.com/beknazar/abdikamalov-physics-files) through GitHub Pages. Original PDF bytes are unchanged. Presentation exports preserve all slides and do not downsample images.
- Original teaching-file bytes remain in release `physics-2026-12-13`. Release filenames replace source directory separators with `--`. The main Pages deployment contains only the catalogue and certificate assets.
- `scripts/physics.json` records original files and PDF viewing URLs, sizes, and SHA256 digests. Run `python3 scripts/render_physics.py` after source or page changes, then `python3 scripts/check_physics_links.py` to verify both pages.

### Physics practicum (workshop/index.html)
- The homepage links to [Улыўма физика курсы бойынша компьютерлик практикум](https://abdikamalov.com/workshop/).
- Both language versions and the offline ZIP include the six authors, 105 Mathematica notebooks and registration DGU 72830 dated 29 December 2026.
- `scripts/certificates.json` records the six authors and two rights holders separately. The original certificate and its preview live in `certificates/documents/` and `certificates/previews/`.
- `/workshop/ru/` provides a complete Russian interface. Topic titles and descriptions remain in their original Karakalpak.
- Six subjects cover mechanics, molecular physics, electricity and magnetism, optics, atomic physics, and nuclear and particle physics.
- Subject navigation, topic search, individual `.nb` downloads, and a complete offline ZIP provide access to the materials.
- All 105 notebook files preserve the supplied archive bytes. The index fixes `m14_Kepler.nb` and includes the previously unlisted `mp17.nb`.
- The ZIP includes English/Russian index pages, fonts, notebooks, the registration document, and the optional Windows opener.
- For direct opening on Windows, extract the whole ZIP and run `wolfram/install.cmd` once. The opener accepts only exact local paths from its 105-file allowlist. Native launch requires Windows with Mathematica installed; it was not tested on the development Mac.
- Individual downloads remain available on all platforms. Open downloaded `.nb` files through installed Mathematica.
- Reviewed records live in `scripts/workshop.json`. Run `python3 scripts/render_workshop.py` after changes to records or workshop assets.
- All notebook links remain available without JavaScript. Workshop counts remain separate from the main library counts.

### Physics study guide registration document
- DGU 71479 appears within https://abdikamalov.com/physics/#certificate, alongside the correct teaching materials.
- A prominent introductory panel shows its preview, number, date, issuer, and PDF action. Document details and authors remain available in a disclosure.
- The page preserves both authors and rights holders, the original Uzbek title, a preview, and the original PDF.
- Source details remain in `scripts/certificates.json`; document files remain in `certificates/documents/` and `certificates/previews/`.
- Old `/certificates/` and `/certificates/ru/` links redirect to the physics guide registration section. Regenerate redirects with `python3 scripts/render_certificates.py`.
- The site has no separate certificates and awards category.

## 🛠️ Local Development

### Download Content Files

1. Download main academic files:
```bash
python3 scripts/download_main_files.py
```

2. Download poetry collection:
```bash
python3 scripts/download_sh_files.py
```

### Update Links
To migrate from narod.ru to abdikamalov.com:
```bash
python3 scripts/update_links.py
```

## 🌍 Custom Domain Setup

The website uses a custom domain (abdikamalov.com) with GitHub Pages. See `DNS_SETUP.md` for configuration details.

## 📝 Content

- **245+ Academic Files** - Physics textbooks, research papers, educational materials
- **147 Poetry Files** - Karakalpak poetry collection in the sh/ directory
- **Translations** - Major physics works translated to Karakalpak by Prof. Abdikamalov
- **Cultural Heritage** - Karakalpak music and literary works

## 🔄 Migration from Narod.ru

This website has been migrated from `abdikamalov.narod.ru` to `abdikamalov.com`. All content is preserved and links have been updated.

## 📄 License

All content belongs to the respective authors and is shared for educational purposes.
