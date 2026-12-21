# Design

The rules of `@hugocxl/design`, for product pages, docs and the personal site. Web only. Every value lives in `src/tokens.mjs` and ships as `--ds-*` custom properties; this file never repeats a value that could drift, except where a rule needs one.

## Principles

- **Light and dark, quiet, exact.** A white or near-black page, one ink and neutral greys. The theme follows the system until the visitor picks one with `.ds-theme`. One blue accent, used sparingly.
- **Cards and words.** Pages are a grid of large rounded cards set 6px apart (`.ds-bento`), with full-width text sections on the canvas between rows of cards. Cards vary in size; not every idea needs a card.
- **Two tones do the hierarchy.** The point in ink, what follows in muted, often in the same sentence. One weight (400) for every word, at one fluid prose size for almost everything; headings are larger, never bolder. 500 only for `strong` and the wordmark.
- **Monospace for details.** Dates, versions, platforms, captions and the footer are set in the system monospace, small, in sentence case.
- **Soft, round surfaces.** Cards on a slightly darker (light) or lighter (dark) surface, no borders and no shadows. One soft blue glow for the card that matters most, an orange ember for contrast, and an ink card, the inverse of the theme (black in light, white in dark), for a statement; it contrasts with the page on its own, so it has no border either. Three gradients, and only these, everywhere including product pictures: the blue glow, the orange ember and the pink aurora.

## Type

The system UI font for every word (`--ds-sans`); the system monospace (`--ds-mono`) for details and code. No font files.

| Role | Token | Where |
| --- | --- | --- |
| Display | `--ds-size-display` (34–48px/1.06, -.035em) | The opening headline (`.ds-hero h1`, hero tile `h1`): the point, then a second line in soft ink (60%) |
| Title | `--ds-size-title` (about 30px/1.15, -.02em) | `.ds-title h1` on docs and legal pages, `.ds-cta h2` |
| Panel | `--ds-size-panel` (prose × 1.3/1.15, -.02em) | Card headings (`.ds-tile h2`, `.ds-panel h2`) |
| Prose | `--ds-size-prose` (17–24.6px, 21px at 1440px; /1.3, -.01em) | Section paragraphs, leads, the text in cards, rows, index entries |
| Heading | `--ds-size-heading` (= prose), faint | `.ds-section > h2`, `.ds-eyebrow`: a quiet label, not a headline |
| Body | `--ds-size-body` (prose × .82) | `.ds-points`, `.ds-options`, `.ds-list`, index answers |
| Reading | `--ds-size-reading` (16px) | The base size; captions and tables |
| Small | `--ds-size-small` (14px/20px) | Masthead links and pill |
| Label | `--ds-size-label` (13px) | `.ds-label`, `.ds-mono` and the footer in mono; `.ds-footnote` in sans |
| Control | `--ds-size-control` (16px/20px) | Buttons |

Sentence case everywhere. Headlines balance; paragraphs wrap pretty. Prose measures about 30–34em.

## Color

| Token | Light / dark | Use |
| --- | --- | --- |
| `--ds-canvas` | #ffffff / #0e0e0e | Page |
| `--ds-ink` | #0e0e0e / #f0f0f0 | Text that matters |
| `--ds-muted` | #696969 / #8a8a8a | Supporting text, on the canvas and on cards |
| `--ds-faint` | #767676 / #7b7b7b | Section labels, the eyebrow. On the canvas only: it is the lightest grey that still holds 4.5:1 there |
| `--ds-rule` | ink at 12% / 14% | Hairlines, frames of `.ds-options` |
| `--ds-surface` / `--ds-edge` | #f2f2f1 / #181818 | Cards, pictures, code |
| `--ds-accent` / `--ds-accent-text` | blue | Focus ring; one accent phrase (`.ds-accent`) |
| `--ds-action` / `--ds-on-action` | ink / canvas | The main pill button |
| `--ds-inverse`, `--ds-inverse-ink` | #0a0a0a, #f0f0f0 / #ffffff, #0e0e0e | The ink card (`data-tone="ink"`): the opposite of the theme, a black card with light words in light, a white card with dark words in dark |
| `--ds-inverse-muted`, `--ds-inverse-faint` | #808080, #7b7b7b / #696969, #767676 | Muted and faint words on the ink card |
| `--ds-inverse-accent`, `--ds-inverse-accent-text` | #0090ff, #33a6ff / #0077e0, #0068c4 | Focus ring and accent phrase on the ink card |
| `--ds-night`, `--ds-night-ink`, `--ds-night-muted` | the same in both | The fixed dark words on pastel cards and on the pills of gradient cards |
| `--ds-aurora-*` | the same in both | The pastel card (`data-tone="aurora"`): periwinkle, lavender, pink and coral, with dark text |
| `--ds-glow-a/b/c`, `--ds-glow-base` | blues and an indigo | `.ds-panel[data-tone="glow"]` |
| `--ds-ember-a/b/c`, `--ds-ember-base` | oranges and a deep red | `.ds-panel[data-tone="ember"]`, contrast beside a glow panel |

