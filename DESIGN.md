---
name: abdikamalov.com
description: A black band-and-rail frame around a 168-entry digital library. Off-white field, one red for the active only; no ornament; English chrome by default.
colors:
  ground: "oklch(97.5% 0.004 80)"
  ink: "oklch(18% 0.015 260)"
  signal: "oklch(48% 0.17 25)"
  signal-hi: "oklch(64% 0.19 25)"
  wool: "oklch(46% 0.014 80)"
  wool-ink: "oklch(78% 0.012 80)"
  line: "oklch(89% 0.008 80)"
  field-hover: "oklch(94.5% 0.006 80)"
  rail-hover: "oklch(25% 0.015 260)"
  chip-edge: "oklch(52% 0.015 260)"
typography:
  display:
    fontFamily: "Fira Sans Extra Condensed, Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "clamp(34px, 4.1vw, 56px)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "0.04em"
  headline:
    fontFamily: "Fira Sans Extra Condensed, Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "clamp(25px, 2.2vw, 31px)"
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "0.07em"
  title:
    fontFamily: "Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "clamp(17px, 1.4vw, 20px)"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "normal"
  subhead:
    fontFamily: "Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.12em"
  body:
    fontFamily: "Fira Sans, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: "normal"
  small:
    fontFamily: "Fira Sans, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "normal"
  label:
    fontFamily: "Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.1em"
  rail:
    fontFamily: "Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "normal"
  count:
    fontFamily: "Fira Sans Condensed, Fira Sans, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "normal"
rounded:
  none: "0"
spacing:
  rule: "2px"
  module: "8px"
  tile-gap: "6px"
  entry-pad: "12px"
  rail-pad: "24px"
  band-gap: "28px"
  heading-gap: "68px"
  separator-gap: "72px"
  gutter: "clamp(20px, 4vw, 56px)"
  rail-width: "276px"
components:
  band:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ground}"
    padding: "clamp(18px, 2.6vw, 28px) {spacing.gutter} clamp(22px, 2.8vw, 30px)"
  tile:
    backgroundColor: "transparent"
    textColor: "{colors.ground}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "6px 12px"
    height: "34px"
  tile-pressed:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.ground}"
  tile-clear:
    backgroundColor: "transparent"
    textColor: "{colors.ground}"
    height: "44px"
  tile-clear-hover:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
  search-input:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "0 14px"
    height: "44px"
  format-chip:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "5px 10px"
    height: "32px"
  format-chip-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ground}"
  format-chip-missing:
    backgroundColor: "transparent"
    textColor: "{colors.wool}"
  rail:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ground}"
    width: "{spacing.rail-width}"
    padding: "28px 0 24px"
  rail-link:
    textColor: "{colors.ground}"
    typography: "{typography.rail}"
    padding: "7px 30px 7px 24px"
  rail-link-hover:
    backgroundColor: "{colors.rail-hover}"
  entry:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "12px 0 14px"
  entry-hover:
    backgroundColor: "{colors.field-hover}"
  section-heading:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
    padding: "14px 0 0"
  ornament-band:
    backgroundColor: "{colors.ink}"
    height: "48px"
  skip-link:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.ground}"
    typography: "{typography.label}"
    padding: "12px 16px"
---

> **Revision 2026-11-04 (evening), owner's decision:** the мүйиз ornament bands, the ornament-based marks and the felt/жийек metaphor were removed; the page is deliberately neutral and global. The language switch is hidden (`.lang[hidden]`) and English is the default and the static markup; the kaa/ru dictionaries remain in the embedded JSON. Where this file still describes the ornament, the felt metaphor or Karakalpak-default chrome, the built page wins: band edges are a 3px red rule, rail marks are a 10px red square, the phone summary mark is a chevron.


# Design System: abdikamalov.com

This file documents the home page as built in `index-final.html` (shipped as `index.html`).
The built page is the ground truth. When this file and the page disagree, the page wins; fix this file.

Product truth (visitors, what must be preserved, voice) lives in `PRODUCT.md`.
The audited inventory of every entry and link lives in `scripts/content.json`.
This file is strictly about the visual system and how to maintain the page by hand.

## Overview

**Creative North Star: "The Felt Border (жийек)"**

The page is a Karakalpak felt carpet (ала-қийиз) turned into a working library frame. The black band at the top, the black rail on the left and the black colophon band at the bottom are the border (жийек). They carry the name, the contact, the search, the section list and the colophon. The undyed-wool field inside the frame carries the 168 bibliographic entries. Madder red appears only on the active thing: a pressed tile, the current section, the focus ring, the ornament motif. Nothing else is red.

The direction contract, verbatim from the body comment of the built page:

> THESIS: A Karakalpak felt carpet's border band (жийек) as a working library frame: black band and rail carry name, contact, search, sections; the wool field carries 168 entries; madder red marks only the active.
> OWN-WORLD: ала-қийиз geometry: flat colour, two dyes on black felt, square tiles, 2px rules, no curves, мүйиз hooks built from an 8px module.
> STORY: read name and phone on the band; tap a format tile; the field thins to matches; jump by the rail; leave at the colophon.
> FIRST VIEWPORT: black band: photo, name, role, intro, contact, language tiles, search, counted format tiles; ornament band; first counted heading beside the rail.
> FORM: synthesized from A (direction A, seed c61d1ae9). One family, Fira Sans. L-frame: top band, left rail, footer band; on phones the rail folds to a sticky bar.
> FINISH: one motion: the ornament weaves in once (clip-path, 700ms, ease-out-quint); then nothing moves.

