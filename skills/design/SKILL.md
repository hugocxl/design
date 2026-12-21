---
name: design
description: Use @hugocxl/design for the look of every @hugocxl website, product or launch page, docs, changelog and the personal site — classes, tokens, Tailwind theme and React components. Use whenever you create, style, port or review one of these web pages. Not for apps.
---

# @hugocxl/design

A tiny web design system, light and dark: one ink and neutral greys, the system UI font at one weight in two tones (ink, then muted), one fluid prose size, large rounded cards 6px apart in a 12-column grid (`ds-bento`, `ds-tile`) with text sections between them, pill buttons, a blue glow, an orange ember, a pink aurora and an ink card that inverts the theme (black in light, white in dark; `--ds-inverse*` tokens, never style it per site), one blue accent. Full rules: `node_modules/@hugocxl/design/DESIGN.md`. Voice: `BRAND.md`.

## Load it

| Need | Import |
| --- | --- |
| Everything (tokens + classes) | `@hugocxl/design/css` → `dist/design.css` |
| Tokens only | `@hugocxl/design/tokens.css`, `@hugocxl/design/tokens` (JS), `tokens.json` |
| Tailwind v4 | `@import "tailwindcss"; @import "@hugocxl/design/tailwind.css";` |
| Theme switch | `@hugocxl/design/theme.js` as a classic `<script>` in `<head>` |
| Hairline + copy buttons | `@hugocxl/design/design.js` as a module (optional) |
| React | `@hugocxl/design/react` |

## Page skeleton

```html
<body class="ds" data-layout="plain">
  <header class="ds-masthead">
    <a class="ds-wordmark" href="./">Name</a>
    <nav aria-label="Main"><a href="docs.html"><svg class="ds-icon">…</svg>Docs</a></nav>
    <a href="https://github.com/hugocxl/name">GitHub</a>
    <button class="ds-theme" type="button" data-ds-theme aria-label="Switch theme"><svg class="ds-icon">…</svg></button>
  </header>
  <main><article class="ds-column ds-opening">
    <section class="ds-hero">
      <p class="ds-eyebrow">Name</p>
      <h1>One sentence that ends in an <span class="ds-accent">accent phrase.</span></h1>
      <p>One muted subhead.</p>
      <p class="ds-actions"><a class="ds-button" href="…">Primary</a><a class="ds-more" href="…">Secondary<svg class="ds-icon">…</svg></a></p>
    </section>
    <figure class="ds-wide"><div class="ds-media"><img …></div><figcaption class="ds-caption"><span class="ds-label">Fig. 01 / What it shows</span></figcaption></figure>
    <section class="ds-section" id="x"><h2>Quiet heading</h2><p>Point in ink. <span class="ds-muted">Detail in muted.</span></p></section>
  </article></main>
  <footer class="ds-footer"><a class="ds-wordmark" href="./">Name</a><hr><ul><li><a href="https://github.com/hugocxl">GitHub</a></li><li><a href="https://www.npmjs.com/~hugocxl">npm</a></li><li>© 2026</li></ul></footer>
</body>
```

For card pages put a `<div class="ds-bento">` straight in `<main>` instead of the column. `data-layout="contained"` instead of `"plain"` gives the masthead, column, every `.ds-wide` block, `.ds-bento` tiles and the footer one width, `--ds-container` (45rem). Don't fake it with inline `--ds-measure`/`--ds-wide` overrides.

Docs and changelog pages replace the hero with `<hgroup class="ds-title"><h1>Docs</h1><p>Subline</p></hgroup>` and optional `<ul class="ds-meta"><li class="ds-label">Version 1.2.0</li></ul>`.

## Classes

