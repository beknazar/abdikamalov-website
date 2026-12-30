# Product

<!-- impeccable:product-schema 1 -->

<!-- Written 2026-11-04 in an unattended run. The owner (Bek) relayed the professor's request and
     asked to proceed without questions. Facts marked [inferred] come from the site, the repo and the
     request, not from an interview. Correct them here if wrong. -->

## Platform

web

## Stack

static HTML/CSS (single `index.html` served by GitHub Pages from `main`; the previous page is kept as `classic.htm`, no build step; `files/` and `sh/` hold the documents). Decided by the existing codebase and the repo CLAUDE.md.

## Users

- Primary [inferred]: students and lecturers of the Physics faculty at Karakalpak State University (Nukus), who come to download a lecture text, a lab manual, a translated textbook or a problem book, mostly on phones and older laptops, often on slow mobile data.
- Secondary [inferred]: readers of Karakalpak literature anywhere (Karakalpakstan, Uzbekistan, Kazakhstan, diaspora) looking for scanned editions of Ibrayim Yusupov, Berdakh, Ajiniyaz, Kaipbergenov, the dictionaries and the explanatory dictionary of the Karakalpak language.
- Tertiary [inferred]: colleagues and scholars (physics, Turkology, history of science) who want the contact details, Google Scholar profile and the Karakalpak translations of Einstein, Rutherford, Bohr, Okun, Landau, Frish.

Languages of the audience: Karakalpak (Cyrillic and Latin), Russian, Uzbek; some English.

## Product Purpose

The personal page of Professor Bakhtiyar Abdikamalov (Professor of Physics, Karakalpak State University). It is a free digital library: about 190 documents (PDF, DjVu, HTML) that he scanned, wrote or translated, grouped into Karakalpak literature, books translated into Karakalpak, Karakalpak music, popular science, teaching packages, educational literature, scientific articles, his own translations of physics classics into Karakalpak, an anniversary article, the explanatory dictionary, Al-Biruni's selected works, and bilingual dictionaries. Success = a visitor finds and opens the right file within seconds, on any device, and the page feels dignified and cared for. The professor asked for the home page to be made beautiful (сулыў), modern and clean, and that every existing link stays.

## Positioning

The only place on the web where these Karakalpak-language physics textbooks, translations of Einstein/Rutherford/Bohr/Okun/Landau into Karakalpak, and many scanned Karakalpak literary editions exist at all. Authority comes from the professor's own authorship and scanning work, not from design.

## Operating Context