The mood is dignified, flat and exact. Felt is cut square, so every tile, chip and input has square corners. Felt is dyed flat, so there are no gradients, no shadows and no transparency effects. The catalogue is the hero: bibliographic text set in Fira Sans at a comfortable size does the work; the chrome stays quiet and condensed. The page is one HTML file with inline CSS and JS, no framework, no external script, and it works without JavaScript.

**Key Characteristics:**
- Two dyes on black felt: ink and madder, on an undyed-wool ground.
- Square cut: `border-radius: 0` everywhere, 2px rules, no curves.
- One family, three widths: Fira Sans for reading, Fira Sans Condensed for labels and the rail, Fira Sans Extra Condensed for the name and section headings.
- L-frame: top band, left rail, footer band; the rail folds to a sticky bar on tablets and phones.
- One motion: the hero ornament weaves in once; nothing else moves.
- Honest links: a lost file is a dashed, inert chip with a label, never a live-looking link.
- Trilingual chrome (kaa / ru / en) over untranslated bibliographic entries.

## Colors

Two dyes on black felt, on undyed wool. The frontmatter values (OKLCH) are normative; the page sets them inside `@supports (color: oklch(0% 0 0))` and keeps hex fallbacks in `:root` for browsers without OKLCH. The hex fallbacks are: ground `#f8f6f4`, ink `#0e1218`, signal `#a92227`, signal-hi `#e9504d`, wool `#5c574f`, wool-ink `#bbb7af`, line `#dddad5`, field-hover `#efece8`, rail-hover `#1d2229`, chip-edge `#646972`. `<meta name="theme-color">` and the SVG favicon use the ink hex. Keep both lists in sync when a token changes.

### Primary
- **Madder (`signal`)**: the dye on the light field. Pressed language and format tiles, the focus outline on the field (3px), the skip link background, the ornament motif, the "nothing found" message, the contact-link hover underline. It never fills a surface larger than a tile.
- **Madder on felt (`signal-hi`)**: the same dye lifted for black backgrounds. Focus outline inside the band and the rail, the мүйиз mark beside the current rail link, the hover underline of band and footer links, the count when it reads zero.

### Neutral
- **Undyed wool (`ground`)**: the page field and the text colour on black. Also the search input background and its 2px border.
- **Black felt (`ink`)**: the `<html>` background, the top band, the rail, the ornament bands, the footer. On the field it is the text colour, the 4px heading rule, the 2px border of format chips, and the inverted hover fill of a format chip.
- **Wool, muted on light (`wool`)**: secondary text on the field: sub-headings (`h3`), entry notes, the count suffix after a section heading, contact labels, the search placeholder, and the whole lost-file chip.
- **Wool, muted on dark (`wool-ink`)**: secondary text on black: university line, contact row, search label and hint, rail heading, rail counts, tile counts, footer text, visitor caption; and the 2px outline around the portrait.
- **Line (`line`)**: the 2px rule above every entry and below every list.
- **Field hover (`field-hover`)**: the wash behind an entry on hover.
- **Rail hover (`rail-hover`)**: the wash behind a rail link on hover.
- **Chip edge (`chip-edge`)**: the 2px border of an unpressed tile on black, the underline of band links, the rail's bottom border on phones, the rail scrollbar thumb.

### Print
Print has its own flat set: white paper, `#000` text and rules, `#bbb` entry rules, `#777` lost-file chips, `#333` secondary text. Chrome (skip, language, search, ornaments, rail, counter, footer links, portrait) is hidden.

### Named Rules
**The Two-Dye Rule.** Only `ink` and `signal` are dyes. Every other colour is a tint of wool or of felt. Do not add a third hue.

**The Active-Only Madder Rule.** Madder marks what is active now: pressed, current, focused, or the ornament. A resting element is never red.

## Typography

**Display and headline font:** Fira Sans Extra Condensed (800 for the name, 600 for section headings), with Fira Sans Condensed, Fira Sans, system-ui fallbacks.
**Label and rail font:** Fira Sans Condensed (700 for caps labels, 500 for the rail, role line and counts).
**Body font:** Fira Sans 400.

All faces are self-hosted woff2 subsets in `assets/fonts/` (cyrillic-ext, cyrillic, greek, latin-ext, latin), declared with `font-display: swap` and `unicode-range`. Only five weights are declared: Fira Sans 400, Condensed 500 and 700, Extra Condensed 600 and 800. Four files are preloaded: Fira Sans 400 cyrillic-ext and cyrillic, Extra Condensed 800 cyrillic, Condensed 500 cyrillic-ext. Coverage of Ә Ғ Қ Ң Ө Ү Ў Ҳ and Latin á ó ú ı ǵ ń ḿ was verified with `scripts/check_font_coverage.py`. The PT Serif, Noto Serif and Forum files in `assets/fonts/` belong to earlier directions and are not loaded by the page.

**Character:** one family in three widths. The condensed cuts do the labelling and navigation in uppercase with wide tracking; the regular cut does the reading at 17px. The pairing reads like a printed library catalogue: strict, quiet, dense but airy.

