---
name: design
description: Use @hugocxl/design for the look of every @hugocxl website, product or launch page, docs, changelog and the personal site — classes, tokens, Tailwind theme and React components. Use whenever you create, style, port or review one of these web pages. Not for apps.
---

# @hugocxl/design

A tiny web design system: system UI font, pale canvas `#f8f8f8` / dark `#151515`, ink greys, one cranberry accent. Full rules: `node_modules/@hugocxl/design/DESIGN.md`. Voice: `BRAND.md`.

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
    <section class="ds-section" id="x"><h2>Plain heading</h2><p>Point in ink. <span class="ds-muted">Detail in muted.</span></p></section>
  </article></main>
  <footer class="ds-footer"><ul><li>© 2026 Hugo Corta</li></ul><ul><li><a href="https://github.com/hugocxl">GitHub</a></li><li><a href="https://www.npmjs.com/~hugocxl">npm</a></li></ul></footer>
</body>
```

Docs and changelog pages replace the hero with `<hgroup class="ds-title"><h1>Docs</h1><p>Subline</p></hgroup>` and optional `<ul class="ds-meta"><li class="ds-label">Version 1.2.0</li></ul>`.

## Classes

`ds` · `ds-masthead` · `ds-wordmark` · `ds-theme` · `ds-column` · `ds-opening` · `ds-hero` · `ds-eyebrow` · `ds-accent` · `ds-actions` · `ds-button` · `ds-more` · `ds-title` · `ds-meta` · `ds-section` · `ds-muted` · `ds-label` · `ds-wide` · `ds-media` · `ds-caption` · `ds-grid[data-columns=2|3|4]` (`li > h3 + p`) · `ds-index` (`li > span.ds-label + div > h3 + p`) · `ds-table` · `ds-table-scroll` · `ds-code` (`pre > code` + `button`) · `ds-footer` · `ds-icon` · `ds-vector` · `ds-visually-hidden`.

## React

```jsx
import '@hugocxl/design/css';
import { Page, Masthead, Hero, Title, Section, Button, Figure, Grid, Index, Footer, ThemeToggle, themeScript } from '@hugocxl/design/react';
```

`Page({ masthead, footer, children })` wraps children in `main > article.ds-column.ds-opening`. `Masthead({ wordmark, href, links: [{ label, href, icon, current }], pageLink, theme })`. `Hero({ eyebrow, title, lead, actions })`. `Button({ href, variant: 'primary' | 'more', icon })`. `Figure({ src, alt, width, height, caption, wide })`. `Grid({ columns, items: [{ title, description, href, visual }] })`. `Index({ items: [{ label, title, href, description }] })`. `Footer({ start, end })` defaults to the standard footer. Put `themeScript` inline in `<head>`.

## Rules

- Site CSS may only use `--ds-*` values: no new colors, fonts, sizes, radii, shadows or gradients.
- One accent phrase per screen; links are underlined text, never accent-colored.
- One primary button per row; at most three nav items, each an icon before its words.
- Sentence case, plain words, no exclamation marks or emoji.
- Real screenshots in `.ds-media`; illustrations from `@hugocxl/vectors`; icons from `@hugocxl/icons` (Stroke).
- Migrating from `@hugocxl/design-system` 0.3: swap `system/ds.css` for `@hugocxl/design/css`, `system/theme.js` for `theme.js`, `system/ds.js` for `design.js`. Removed: fonts, sounds, `ds-sound`, `ds-menu`, `ds-pager`, `ds-form`/`ds-input`, `ds-note`, `ds-dot`/status colors, hue tokens and `data-layout="field"`.
