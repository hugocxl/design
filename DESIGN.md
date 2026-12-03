# Design

The rules of `@hugocxl/design`, for product pages, docs and the personal site. Web only. Every value lives in `src/tokens.mjs` and ships as `--ds-*` custom properties; this file never repeats a value that could drift, except where a rule needs one.

## Principles

- **Dark, quiet, exact.** A near-black page, warm white ink and its greys. One orange accent, used sparingly. No light theme.
- **Prose first.** A 37rem column of large prose (20px), read top to bottom. Pictures, panels and galleries break out to the 62rem wide measure.
- **Two tones do the hierarchy.** The point in ink, what follows in muted, often in the same sentence or headline. One weight (400) for words; 500 only for `strong`, 600 only for the wordmark.
- **Monospace for details.** Nav links, dates, versions, platforms, captions and the footer are set in the system monospace, small and uppercase where they label something.
- **Soft, round surfaces.** Large rounded cards on a slightly lighter surface, pill buttons, and one soft orange glow for the card that matters most. No shadows; the glow is the only gradient besides product pictures.

## Type

The system UI font for every word (`--ds-sans`); the system monospace (`--ds-mono`) for details and code. No font files.

| Role | Token | Where |
| --- | --- | --- |
| Display | `--ds-size-display` (36–52px) | `.ds-hero h1`, two tones, once per page |
| Title | `--ds-size-title` (36px) | `.ds-title h1` on docs, changelog, legal pages |
| Panel | `--ds-size-panel` (26–34px) | Headlines inside `.ds-panel` |
| Prose | `--ds-size-prose` (20px/1.36) | Section paragraphs, rows, index entries |
| Heading | `--ds-size-heading` (20px), muted | `.ds-section > h2`: a quiet label, not a headline |
| Reading | `--ds-size-reading` (16px) | Captions under products, tiles, tables |
| Label | `--ds-size-label` (13px), mono | `.ds-label`, `.ds-mono`, nav, footer, eyebrow |
| Control | `--ds-size-control` (16px) | Buttons |

Sentence case everywhere. Headlines balance; paragraphs wrap pretty.

## Color

| Token | Value | Use |
| --- | --- | --- |
| `--ds-canvas` | #111311 | Page |
| `--ds-ink` | #f1f1ee | Text that matters |
| `--ds-muted` | #8c8e89 | Supporting text, section headings, labels |
| `--ds-faint` | #5e605c | Placeholders only |
| `--ds-rule` | #262826 | Hairlines |
| `--ds-surface` / `--ds-edge` | #1a1c1a / #222422 | Cards, pictures, code |
| `--ds-accent` / `--ds-accent-text` | #f56300 / #ff7a2e | Focus ring; one accent phrase (`.ds-accent`) |
| `--ds-action` / `--ds-on-action` | #efefec / #111311 | The light pill button |
| `--ds-glow-a/b/c`, `--ds-glow-base` | oranges and a plum | `.ds-panel[data-tone="glow"]` |

- **Muted continues a thought.** Lead with the point in ink, follow in `<span class="ds-muted">`, in paragraphs and in headlines alike.
- **The accent is scarce.** At most one phrase per page, and never on links or buttons.
- **Dark only.** `theme.js` and `data-theme` still work, but both themes resolve to the same values and `.ds-theme` is hidden.

## Space and shape

Spacing steps `--ds-space-1…10`: 4, 8, 12, 16, 20, 32, 40, 56, 80, 128px. Sections sit about 112px apart; paragraphs 20px.

Radii: `--ds-radius-media` 24px (panels, pictures, tiles), `--ds-radius-control` 16px (code), `--ds-radius-pill` (buttons). The bar is `--ds-bar` (64px).

## Classes

