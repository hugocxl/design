# @hugocxl/design

### One small stylesheet for my product pages and personal site.

The system UI font at one weight in two tones, light and dark themes, large rounded cards set 6px apart in a 12-column grid, monospace details, pill buttons and one blue accent. Plain CSS classes (`ds-*`), `--ds-*` tokens, a Tailwind v4 theme and a few React components. Web only; no font files, no runtime beyond an optional 1 KB theme script. It replaces `@hugocxl/design-system`, `@hugocxl/components` and `@hugocxl/brand`.

- [DESIGN.md](DESIGN.md): type, color, spacing, classes and page recipes
- [BRAND.md](BRAND.md): voice, naming and imagery
- [examples/index.html](examples/index.html): the Tab home page rebuilt with the package

## Install

```sh
npm install @hugocxl/design
```

## Plain HTML

```html
<link rel="stylesheet" href="node_modules/@hugocxl/design/dist/design.css">
<script src="node_modules/@hugocxl/design/dist/theme.js"></script>
<script type="module" src="node_modules/@hugocxl/design/dist/design.js"></script>

<body class="ds" data-layout="plain">
  <header class="ds-masthead">
    <a class="ds-wordmark" href="./">Tab</a>
    <nav aria-label="Main"><a href="docs.html">Docs</a><a href="changelog.html">Changelog</a></nav>
    <a href="https://github.com/hugocxl/tab">GitHub</a>
    <button class="ds-theme" type="button" data-ds-theme aria-label="Switch theme">◐</button>
  </header>
  <main>
    <article class="ds-column ds-opening">
      <section class="ds-hero">
        <p class="ds-eyebrow">Tab</p>
        <h1>Everything side by side in one <span class="ds-accent">native workspace.</span></h1>
        <p>Tab is a terminal multiplexer for the Mac.</p>
        <p class="ds-actions"><a class="ds-button" href="#">Download for macOS</a><a class="ds-more" href="docs.html">Read the docs</a></p>
      </section>
      <section class="ds-section"><h2>Four panes</h2><p>Lead in ink. <span class="ds-muted">Detail in muted.</span></p></section>
    </article>
  </main>
  <footer class="ds-footer">
    <ul><li>© 2026 Hugo Corta</li></ul>
    <ul><li><a href="https://github.com/hugocxl">GitHub</a></li><li><a href="https://www.npmjs.com/~hugocxl">npm</a></li></ul>
  </footer>
</body>
```

For one width throughout (masthead, prose, wide blocks, tiles and footer all at `--ds-container`, 45rem), use `<body class="ds" data-layout="contained">`; [examples/contained.html](examples/contained.html) shows it.

`theme.js` goes in `<head>` as a classic script: it applies the stored or system theme before paint and makes any `[data-ds-theme]` button toggle it. `design.js` (optional) adds the masthead hairline on scroll and `.ds-code` copy buttons. Without JavaScript the page still follows `prefers-color-scheme`.

## Tailwind v4

```css
@import "tailwindcss";
@import "@hugocxl/design/tailwind.css"; /* tokens + @theme */
@import "@hugocxl/design/css";          /* optional: the ds-* classes */
```

```html
<p class="bg-canvas text-muted font-sans text-lead p-space-4 rounded-media max-w-measure">…</p>
```

Theme keys: `--color-{canvas,ink,muted,faint,rule,surface,edge,accent,accent-text,action,on-action,material}`, `--font-{sans,mono}`, `--text-{display,title,heading,lead,reading,small,control,label,code}`, `--spacing-space-{1..10}`, `--spacing-{target,bar}`, `--radius-{control,media,pill}`, `--container-{measure,wide,container}`. The `dark:` variant matches `[data-theme=dark]`.

## React

```jsx
import '@hugocxl/design/css';
import { Page, Masthead, Hero, Section, Button, Figure, Footer, themeScript } from '@hugocxl/design/react';

// In <head>: <script dangerouslySetInnerHTML={{ __html: themeScript }} />
export default () => (
  <Page
    masthead={<Masthead wordmark="Tab" links={[{ label: 'Docs', href: '/docs' }]} pageLink={{ label: 'GitHub', href: 'https://github.com/hugocxl/tab' }} />}
    footer={<Footer />}
  >
    <Hero
      eyebrow="Tab"
      title={<>Side by side in one <span className="ds-accent">native workspace.</span></>}
      lead="Tab is a terminal multiplexer for the Mac."
      actions={<><Button href="/download">Download for macOS</Button><Button variant="more" href="/docs">Read the docs</Button></>}
    />
    <Figure src="/tab.png" alt="A Tab workspace" width={1920} height={1080} caption="Fig. 01 / A Tab workspace" />
    <Section id="panes" title="Four panes">
      <p>Lead in ink. <span className="ds-muted">Detail in muted.</span></p>
    </Section>
  </Page>
);
```

Also exported: `Title`, `Grid`, `Index`, `ThemeToggle`, `getTheme`, `setTheme`. `react` is an optional peer dependency.

## Tokens

```js
import { tokens, vars } from '@hugocxl/design/tokens'; // also @hugocxl/design/tokens.json and tokens.css
tokens.color.dark.canvas; // '#151515'
vars['color.ink'];        // 'var(--ds-ink)'
```

## Develop

```sh
npm install
npm test      # builds dist/ and runs the checks
open examples/index.html
```

Releases publish to npm from GitHub Actions when the version in `package.json` changes on `main`.

## License

MIT