`ds` · `ds-masthead` · `ds-wordmark` · `ds-theme` · `ds-column` · `ds-opening` · `ds-hero` · `ds-eyebrow` · `ds-accent` · `ds-actions` · `ds-button` · `ds-more` · `ds-title` · `ds-meta` · `ds-section` (`[data-kind=headline]`: two-line `h2`, ink then `.ds-muted`, then a muted `p`) · `ds-muted` · `ds-label` · `ds-wide` · `ds-media` · `ds-caption` · `ds-mono` · `ds-split` + `ds-panel[data-tone=glow|ember]` (two tall cards) · `ds-icons` (app icons) · `ds-gallery` (rounded screenshots, `li[data-span=2]`) · `ds-rows` (`li > img? + div > p + .ds-mono`, `[data-kind=dates]`) · `ds-list` · `ds-shelf` (products on square cards) · `ds-bento` (card grid; `ds-section` inside runs full width between rows) + `ds-tile[data-span=3|4|5|7|8|9|12][data-kind=hero|feature][data-tone=glow|ember|ink][data-layout=split]` (cards; `feature`: `figure > img` fragment at real size, `[data-anchor=left|right]`, then `h3 > .ds-icon` + `p`) · `ds-points` (`li > h2|h3 + p`, `[data-columns=2|3|4]`) · `ds-options` (framed rows, `aria-current`) · `ds-footnote` · `ds-chip` · `ds-features` (`li > .ds-icon + h2|h3 + p`) · `ds-cta` (closing row) · `ds-grid[data-columns=2|3|4]` (`li > h2|h3 + p`) · `ds-index` (`li > span.ds-label + h2|h3 + p`) · `ds-table` · `ds-table-scroll` · `ds-code` (`pre > code` + `button`) · `ds-footer` · `ds-icon` · `ds-vector` · `ds-visually-hidden`.

## React

```jsx
import '@hugocxl/design/css';
import { Page, Masthead, Hero, Title, Section, Button, Figure, Grid, Index, Footer, ThemeToggle, themeScript } from '@hugocxl/design/react';
```

`Page({ masthead, footer, layout: 'plain' | 'contained', children })` wraps children in `main > article.ds-column.ds-opening`. `Masthead({ wordmark, href, links: [{ label, href, icon, current }], pageLink, theme })`. `Hero({ eyebrow, title, lead, actions })`. `Button({ href, variant: 'primary' | 'more', icon })`. `Figure({ src, alt, width, height, caption, wide })`. `Grid({ columns, level: 2 | 3, items: [{ title, description, href, visual }] })`. `Index({ level: 2 | 3, items: [{ label, title, href, description }] })` (`level: 2` on a changelog, where the entries follow the `h1`). `Footer({ start, end })` defaults to the standard footer. Put `themeScript` inline in `<head>`.

## Rules

- Light and dark: put `theme.js` in `<head>` and a `.ds-theme` button in the masthead. A page in one theme only (an app whose look is dark only) locks it with `data-theme` and `data-theme-lock` on `<html>`; the button hides. Pictures must read on both. Site CSS may only use `--ds-*` values: no new colors, fonts, sizes, radii, shadows or gradients (the glow, ember and aurora tones are the only gradients).
- Headings never skip a level: `h1`, then `h2`, then `h3`. Titles in `ds-points`, `ds-grid`, `ds-features` and `ds-index` look the same as `h2` or `h3`: use `h2` when the list follows the `h1` with no `h2` between, `h3` under an `h2`. Colors hold WCAG AA as shipped; keep `ds-faint` text on the canvas, and words on glow and ember cards few and large.
- One accent phrase per screen; links are underlined text, never accent-colored.
- One light pill per row; at most three nav links (mono words, icons only on phones), then one pill page link.
- Sentence case, plain words, no exclamation marks or emoji.
- Real screenshots on blurred wallpapers drawn from the tones (aurora in light, glow in dark), in `.ds-gallery` or `.ds-media`; illustrations from `@hugocxl/vectors`; icons from `@hugocxl/icons` (Stroke).
- Migrating from `@hugocxl/design-system` 0.3: swap `system/ds.css` for `@hugocxl/design/css`, `system/theme.js` for `theme.js`, `system/ds.js` for `design.js`. Removed: fonts, sounds, `ds-sound`, `ds-menu`, `ds-pager`, `ds-form`/`ds-input`, `ds-note`, `ds-dot`/status colors, hue tokens and `data-layout="field"`.