### Hierarchy
- **Display** (800, `clamp(34px, 4.1vw, 56px)`, line-height 1, tracking 0.04em, uppercase, `text-wrap: balance`): the professor's name in the band. On phones `clamp(30px, 8.6vw, 38px)` with 0.03em; under 360px `clamp(24px, 8vw, 38px)`.
- **Headline** (600, `clamp(25px, 2.2vw, 31px)`, 1.12, 0.07em, uppercase, balanced): section `h2` above a 4px ink rule. The entry count follows the heading as a `data-n` suffix rendered by `::after` at 0.55em, weight 500, wool, tabular numerals.
- **Title** (500, `clamp(17px, 1.4vw, 20px)`, 1.3, condensed): the role line "Физика профессоры". The university line below it is 500 15px/1.4 in wool-ink.
- **Subhead** (700, 14px, 1.2, 0.12em, uppercase, wool, condensed): the `h3` inside a section (the "2007" subsection).
- **Body** (400, 17px, 1.55; 16px under 720px): entry descriptions, hanging indent of 1.5em, max 66ch. The intro in the band is `clamp(16px, 1.2vw, 18px)`/1.5, max 56ch.
- **Small** (400, 15px, 1.5): entry notes, contact row, contact descriptions, footer paragraphs (max 62ch). Search hint is 14px.
- **Label** (700, 13px, 1, uppercase, condensed): every tile, format chip, skip link, rail heading, search label, contact `dt`, footer links, visitor caption. Tracking is 0.1em on tiles and chips, 0.12em on standalone labels, 0.08em on footer links.
- **Rail** (500, 15px, 1.3, condensed): section links in the rail; 14px when the viewport is at most 820px tall.
- **Count** (500, 14px, 1.3, condensed, tabular numerals): the live count beside the search label. Tile counts are the same weight at 0.04em in wool-ink; rail counts are 13px in wool-ink.
- **Empty** (500, 19px, 1.4, condensed, madder, max 48ch): the "nothing found" paragraph in the field.

### Named Rules
**The One Family Rule.** Fira Sans only, in three widths and five weights. Do not add a serif, a display face or a sixth weight.

**The Caps-Are-Chrome Rule.** Uppercase with tracking is reserved for chrome: labels, tiles, headings, rail, footer links. Bibliographic text is never uppercased or tracked.

## Layout

The page is an L-frame. The top band (`header.band.hero`) runs full width. Below it a 48px ornament band. Then `.frame`, a two-column grid: a 276px sticky rail (`--rail-w`) and a fluid field (`minmax(0, 1fr)`). The field (`main.main`) ends in a padding of 72px. The footer band closes the frame with its own ornament.

Horizontal rhythm comes from one gutter token, `--gutter: clamp(20px, 4vw, 56px)`, used by the band, the field, the footer and the phone-mode rail. Separator ornaments pull out by the same gutter (`margin: 72px calc(-1 * var(--gutter)) 0`) so they run edge to edge under the field.

**Band grid (at least 1181px):** three columns `148px | minmax(0, 1fr) | minmax(400px, 520px)` with areas photo / text / side; the text column stacks name, intro and contact; the side column stacks language tiles (right-aligned) and the search form. Column gap `clamp(24px, 3.2vw, 48px)`, max width 1320px, padding `clamp(18px, 2.6vw, 28px)` top and `clamp(22px, 2.8vw, 30px)` bottom.

**Field:** each `section.cat` is capped at 1000px. A heading sits 68px below the previous list (40px for the first section, 44px after a separator ornament, 52px on phones, 24px first on phones). Entries are a two-column grid `minmax(0, 1fr) | auto` with areas desc / links and note / links, column gap 28px, row gap 4px, padding `12px 0 14px`, and a 2px `line` rule on top; the list closes with a 2px bottom rule. The hover wash extends 12px past the text on both sides (`::before` with `inset: 0 -12px`). Contact is a `dl` grid `repeat(auto-fit, minmax(230px, 1fr))`, gap `22px 36px`, max 980px.

**Rail:** sticky at top 0, `100dvh` tall, scrolls inside itself (`overscroll-behavior: contain`, thin scrollbar). Padding `28px 0 24px`. Links are a grid `14px | 1fr | auto` (mark, label, count) with 10px column gap and padding `7px 30px 7px 24px`. Three `li.gap` items add 12px above a cluster: literature, teaching, dictionaries, contact. On viewports 1024px and wider but at most 820px tall, the rail tightens: padding `20px 0 18px`, links `5px` vertical at 14px, gaps 8px.

**Footer:** grid `minmax(0, 1fr) | auto` (text, visitor badge), gap `28px 48px`, padding `40px var(--gutter) 48px`, max width `1320px + 2 * gutter`.

**Spacing scale observed:** 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 28, 30, 36, 40, 44, 48, 52, 56, 68, 72px. The ornament is drawn on an 8px module. Touch targets are 44px tall on tablets and phones.