- **Muted continues a thought.** Lead with the point in ink, follow in `<span class="ds-muted">`, in paragraphs and in headlines alike.
- **The accent is scarce.** At most one phrase per page, and never on links or buttons.
- **Contrast.** Every pairing of words or a control with its ground holds WCAG AA (4.5:1 for text, 3:1 for the parts of a control) in light, dark and each card tone; the ink card is checked as a black card in light and a white card in dark, and against the page. `node scripts/contrast.mjs --all` in the repository lists them and `npm test` fails when one drops under. Glow and ember cards are the exception, listed there as open: white words do not hold 4.5:1 on the light corner of the gradient, so keep words on those cards few and large. The accent phrase sits on the canvas, a plain card or an ink card.
- **Both themes.** `theme.js` in `<head>` follows `prefers-color-scheme` and remembers a choice made with a `[data-ds-theme]` button (`.ds-theme`). A page that comes in one theme only locks it: `data-theme` and `data-theme-lock` set to that theme on `<html>`; `theme.js` keeps it whatever the system or the stored choice, and the button hides. Every color token exists in both; pictures must read on either. A picture made for one theme carries `data-theme-only="light"` or `"dark"`; put both versions in the page and the one for the current theme shows.

## Space and shape

Spacing steps `--ds-space-1…10`: 4, 8, 12, 16, 20, 32, 40, 56, 80, 128px. Paragraphs sit 20px apart. Cards sit `--ds-gap` (6px) apart and 6px from the window's edge; their words are inset by `--ds-inset` (24–64px), and the masthead and footer line up with those words. The grid is at most `--ds-cards` (84rem) wide.

Radii: `--ds-radius-media` 22px (cards, pictures), `--ds-radius-control` 12px (code, option rows), `--ds-radius-pill` (buttons, chips). The bar is `--ds-bar` (64px).

Widths: the prose column `--ds-measure` (37rem), wide blocks and the masthead and footer `--ds-wide` (62rem). `data-layout="contained"` replaces both with one width, `--ds-container` (45rem, 720px).

## Classes

| Class | Element | Purpose |
| --- | --- | --- |
| `ds` + `data-layout="plain"` | `body` | Canvas, type, gutter |
| `ds` + `data-layout="contained"` | `body` | Same, and one width for everything: the masthead's contents, the column, every `.ds-wide` block, `.ds-bento` and the footer share `--ds-container`, centered, with the gutter on small screens. Tiles lay out for that width, one per row at 45rem. Keep the masthead and footer direct children of `body` |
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
| `ds-section` | `section` | Muted `h2` + prose. `data-kind="headline"`: the `h2` is a two-line headline at the title size (ink, then `.ds-muted`), then a short muted `p`; it opens a run of feature cards |
| `ds-muted` | `span` | Supporting text |
| `ds-label`, `ds-mono` | `span` | Mono detail (inline, block) |
| `ds-wide` | any | Breaks out to the wide measure |
| `ds-split` | `section` | Two `.ds-panel`s side by side (wide; one column on phones) |
| `ds-panel` | `div`/`a` | Tall rounded card: label on top, words in the middle, actions at the foot; `data-tone="glow|ember|ink"` (ink inverts the theme) |
| `ds-bento` | `div` in `main` | The card grid: 12 columns, 6px apart, up to 84rem; the masthead and footer line up with the words in the cards. A `.ds-section` inside runs full width on the canvas, between rows of cards |
| `ds-tile` | `section`/`div`/`a` | A card, 6 columns (`data-span="3|4|5|7|8|9|12"`; full width under 56rem). Words at the top: optional icon `img` or `.ds-label`, `h2`, a muted `p`; a lead `p` first is ink with muted continuation. A trailing `.ds-actions` or `.ds-footnote` sits at the foot. A `figure` first bleeds to the top edge (3:2) and pushes the words down; a `figure` after the words bleeds to the bottom edge; a lone `figure` fills it. `data-kind="hero"` fills the first screen with a display `h1`, words at the foot. `data-tone="glow|ember|ink|aurora"` (aurora, the pastel: at most one or two per page, on what matters most; ink is the inverse of the theme, and everything inside it follows: muted, rules, pills, code, the accent and the focus ring). `data-layout="split"`: two columns with a hairline, a `div` (h2, p, actions) beside e.g. `.ds-points`. `data-kind="feature"`: a `figure` with a fragment of the app at its real size (an `img` with 1x and 2x sources), inset on the side its own edge is on (`data-anchor="left|right"`) and fading into the card on the others, then `h3` (`.ds-icon` + title) and a muted `p`; rows mix spans (8 and 4, then 4 and 8). |
| `ds-points` | `ul` | Short claims: `li > (.ds-icon | img | svg.ds-vector | .ds-label)? + (h2 | h3) + p`, hairlines between; `data-columns="2|3|4"` side by side without hairlines |
| `ds-options` | `ul` | Framed rows: name on the left, a detail on the right (last child); `aria-current` marks one; `li > a` for links. Plans, accounts, downloads |
| `ds-footnote` | `p` | Small muted line under a block |
| `ds-chip` | `a` | Inline pill link with a small gradient dot, inside a sentence |
| `ds-features` | `ul` in a tile | Four across: `li > .ds-icon + (h2 | h3) + p` |
| `ds-cta` | `section` in `ds-bento` | Closing row on the canvas: app icon, a two-line `h2`, then `.ds-actions` |
| `ds-icons` | `span`/`ul` | A row of app icons |
| `ds-gallery` | `ul` | Rounded pictures close together, 2 columns; `li[data-span="2"]` runs full width |
| `ds-rows` | `ul`/`ol` | `li > img? + div > p + .ds-mono`; `data-kind="dates"` puts the date above |
| `ds-list` | `ul` | Plain list, one line each |
| `ds-shelf` | `ul` | Products on square cards, captions below, 3 columns |
| `ds-grid` + `data-columns="2|3|4"` | `ul` | Tiles: `li > .ds-label? + (h2 | h3) + p` |
| `ds-index` | `ol` | Entries: `li > .ds-label + (h2 | h3) + p` (changelog, posts). See Headings |
| `ds-media` | `div` | 3:2 rounded picture |
| `ds-caption` | `figcaption` | Holds a `.ds-label` |
| `ds-table`, `ds-table-scroll` | `table`, `div` | Data tables, scroll wrapper |
| `ds-code` | `div` | `pre > code` + copy `button` |
| `ds-footer` | `footer` | Wordmark or first list, a hairline (`hr` or automatic), mono links |
| `ds-icon` | `svg` | 1em icon before words |
| `ds-vector` | `svg` | Line illustration in ink |
| `ds-visually-hidden` | any | Screen-reader only |

