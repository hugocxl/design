# Design

The rules of `@hugocxl/design`, for product and launch pages and the personal site. Web only. Every value lives in `src/tokens.mjs` and ships as `--ds-*` custom properties; this file never repeats a value that could drift, except where a rule needs one.

## Principles

- **One column, read top to bottom.** A page is a 40rem column; only figures break out to the 51.25rem wide measure.
- **Type and grey do the hierarchy.** Ink for what matters, muted for what follows. One accent, used once or twice per page.
- **Nothing ornamental.** No custom fonts, shadows, gradients (besides the canvas glow), icons-as-decoration or animation beyond a press.

## Type

The system UI font for every word (`--ds-sans`: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`); the system monospace (`--ds-mono`) only for code. No font files.

| Role | Token | Weight | Where |
| --- | --- | --- | --- |
| Display | `--ds-size-display` (36–56px fluid) | 600, -0.025em | The hero `h1`, once per page |
| Title | `--ds-size-title` (32px) | 600, -0.02em | `.ds-title h1` on docs, changelog, posts |
| Heading | `--ds-size-heading` (20px) | 600 | `.ds-section > h2` |
| Lead | `--ds-size-lead` (18px) | 400–500 | Eyebrow, hero subhead, title subline |
| Reading | `--ds-size-reading` (16px/1.5) | 400 | Body |
| Small / label | `--ds-size-small`, `--ds-size-label` (14px) | 400–500 | Nav, captions, dates, tables, footer |
| Control | `--ds-size-control` (15px) | 500 | Buttons |
| Code | `--ds-size-code` (14px), mono | 400 | `code`, `.ds-code` |

Sentence case everywhere. `strong` is 600. Headlines balance; paragraphs wrap pretty.

## Color

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--ds-canvas` | #f8f8f8 | #151515 | Page |
| `--ds-ink` | #151515 | #ffffff | Text that matters |
| `--ds-muted` | ink 64% | white 79% | Supporting text, labels, nav |
| `--ds-faint` | ink 36% | white 50% | Placeholders only |
| `--ds-rule` | ink 8% | white 8% | Hairlines, the `.ds-more` wash |
| `--ds-surface` / `--ds-edge` | white 80% / white | white 4% / white 4% | Cards: media, tiles, code |
| `--ds-accent` | #f56300 | #f56300 | Focus ring, canvas glow |
| `--ds-accent-text` | #f56300 | #f56300 | Accent words (`.ds-accent`) |
| `--ds-action` / `--ds-on-action` | ink / white | white / ink | The primary button |
| `--ds-material` | canvas 80% | canvas 80% | The translucent masthead |

- **One accent.** Orange, the same in both themes, marks one phrase in the hero (`.ds-accent`) and focus. It never means "clickable": links are underlined text in the surrounding color.
- **Muted continues a thought.** Lead with the point in ink, follow in `<span class="ds-muted">` in the same paragraph.
- **Dark theme** follows `prefers-color-scheme` and is overridden by `<html data-theme="light|dark">` (set by `theme.js` or `setTheme`).

## Space and shape

Spacing steps `--ds-space-1…10`: 4, 8, 12, 16, 20, 32, 40, 56, 80, 128px. Sections sit `space-8` apart; figures `space-7`; paragraphs `space-4`; the footer `space-9` below the content.

Radii: `--ds-radius-control` 8px (buttons), `--ds-radius-media` 12px (cards, figures, code), `--ds-radius-tile` 28px (bento tiles), `--ds-radius-pill`. Targets are at least `--ds-target` (40px). The bar is `--ds-bar` (52px).

## Classes

| Class | Element | Purpose |
| --- | --- | --- |
| `ds` + `data-layout="plain"` | `body` | Canvas, type, gutter |
| `ds` + `data-layout="showcase"` | `body` | A landing page: one width for every block (the wide measure), a centered hero at `--ds-size-hero`, `h2` statements at `--ds-size-statement` with an intro at `--ds-size-intro`, `space-10` between sections, pill buttons and roomier tiles |
| `ds-masthead` | `header` | Sticky translucent bar |
| `ds-wordmark` | `a` | Product name, home link, bold |
| `ds-theme` + `data-ds-theme` | `button` | Theme switch (icon only, with `aria-label`) |
| `ds-column ds-opening` | `article` | The 40rem column with top padding |
| `ds-hero` | `section` | `.ds-eyebrow`, `h1`, subhead `p`, `.ds-actions` |
| `ds-eyebrow` | `p` | Product name above the headline |
| `ds-accent` | `span` | The one accent phrase |
| `ds-actions` | `p` | Row of buttons |
| `ds-button` | `a`/`button` | Primary: ink fill |
| `ds-more` | `a`/`button` | Secondary: rule wash, trailing icon |
| `ds-title` | `hgroup` | Page title + muted subline |
| `ds-meta` | `ul` | Row of `.ds-label` items under a title |
| `ds-section` | `section` | `h2` + content |
| `ds-muted` | `span` | Supporting text |
| `ds-label` | `span` | Small grey text: dates, versions, captions |
| `ds-wide` | `figure` | Breaks out to the wide measure |
| `ds-media` | `div` | 3:2 card holding an `img`, `video` or `.ds-vector` |
| `ds-caption` | `figcaption` | Holds a `.ds-label`, e.g. "Fig. 01 / …" |
| `ds-grid` + `data-columns="2|3|4"` | `ul` | Tiles: `li > h3 + p` (one column under 34rem) |
| `ds-bento` | `ul` | Wide grid of mixed-size tiles: `li > .ds-label? + h3 + p + img?`; `data-span="2|3|4"`, `data-rows="2"`, one `data-tone="inverse"` at most; `h3 > a` makes the tile a link (2 columns under 48rem, 1 under 34rem) |
| `ds-appicon` | `img` | An app icon (with its own shape and margin, as exported) at the top of a bento tile |
| `ds-cards` | `ul` | A two-column grid of tall picture cards (`li > a.ds-card + p`), captions below; one column on phones, never sideways |
| `ds-appicons` | `ul` | A row of app icons opening a section |
| `ds-kicker` | `p` | The names a section covers, at title size in muted, above its statement |
| `ds-go` | `span` | One icon in a round button at the top corner of a linked bento tile |
| `ds-product` | `img` | A product photo cut out on transparency, first in a bento tile; the words sit at the foot |
| `ds-index` | `ol` | Rows: `li > .ds-label + div > h3 + p` (changelog, posts, experience) |
| `ds-table`, `ds-table-scroll` | `table`, `div` | Data tables, scroll wrapper |
| `ds-code` | `div` | `pre > code` + copy `button` |
| `ds-footer` | `footer` | Two `ul`s: `© <year> Hugo Corta` / GitHub, npm |
| `ds-icon` | `svg` | 1em icon before words |
| `ds-vector` | `svg` | Line illustration in ink |
| `ds-visually-hidden` | any | Screen-reader only |

## Page recipes

**Product home.** Masthead (wordmark, Docs and Changelog with icons, GitHub, theme). Hero: eyebrow = product name, a one-sentence headline ending in an accent phrase, one muted subhead, a primary download button and a `.ds-more` to the docs. A wide figure of the real product, captioned "Fig. 01 / …". One plain paragraph saying what it is. Then 4–7 sections, each a plain `h2` that states a benefit and one or two paragraphs (or a short list). Close with a "Get <Product>" section. Footer.

**Docs.** `.ds-title` (h1 "Docs" + subline), `.ds-meta` (version, date), an intro section, then one section per topic with `id`s. Tables in `.ds-table-scroll`, commands in `.ds-code`, diagrams as wide figures.

**Changelog.** `.ds-title`, one intro section, then `ol.ds-index`: each `li id="v<version>"` has a date label and `h3` version, groups as `<p><strong>Added.</strong> …</p>`.

**Personal site.** Same shell. Hero without eyebrow or with the handle, then short sections that each open on a `.ds-bento` of projects or apps (detail lives on each product page), `.ds-grid` for smaller sets, `.ds-index` for experience or posts.

**Bento.** One idea per tile: a label, a heading and one line, then a real screenshot that fills the tile foot. Big tiles (`data-rows="2"`) take the title size; nothing in a tile goes larger. Fill each row so no gaps remain, keep to one inverse tile per page, and let the page text, not the tiles, carry detail.

**Showcase.** `data-layout="showcase"` for a landing page, such as a personal site with apps for sale. Everything is left-aligned on the shared width. Each section opens on a `.ds-eyebrow` naming it, then an `h2` statement that says something about it (ending in a period), then prose at intro size. Statements may run two-tone: the point, then a short `<span class="ds-muted">` follow-on. Put every second or third section on a band (`data-band`): full-bleed `--ds-band` with canvas-colored tiles. To introduce a family of apps, open the section with `.ds-appicons` and a `.ds-kicker` of their names, then the statement and intro, then `.ds-cards` of their screenshots. Use the bento for products only (apps, gear); tell people and projects in prose or `.ds-index`. Detail stays on the product pages.

## Do not

- Add fonts, colors, shadows, radii or sizes outside the tokens. Site CSS may only use `--ds-*` values.
- Use the accent for links, buttons or more than one phrase per screen.
- Put more than one primary button in a row, or more than three nav items.
- Use title case, exclamation marks or emoji.