### Responsive rules
- **At most 1180px:** the band drops to two columns `148px | 1fr`; the side column (language, search) stacks under the contact row, language tiles move first and left-align, search caps at 760px.
- **At most 1023px (tablet and phone):** `.frame` becomes a block. The rail becomes a sticky top bar (`z-index: 20`, 2px `chip-edge` bottom border): a `details` with a summary "Бөлимлер", the мүйиз mark and the current section label (ellipsised), a chevron drawn with borders, and a dropdown panel (`position: absolute`, `max-height: calc(100dvh - 50px)`, scrolls inside). A "Излеў" link on the right of the bar jumps to the search field. Tiles and format chips grow to 44px; chip padding `8px 14px`; link gaps 8px; section `scroll-margin-top` 62px; search field `scroll-margin-top` 72px. Contact and footer links get vertical padding so they are tappable.
- **At most 720px (phone):** body 16px; portrait 96px; name `clamp(30px, 8.6vw, 38px)`; band areas become photo / text, intro, contact, lang, search in one column (`.side { display: contents }`); the Google Scholar link leaves the band (it stays in Contact); search field full width; the four format tiles share the row equally; entries stack (desc, note, links) with links left-aligned and the hover wash flush; footer one column; separators 56px above.
- **At most 359px:** portrait 80px; name `clamp(24px, 8vw, 38px)`; language tiles tighten (8px inline padding, 0.06em); format tiles wrap into two rows of two.
- **Print:** everything but the identity text, the catalogue and the contact is hidden; black on white; entries do not break across pages.

### Named Rules
**The One Gutter Rule.** Every horizontal inset on the page is `--gutter`. Do not introduce a second page margin.

**The Rail Folds Rule.** Below 1024px the rail never stays a column. It folds to a sticky bar with a dropdown. Do not add a hamburger or a drawer.

## Elevation & Depth

The system is flat. There are no shadows, no blur, no translucency and no gradients anywhere on the page. Depth is conveyed by two tones only: black felt surfaces (band, rail, ornament bands, footer) sit against the undyed-wool field, and every edge is a solid 2px rule. The only "lift" states are flat tonal washes: `field-hover` behind an entry, `rail-hover` behind a rail link, and the full inversion of a format chip on hover (ink fill, ground text). The sticky rail and the phone bar separate from the content by colour and a 2px border, not by a shadow.

### Named Rules
**The No-Shadow Rule.** `box-shadow`, `filter`, `backdrop-filter` and `opacity` below 1 do not appear in this system. If something needs to stand out, change its tone or its rule, not its elevation.

## Shapes

Felt is cut square. `border-radius: 0` is set explicitly on tiles and the search input, and nothing else rounds. Rules are 2px solid (`line` on the field, `chip-edge` or `ground` on black, `ink` around format chips). The section heading carries a heavier 4px ink rule above it. Underlines are 2px thick with a 4px offset. The focus ring is a 3px solid outline (madder on the field, lifted madder on black) with a 2px offset, pulled inside (`-3px`) on rail links and the summary, and pushed to 3px on the search input. The lost-file chip is the one dashed rule on the page.

Adjacent tiles share edges: each tile after the first overlaps the previous by `-2px` so the group reads as one cut strip, and the hovered or pressed tile rises (`position: relative; z-index: 1`) so its border wins. The portrait has a 2px wool-ink outline offset 5px, so a thin halo of felt shows around the photo.

The ornament is a geometric hook pattern (мүйиз, "horn") built from an 8px module: an SVG `pattern` 96x40 of madder blocks on ink, drawn inside a 48px band. The same 16x16 hook (`<symbol id="muyiz">`) is the current-section mark in the rail, the phone bar mark, and the favicon.

### Named Rules
**The Square Cut Rule.** No radius, ever. Not on buttons, inputs, chips, images or washes.

**The 2px Rule.** Every border, rule and underline is 2px. The only exceptions are the 4px heading rule and the 3px focus outline.

## Components

### Identity block (band)
Character: a library's title page, set on black felt.
- **Container:** `header.band.hero`, ink background, ground text, the three-column grid described in Layout.
- **Portrait:** `<picture>` with webp at 261w / 522w / 815w and a jpg fallback (`assets/img/abdikamalov-640.jpg`, 522x640), `sizes` 80 / 96 / 148px; rendered at 148px wide (96px on phones, 80px under 360px), `aspect-ratio: 1073/1316`, 2px wool-ink outline with 5px offset, 7px margin (5px on phones). `fetchpriority="high"`. Alt text is the name and is translated.
- **Name:** `h1`, Display role.
- **Role and university:** Title role, then `university · department` in 15px wool-ink.
- **Intro:** one paragraph, max 56ch.
- **Contact row:** phone (`tel:`), email (`mailto:`), Google Scholar, as flex items with gap `4px 22px`, 15px, wool-ink text; links are ground with a 2px chip-edge underline that turns signal-hi on hover; items never wrap inside. Scholar is hidden in the band on phones.
- **States:** links hover (underline colour), focus-visible (3px signal-hi outline).

### Language tiles
Character: three cut tiles, one dyed.
- **Markup:** `div.lang[role=group]` with three `button.tile` carrying `lang` and `data-lang` (kaa, ru, en) and `aria-pressed`. Labels are endonyms and are never translated.
- **Rest:** transparent, 2px chip-edge border, ground text, Label typography, min height 34px (44px on touch), padding `6px 12px`.
- **Hover:** border turns ground.
- **Pressed (`aria-pressed="true"`):** madder fill, ground border, ground text.
- **Focus-visible:** 3px signal-hi outline.
- **Behaviour:** click runs `applyLang`; choice persists in `localStorage.lang`. Hidden without JavaScript.