| Class | Element | Purpose |
| --- | --- | --- |
| `ds` + `data-layout="plain"` | `body` | Canvas, type, gutter |
| `ds-masthead` | `header` | Sticky bar: wordmark, up to three mono links on the right, one pill |
| `ds-wordmark` | `a` | The name, 600 |
| `ds-column ds-opening` | `article` | The prose column |
| `ds-hero` | `section` | `.ds-eyebrow`, two-tone `h1`, muted lead `p`, `.ds-actions` |
| `ds-eyebrow` | `p` | Mono label above a headline |
| `ds-accent` | `span` | The one accent phrase |
| `ds-actions` | `p` | Row of pills |
| `ds-button` | `a`/`button` | Light pill |
| `ds-more` | `a`/`button` | Soft pill, trailing icon optional |
| `ds-title` | `hgroup` | Page title + muted subline |
| `ds-meta` | `ul` | Row of `.ds-label` items under a title |
| `ds-section` | `section` | Muted `h2` + prose |
| `ds-muted` | `span` | Supporting text |
| `ds-label`, `ds-mono` | `span` | Mono detail (inline, block) |
| `ds-wide` | any | Breaks out to the wide measure |
| `ds-split` | `section` | Two `.ds-panel`s side by side (wide; one column on phones) |
| `ds-panel` | `div`/`a` | Tall rounded card: label on top, words in the middle, actions at the foot; `data-tone="glow"` |
| `ds-icons` | `span`/`ul` | A row of app icons |
| `ds-gallery` | `ul` | Rounded pictures close together, 2 columns; `li[data-span="2"]` runs full width |
| `ds-rows` | `ul`/`ol` | `li > img? + div > p + .ds-mono`; `data-kind="dates"` puts the date above |
| `ds-list` | `ul` | Plain list, one line each |
| `ds-shelf` | `ul` | Products on square cards, captions below, 3 columns |
| `ds-grid` + `data-columns="2|3|4"` | `ul` | Tiles: `li > .ds-label? + h3 + p` |
| `ds-index` | `ol` | Entries: `li > .ds-label + h3 + p` (changelog, posts) |
| `ds-media` | `div` | 3:2 rounded picture |
| `ds-caption` | `figcaption` | Holds a `.ds-label` |
| `ds-table`, `ds-table-scroll` | `table`, `div` | Data tables, scroll wrapper |
| `ds-code` | `div` | `pre > code` + copy `button` |
| `ds-footer` | `footer` | Wordmark or first list, a hairline (`hr` or automatic), mono links |
| `ds-icon` | `svg` | 1em icon before words |
| `ds-vector` | `svg` | Line illustration in ink |
| `ds-visually-hidden` | any | Screen-reader only |

## Page recipes

**Personal site.** A `.ds-split.ds-wide` opening: a plain panel about the person and a glow panel leading to the work. Then sections of prose: about, experience (`.ds-rows[data-kind="dates"]`), projects, apps (`.ds-gallery.ds-wide` of screenshots, then `.ds-rows` with icons), free tools, open source (`.ds-list`), gear (`.ds-shelf.ds-wide`), contact.

**Product home.** Masthead (wordmark, Docs and Changelog, a pill). Hero: eyebrow = product name, a two-tone headline, a muted lead, a light pill to download and a soft pill to the docs. A `.ds-gallery.ds-wide` of real screenshots on soft backdrops. Then 4–7 sections, each a muted `h2` and one or two prose paragraphs. Close with a "Get <Product>" section. Footer.

**Docs.** `.ds-title` (h1 "Docs" + subline), `.ds-meta`, then one section per topic with `id`s. Tables in `.ds-table-scroll`, commands in `.ds-code`.

**Changelog.** `.ds-title`, one intro section, then `ol.ds-index`: each `li id="v<version>"` has a date label and `h3` version, groups as `<p><strong>Added.</strong> …</p>`.

## Pictures

Product pictures are real screenshots: a window with one soft shadow on a blurred gradient in the app's own colors, running off the right and bottom edges; phones stand centered and run off the bottom. Product photos (gear) are cut out on transparency and sit on the surface. No stock imagery.

## Do not

- Add fonts, shadows or light backgrounds. Site CSS may only use `--ds-*` values.
- Use more than one accent phrase per page, or the accent for links and buttons.
- Use bold for emphasis; use ink against muted instead.
- Put more than one light pill in a row, or more than three nav links.
- Use title case, exclamation marks or emoji.