- Hosting: GitHub Pages, custom domain abdikamalov.com, push to `main` deploys. No server code. No analytics besides the self-hosted visitor counter badge (https://abdikamalov-counter.vercel.app/badge.svg), which the professor wants kept.
- The professor cannot edit the site himself; he relays changes through his nephew (Bek). Edits must stay easy by hand (one HTML file, copy a list item to add a document).
- Many visitors use Android phones; DjVu files need a separate reader app; PDFs open in the browser.
- Scripts in `scripts/` download/verify files; `scripts/content.json` is the audited inventory of every document and link on the home page (source of truth for the 2026-11 rebuild).

## Capabilities and Constraints

- Must keep every link of the previous home page (195 unique hrefs; see scripts/content.json) and the mailto/phone contact, the Google Scholar link and the counter badge.
- Known path bugs to fix in the new page: `files/sh/maz.html` → `sh/maz.html` (Shakespeare sonnets); trailing spaces in the four `ts_N_tom.djvu` hrefs; an empty-label stray link to alpamis.pdf in the Berdakh 1977 row; duplicate rows/links.
- 8 files were lost with the old narod.ru host and are not on the server (astro_k_graph.pdf, astro_l_graph.pdf, berdakh.pdf, hist_kir_08.pdf, intern_web.pdf, progr_tp.pdf, sazlar.pdf, miyneti.djvu). Keep the entries, do not pretend the files exist; mark those links as unavailable. The professor may still send originals later.
- No frameworks, no build step, no external JS. Fonts may be self-hosted in `assets/fonts/` (woff2) and must cover the Karakalpak Cyrillic letters Ә Ғ Қ Ң Ө Ү Ў Ҳ and the Latin letters á ó ú ı ǵ ń ḿ used in Karakalpak Latin titles; verify glyph coverage with fontTools before shipping.
- Page must work without JavaScript (all documents visible and clickable); search/filter/language toggle are progressive enhancement.
- Terminology: the surname is «Абдикамалов» (not Абдыкамалов). University: Karakalpak State University / Қарақалпақ мәмлекетлик университети / Каракалпакский государственный университет. City: Nukus / Нөкис / Нукус.
- Undecided: whether the professor wants a photo other than the existing portrait; whether to add a biography text (none exists on the site, do not invent one).

## Brand Commitments

- Name: Bakhtiyar Abdikamalov / Бахтияр Абдикамалов / Бахтияр Әбдикамалов (Karakalpak form used in some of his own book titles).
- Existing portrait: `abdikamalov_profile.jpg` (1073×1316) and optimized copies in `assets/img/`.
- Voice: plain, scholarly, factual. No marketing language, no invented biography, no slogans.
- The previous page used blue headings on white and English section labels; this is not a commitment, only history.
- No national or ethnic symbolism (ornament, flags, folk motifs): the owner wants the page global and neutral (2026-11-04).

## Evidence on Hand

- All real content: ~190 documents in `files/` (PDF/DjVu/HTM), 146 sonnet pages in `sh/`, bibliographic descriptions for each item in `scripts/content.json` (original Karakalpak/Russian/Latin-Karakalpak text, verbatim).
- Contact: Department of Physics, Karakalpak State University, Nukus, Abdirov str. 1; phone +998 97 500 02 51; email bakh.abdik@gmail.com.
- Google Scholar: https://scholar.google.com/citations?user=F96WeW0AAAAJ&hl=ru
- Absent (do not fabricate): biography, list of degrees/awards, publication counts, testimonials, course schedules, news.

## Product Principles

1. Every document reachable in two taps, on a phone, without JavaScript.
2. The catalogue is the hero: bibliographic entries are the content, typography carries the beauty.
3. English chrome by default for a global audience (owner's decision 2026-11-04); Karakalpak and Russian dictionaries stay in the code with the switch hidden. Content stays in its original language.
4. Honest about what is missing; never a dead link dressed as a live one.
5. Easy to maintain by hand in one HTML file.

## Accessibility & Inclusion

- WCAG 2.2 AA contrast; keyboard reachable filters and links; visible focus; skip link; `lang` attributes per language where practical (kaa, ru, en); respects prefers-reduced-motion. Older readers: comfortable body size (≥17px on desktop), generous line-height.

## Media archive (2026-12-07)

- `/media/` adds interviews, television reports, public appearances, literary tributes, and family programmes from the supplied archive.
- Home-page links expose the archive without mixing recordings into the document catalogue or its format filters.
- Each recording has a reviewed title, description, source-based date, duration, and a thumbnail from the recording itself.
- Date labels distinguish programme dates, publication dates, and the earliest verified archive copy when the broadcast date is unknown.
- Videos use compressed H.264/AAC MP4 files with fast-start metadata. GitHub release storage keeps large videos outside the existing Pages library and Git history.
- Players support seeking, volume, fullscreen, and keyboard control. Only one recording plays at a time. The interface offers no download command.
- The full weekly news programme remains available, with a direct jump to the professor's anniversary report.
- English remains the default media page. Visible language links open complete Russian and Karakalpak Cyrillic pages, including descriptions, dates, categories, and playback controls.
- The biographical film Miyweli daraq introduces the archive. Other recordings follow in descending displayed-date order, with separate film, interview, news/report, talk/tribute, and family filters.
- Inactive players release their downloads while retaining the playback position. Slow loads offer a manual retry.

## Physics practicum (2026-12-30)

- `/workshop/` and `/workshop/ru/` provide English and Russian interfaces for 105 Mathematica notebooks across six physics subjects.
- This collection contains teaching materials. Its registration document appears within the workshop, without a separate awards category.
- Topic titles and descriptions preserve the authors’ original Karakalpak wording. Notebook contents remain unchanged from the supplied archive.
- Visitors can choose a subject, search all topics, download individual `.nb` files, or download the complete offline ZIP.
- The inventory corrects the source link `mechanics/m14.nb` to `mechanics/m14_Kepler.nb`. It also includes the previously unlisted `molecular_physics/mp17.nb`.
- The offline ZIP includes both index languages, fonts, notebooks, registration document, and an optional Windows opener.
- Direct opening in Mathematica on Windows requires extracting the entire ZIP and running `wolfram/install.cmd` once. It opens a local notebook from the extracted folder. Downloaded `.nb` files also open through installed Mathematica on Windows, macOS, and Linux.
- Software registration certificate DGU 72830 appears at `/workshop/#certificate`. The introduction credits all six authors. The certificate details identify the two rights holders separately. The original Uzbek title, PDF, and preview remain available.
- The certificate is important introductory content. Show its preview and PDF action beside the heading on desktop and before notebook browsing on phones.
- Old `/certificates/` URLs still point to DGU 71479 in the separate physics study guide.
- The home page links to Physics study guide, Physics practicum and Interviews & media. All three links remain available during library searches and filtering.
- The home page separates the profile from library search, with clearer navigation and larger touch targets.