### Search
Character: a wool field cut into the black band.
- **Head row:** `label.search-label` (Label role, 0.12em, wool-ink) and `span.count#count[role=status]` (Count role, ground). At rest the count reads "168 басылым · 187 файл"; while filtering it reads "{n} басылым табылды"; at zero it reads the none message in signal-hi (`.is-none`).
- **Input `#q`:** `type=search`, 44px tall, `0 14px` padding, ground background, 2px ground border, ink text, Body role, no radius, native search decorations removed, placeholder in wool. `enterkeyhint=search`, `autocapitalize=off`, `aria-describedby=search-hint`. Focus-visible outline offset 3px.
- **Clear tile `#clear`:** `button.tile.tile--clear`, 44px, ground border and text, overlaps the input by `-2px`; hover inverts to ground fill and ink text. Hidden until a query or a format filter is active.
- **Hint:** `p.search-meta` 14px wool-ink: "Кирилл ямаса латын ҳәриплери менен жазыўға болады".
- **Behaviour:** input debounced 120ms; Escape clears; every token must match; matching is script-insensitive (Cyrillic and Latin Karakalpak fold to one line, apostrophes and quotes dropped); the query is mirrored to `?q=` with `history.replaceState` and restored on load. Whole form hidden without JavaScript.

### Filter chips (format tiles)
Character: four counted tiles that share edges.
- **Markup:** `div.filters[role=group]` with four `button.tile[data-fmt]` for all / pdf / djvu / html; each holds a translated label span and a `span.tile-n[data-fmt-n]` count (500, 0.04em, wool-ink; ground when pressed).
- **States:** same as language tiles: rest chip-edge border, hover ground border, pressed madder fill, focus signal-hi outline.
- **Counts:** written statically in the HTML for the no-JS reader, then recomputed by `census()` from the DOM on load. A format counts only while at least one of its files is live (not `.is-missing`).
- **Responsive:** full width with equal flex on phones; wrap into two rows of two under 360px.
- **Effect:** entries without a live file of that format are `hidden`; sections, their `h3` and their rail items hide when empty; separator ornaments hide while any filter or query is active.

### TOC rail
Character: the left border of the carpet, listing the field.
- **Desktop (`nav.rail`):** sticky, 276px, ink, `100dvh`, own scroll. Heading "Бөлимлер" in Label role, wool-ink, inset 30px. `ol.toc` of links, each a grid of мүйиз mark (14px, signal-hi, `visibility: hidden` unless current), label (Rail role, ground), and count (13px wool-ink tabular). Three `li.gap` items (12px) cluster the twelve sections into literature, teaching, dictionaries, then Contact. "Жоқарыға" link below in Label role with a 2px chip-edge underline (ground on hover).
- **States:** hover `rail-hover` wash; current link gets `.is-current` and `aria-current="true"` and its mark shows; focus-visible outline inset 3px.
- **Current section:** on scroll (rAF-throttled) the first visible section whose box crosses 14% of the viewport height becomes current; hidden sections are skipped.
- **Tablet and phone:** the rail is a sticky top bar. `details.toc-dd` with `summary.toc-sum` (48px, Label role, "Бөлимлер", the hook mark when a section is current, the current label in 14px wool-ink with ellipsis, a chevron that flips when open). The panel is an absolute dropdown under the bar with 2px chip-edge rules top and bottom; links get the gutter as inset and 9px vertical padding. The bar also holds `a.toc-search` ("Излеў", Label role, 2px left border, `rail-hover` on hover) that jumps to `#q`. The heading is visually hidden; the back-to-top link is hidden.
- **Dropdown behaviour:** an inline script removes `open` before paint on narrow viewports; the panel closes after a jump, on Escape (focus returns to the summary), and on a click outside; it is forced open again on wide viewports. Without JavaScript the bar is static and the panel is always open.

### Section heading
Character: a chapter title with its count, over a heavy rule.
- **Markup:** `section.cat#id[aria-labelledby]` > `h2#h-id[data-n][data-i18n]` > `ol.cat-list`. Optional `h3[data-i18n]` + another `ol.cat-list` for a subsection.
- **Style:** Headline role, 4px ink top rule, 14px top padding, margins per Layout. The `data-n` count renders as an `::after` suffix (0.55em, 500, wool, tabular numerals, `vertical-align: 0.22em`). `scroll-margin-top` 20px (62px on phones).
- **Separator:** two `div.orn.orn--sep` ornament bands sit before `#popular-science` and before `#explanatory-dictionary`, matching the rail gaps. They hide while a filter is active.
- **Contact** is a `section.cat.contact` with the same heading but no count and a `dl` grid.

### Entry
Character: one bibliographic line and its chips, on a ruled field.
- **Markup:** `li.entry#eN[data-formats][data-lang]` > `p.entry-desc[lang]` (+ optional `p.entry-note[data-i18n]`) > `ul.entry-links` of `li > a.fmt`. `data-formats` is the space-separated sorted set of formats ("djvu html pdf"); `data-lang` is kaa, kaa-Latn, ru or en (96 / 21 / 48 / 3 entries), and the `lang` attribute on the paragraph is the same value.
- **Style:** grid desc / links (note / links), 2px `line` top rule, padding `12px 0 14px`, desc at Body role with 1.5em hanging indent and 66ch max; note at 15px wool; links right-aligned flex with 6px gap (8px on touch).
- **States:** hover wash `field-hover` through a `::before` layer 12px wider than the text (`isolation: isolate`, `z-index: -1`); `[hidden]` when filtered out. No selection or active state; the chips are the targets.
- **Phone:** one column, areas desc / note / links, links left-aligned, wash flush with the edges.