## Headings

Headings never skip a level: `h1`, then `h2`, then `h3`. The titles in `.ds-points`, `.ds-grid`, `.ds-features` and `.ds-index` look the same as `h2` or `h3`, so pick the level by what comes before: `h2` when the list follows the page's `h1` with no `h2` between (a changelog, a home page of tiles), `h3` inside a `.ds-section` or a card that has its own `h2`. The other headings have one level each: `h1` for the page (`.ds-hero`, `.ds-title`, a hero tile), `h2` for `.ds-section`, `.ds-tile`, `.ds-panel` and `.ds-cta`. A small `h3` straight in a tile (`.ds-tile > h3`) needs an `h2` before it on the page.

## Page recipes

**Personal site.** `<body class="ds" data-layout="plain">` and a `.ds-bento` on every page but the legal ones. The home page is words only: a hero tile with the one line about the person, a text section, a row of three tiles (one per role, the main one in glow), a split tile with points, an ink tile, a closing text section. Other pages alternate the same way: a hero tile, then text sections between rows of tiles of different sizes.

**Product home.** Masthead (wordmark, Docs and Changelog, a pill). Hero: eyebrow = product name, a two-tone headline, a muted lead, a light pill to download and a soft pill to the docs. A `.ds-gallery.ds-wide` of real screenshots on soft backdrops. Then 4–7 sections, each a muted `h2` and one or two prose paragraphs. Close with a "Get <Product>" section. Footer.

**App page.** `body` with tiles, no column. `.ds-bento`: a hero tile (app icon, `h1` "Name." plus a soft second line, a main and a soft pill, a platform label) beside or above a picture tile. Then text sections between rows of tiles: words over a picture that bleeds to the edge, pictures beside words, a split tile with points, `.ds-features` or a `headline` section with feature cards, support with `.ds-index`, and `.ds-cta`. Feature cards show cropped fragments of the real UI, never whole windows. The page of an app whose look is dark only is dark only too: lock it (`<html data-theme="dark" data-theme-lock="dark">`). Pictures are the app on a soft gradient wallpaper (Screencap's own), windows floating with one soft shadow, phones rising from the bottom edge.

**Docs.** `.ds-title` (h1 "Docs" + subline), `.ds-meta`, then one section per topic with `id`s. Tables in `.ds-table-scroll`, commands in `.ds-code`.

**Changelog.** `.ds-title`, one intro section, then `ol.ds-index`: each `li id="v<version>"` has a date label and the version as an `h2` (the page has no other heading between the `h1` and the versions, so an `h3` would skip a level), groups as `<p><strong>Added.</strong> …</p>`.

## Pictures

Product pictures are real screenshots: a window with one soft shadow on a blurred wallpaper drawn from the tones, the aurora in light and the glow in dark, running off the right and bottom edges; phones stand centered and run off the bottom. Product photos (gear) are cut out on transparency and sit on the surface. No stock imagery.

## Do not

- Add fonts, shadows or borders on cards. Site CSS may only use `--ds-*` values.
- Use more than one accent phrase per page, or the accent for links and buttons.
- Use bold for emphasis or for headings; use size and ink against muted instead.
- Put more than one light pill in a row, or more than three nav links.
- Use title case, exclamation marks or emoji.