### Format chip
Character: a cut tile that names the file type.
- **Markup:** `a.fmt.fmt-{pdf|djvu|html}[href][type]`, label PDF / DjVu / HTML (not translated). DjVu chips carry a `title` with the reader hint; JS keeps it in the current language.
- **Rest:** transparent, 2px ink border, ink text, Label role, min height 32px, padding `5px 10px`.
- **Hover:** inverted, ink fill with ground text.
- **Focus-visible:** 3px madder outline.
- **Touch:** 44px tall, padding `8px 14px`.
- **Missing state (`.is-missing`):** for the eight files lost with the old host. Markup: `a.fmt.fmt-pdf.is-missing[href][data-missing][aria-disabled=true][tabindex=-1][title]` containing the format label and `span.missing-label` ("файл сақланбаған", 400 13px Fira Sans, no caps, 8px left margin). Style: dashed 2px wool border, wool text, no hover change, `pointer-events: none`, default cursor. JS also prevents the click as a belt. The `href` stays so the inventory check can see it. Print renders it in `#777`. Eight chips on the page are in this state, one per lost file (seven PDF, one DjVu); in the Berdakh 1997 row the DjVu survived and only the PDF chip is dashed.

### Ornament band
Character: the woven hook border between band and field.
- **Markup:** `div.orn` > `svg.ornament` 48px tall: an ink rect and a 40px rect filled with `url(#jiyek)`, a 96x40 `pattern` of madder blocks on the 8px module, defined once in a hidden SVG at the top of `body` together with `symbol#muyiz`.
- **Variants:** `.orn--hero` under the band (animated once), `.orn--sep` between section clusters (hidden during filtering, pulled out by the gutter), and a plain `.orn` opening the footer. Hidden in print.

### Contact section
- **Markup:** `section.cat.contact` > `dl` of four `div` pairs: department / university + address, phone, email, Google Scholar + description.
- **Style:** `dt` Label role (0.12em, wool, 8px below); `dd` line-height 1.5; links ink with 2px ink underline, madder on hover; `span.contact-desc` 15px wool.

### Footer (colophon band)
- **Markup:** `footer.band` > ornament > `div.foot` > `div.foot-text` (updated line, DjVu hint, rights line, `div.foot-links` with "Сайттың ески нусқасы" to `classic.htm` and "Жоқарыға") + `figure.visitors` (badge `https://abdikamalov-counter.vercel.app/badge.svg` 110x74, caption).
- **Style:** paragraphs 15px wool-ink max 62ch with 10px between; links Label role (0.08em) in ground with chip-edge underline, signal-hi on hover; caption Label role 0.12em wool-ink.
- **Behaviour:** if the badge fails to load, the whole figure hides instead of showing a broken image. The counter and the Scholar link must never be removed (PRODUCT.md).

### Skip link
`a.skip` to `#catalog`: madder fill, ground text, Label role, padding `12px 16px`, parked at `top: -200px`, appears at `top: 12px; left: 12px` on focus.

### Empty state
`p.empty#empty` at the top of the field: 500 19px condensed in madder, max 48ch, "Ҳеш нәрсе табылмады. Басқаша жазып көриң." Shown only when a filter or query is active and zero entries match; the count turns `is-none` at the same time.

### State summary
| Element | Rest | Hover | Pressed / current | Focus-visible | Disabled / missing |
|---|---|---|---|---|---|
| Tile on black (lang, format) | chip-edge 2px border, ground text | ground border | madder fill, ground border | 3px signal-hi outline, 2px offset | n/a |
| Clear tile | ground border, ground text | ground fill, ink text | n/a | 3px signal-hi outline | hidden until active |
| Format chip on field | ink 2px border, ink text | ink fill, ground text | n/a | 3px madder outline | dashed wool border, wool text, inert |
| Entry | 2px line rule | field-hover wash | n/a | (chips focus) | `[hidden]` when filtered |
| Rail link | ground text, hidden mark | rail-hover wash | mark visible, `aria-current` | 3px signal-hi outline, -3px offset | `li[hidden]` when section empty |
| Band / footer link | ground, chip-edge underline | signal-hi underline | n/a | 3px signal-hi outline | n/a |
| Contact link | ink, ink underline | madder underline | n/a | 3px madder outline | n/a |
| Count | ground | n/a | n/a | n/a | signal-hi when zero |

## Do's and Don'ts

### Do:
- **Do** keep every surface flat: ink or ground, with 2px solid rules; convey depth with tone only.
- **Do** reserve madder for the active element: pressed tiles, the current rail mark, the focus ring, the ornament, the zero count.
- **Do** set all labels and tiles in Fira Sans Condensed 700 13px uppercase with 0.1em to 0.12em tracking, and all headings in Fira Sans Extra Condensed.
- **Do** keep bibliographic entries verbatim in their own language and script, with a `lang` attribute, at 17px / 1.55 and a 66ch measure.
- **Do** keep the no-JavaScript page complete: every entry visible and clickable, static counts in the HTML, chrome strings in Karakalpak in the source.
- **Do** keep touch targets at 44px on viewports up to 1023px.
- **Do** mark a lost file with `.is-missing`, `data-missing`, `aria-disabled="true"`, `tabindex="-1"` and the `missing-label` span; keep its `href`.
- **Do** run `python3 scripts/check_home_links.py index.html` after any edit to the catalogue.

### Don't:
- **Don't** add a border radius, a shadow, a gradient, a blur or a translucent layer anywhere.
- **Don't** add a second accent hue, a serif, a display face or a sixth font weight.
- **Don't** add a second animation or any transition; the hero ornament weaves once and then nothing moves.
- **Don't** translate entry text, the format labels (PDF / DjVu / HTML) or the language endonyms.
- **Don't** add external scripts, stylesheets, fonts or a build step; the page is one file plus `assets/`.
- **Don't** dress a lost file as a live link, and don't delete its entry; the professor may still send the original.
- **Don't** hand-edit the current-section logic or the counts into something that needs JavaScript to be correct; the static numbers are the baseline, the script only refreshes them.
- **Don't** remove the visitor counter, the Google Scholar link, the phone or the email.

## Motion

One motion only. Under `prefers-reduced-motion: no-preference`, the hero ornament weaves in once from the left: `@keyframes weave` animates `clip-path` from `inset(0 100% 0 0)` to `inset(0 0 0 0)` over 700ms with `cubic-bezier(.22, 1, .36, 1)` (ease-out-quint), fill mode `both`. The separator and footer ornaments do not animate. Anchor jumps use `scroll-behavior: smooth` on `html`, also only under `no-preference`. There are no `transition` rules: hover and pressed states switch instantly, like dye on felt. With reduced motion the ornament is simply present and jumps are instant.

**The One Motion Rule.** The page moves once, at load, in the ornament. Any new element arrives static.

## Internationalisation

- **Default language is Karakalpak (kaa).** `<html lang="kaa">`, and every chrome string in the HTML source is Karakalpak in Karakalpak orthography (ҳәм, -ыў, never Kazakh forms). This source text is what a no-JavaScript visitor and a crawler read.
- **Three dictionaries live in the page:** `<script type="application/json" id="i18n-data">` holds `kaa`, `ru` and `en` objects with the same keys (about 70: `html.lang`, `site.title`, `meta.description`, `skip`, `nav.*`, `person.*`, `contact.*`, `intro`, `stats.*`, `search.*`, `filter.*`, `lang.*`, `sec.*`, `sub.*`, `note.*`, `missing.*`, `djvu.hint`, `footer.*`, `toc.heading`, `top`). `scripts/i18n.json` is the same dictionary used by `scripts/render_catalog.py`; keep it in step when you change the embedded one.
- **Binding attributes:** `data-i18n="key"` replaces `textContent`; `data-i18n-placeholder`, `data-i18n-title`, `data-i18n-alt` and `data-i18n-aria` replace the matching attribute. Counts use a `{n}` placeholder (`stats.entries`, `stats.files`, `search.results`).
- **Switching:** `applyLang(code)` sets `<html lang>`, `document.title`, the meta description, every bound node, the `title` of lost-file chips (`missing.title`) and DjVu chips (`djvu.hint`), and `aria-pressed` on the language tiles. The choice is stored in `localStorage.lang` and restored on load; a missing key falls back to Karakalpak.
- **What is never translated:** entry descriptions and notes (verbatim bibliographic text with its own `lang`: kaa, kaa-Latn, ru, en), the format labels PDF / DjVu / HTML, the language endonyms (Қарақалпақша / Русский / English), the name of the person in Cyrillic forms, the phone and email.
- **Search is script-insensitive:** a visitor can type Cyrillic or Latin Karakalpak and both match, because `fold()` maps both scripts to one ASCII line.

## Maintenance

The page is hand-maintained in one file. `scripts/content.json` is the inventory; `scripts/check_home_links.py` audits a page against it; `dev/shot.sh` screenshots a page at desktop and phone sizes with headless Chrome.

### How to add a document
1. Put the file in `files/` (never rename or move existing files there).
2. In `index.html`, find the right `<section class="cat" id="...">` and its `<ol class="cat-list">`. Copy one `<li class="entry">` and paste it where it belongs in the order. Example of the shape:
   ```html
   <li class="entry" id="e169" data-formats="pdf" data-lang="kaa">
    <p class="entry-desc" lang="kaa">Автор. Атама. Баспа. Нөкис. 2026. 120 бет.</p>
    <ul class="entry-links">
     <li><a class="fmt fmt-pdf" href="files/new-file.pdf" type="application/pdf">PDF</a></li>
    </ul>
   </li>
   ```
   - `id`: next unused `eN` (the last one today is `e168`).
   - `data-formats`: the entry's formats, lowercase, sorted, space-separated (`djvu html pdf`).
   - `data-lang` and the paragraph's `lang`: `kaa`, `kaa-Latn`, `ru` or `en`.
   - Link `type`: `application/pdf`, `image/vnd.djvu` or `text/html`. A DjVu chip also gets the `title` from `djvu.hint` (the script refreshes it).
   - For a note under the description, add `<p class="entry-note">` between the description and the links.
3. Update the static counts for the no-JavaScript reader: the `data-n` on that section's `h2`, the `.toc-n` beside its rail link, the `.tile-n` of each affected format and of "all", and the `#count` text ("168 басылым · 187 файл"). The script recomputes all of them on load, so a slip here only shows without JavaScript.
4. Add the same entry to `scripts/content.json` in the same section: `desc` verbatim, `lang`, and `links` with `format` and `href`.
5. Run `python3 scripts/check_home_links.py index.html`. It must print `PASS`. It fails on a missing href, a changed description, a `files/sh/` path, trailing whitespace in an href, a lost file linked as live, or a local href not in the inventory.
6. Optional: `dev/shot.sh index.html dev/shots/check` and look at the phone capture.

### How to switch a lost file back to live
1. Put the recovered file in `files/` under its original name (the `href` is already on the page).
2. In `index.html`, change the chip from
   ```html
   <a class="fmt fmt-pdf is-missing" href="files/berdakh.pdf" data-missing aria-disabled="true" tabindex="-1" title="Бул файл ески сайт менен бирге жоғалған. Түп нусқасы табылса, қайта қойылады.">PDF <span class="missing-label" data-i18n="missing.label">файл сақланбаған</span></a>
   ```
   to
   ```html
   <a class="fmt fmt-pdf" href="files/berdakh.pdf" type="application/pdf">PDF</a>
   ```
   That is: remove `is-missing`, `data-missing`, `aria-disabled`, `tabindex`, the `title`, and the `<span class="missing-label">`; add the `type`.
3. In `scripts/content.json`, delete the path from `lost_files` and remove `"missing": true` from that link.
4. Bump the static counts if the entry gains a format (step 3 above); the script will count the file as live from then on.
5. Run `python3 scripts/check_home_links.py index.html`.

### How to add a chrome string in three languages
1. Choose a key in an existing namespace (`sec.`, `sub.`, `nav.`, `search.`, `filter.`, `contact.`, `footer.`, `missing.`, `person.`). Use `{n}` for a number.
2. Add the key with its text to all three objects (`kaa`, `ru`, `en`) inside `<script type="application/json" id="i18n-data">` in `index.html`. Keep the three in sync; a key missing in `ru` or `en` silently falls back to Karakalpak.
3. Put the Karakalpak text in the HTML as the default and bind it: `data-i18n="key"` for text, or `data-i18n-placeholder`, `data-i18n-title`, `data-i18n-alt`, `data-i18n-aria` for an attribute.
4. Mirror the key into `scripts/i18n.json` if you still use `scripts/render_catalog.py`.
5. Karakalpak text uses Karakalpak orthography (ҳәм, -ыў). Surname is «Абдикамалов». Check the JSON still parses (`python3 -c "import json,re,sys; s=open('index.html',encoding='utf-8').read(); json.loads(re.search(r'id=\"i18n-data\">(.*?)</script>', s, re.S).group(1))"`).

### How to add a section
Copy a whole `<section class="cat">` (heading with `data-n` and `data-i18n="sec.<id>"`, `ol.cat-list`), give it a new `id`, add a rail item (`li > a[href="#id"]` with the мүйиз `svg.mark`, `span.toc-label[data-i18n]`, `span.toc-n[data-count="id"]`), add `sec.<id>` to the three dictionaries, add the section to `scripts/content.json`, and run the checker. Put a `div.orn.orn--sep` before it only if it starts a new cluster, and give its rail item `class="gap"` in that case.

## Sources of truth

- `index.html` (built from `index-final.html`): the page; the body comment at the top of `<body>` is the direction contract.
- `PRODUCT.md`: who the visitors are, what must be preserved, the voice, the terminology.
- `scripts/content.json`: the audited inventory of every entry, link, lost file, contact and the counter; `scripts/check_home_links.py` enforces it.
- `scripts/check_font_coverage.py` and `scripts/fetch_fonts.py`: font coverage and self-hosting.
- `classic.htm`: the previous page, linked from the footer, not maintained.


## Computer workshop and landing page update — 2026-12-12

Historical implementation: the computer workshop is now hidden. The correct registration document is displayed with the physics study guide described below.

The profile now spans the header width. Library search sits in its own row below a thin rule. Computer workshop and Interviews & media appear beside each other below the contact details. Both remain available during library filtering. Phone controls have larger touch targets, and Google Scholar remains visible. Enter in the search field focuses and scrolls to the results.

The workshop uses the existing black, off-white, red, and self-hosted Fira Sans system. A subject rail sits beside notebook topics on desktop. The rail becomes a disclosure control on phones. Each topic shows its original Karakalpak title and description, filename, file size, download link, and optional Mathematica action. Search covers all six subjects. Without JavaScript, all 105 notebook links remain available.

The workshop header contains only navigation and language links. It omits the personal name and professor title. Course authors remain in the introduction and registration details.

The Windows opening instructions appear within an expandable panel. The Mathematica action opens this panel until the visitor confirms setup. Download links remain available independently. The offline package contains the same page layout and local fonts.

The original certificate treatment used a prominent introductory panel. Its association with the old workshop was incorrect; the corrected physics guide now uses this treatment.

## Physics study guide — 2026-12-13

The homepage links to Physics study guide alongside Interviews & media. The old workshop remains hidden. The new guide uses the established black, off-white, red, and Fira Sans visual system, with a compact navigation header and no personal identity banner.

The correct registration document replaces the Einstein and Newton portraits. Its preview, document number, date, issuer, and PDF action appear beside the guide title on desktop and before the materials on phones. A disclosure preserves both named authors and the original Uzbek registration title. There is no separate awards category. Old certificate URLs redirect to this guide.

The original Karakalpak title, university, authors, subject order, and topic text remain intact. The interface offers English and Russian labels. A subject rail, search, clear file types, and file sizes help readers find the materials. Every primary action opens a PDF in the browser, where readers can view and save it. Presentations also retain a secondary link to the original PPTX file. All links remain available without JavaScript. A separate static PDF host supplies native browser viewing without adding a custom viewer or loading documents on the catalogue page. The page does not require Mathematica.
