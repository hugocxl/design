// Run with `npm test` (builds first). Checks every export resolves, the CSS is well formed and
// self-consistent, and the React components render the documented classes.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { transform } from 'lightningcss';
import { audit, pairings, unpaired } from '../scripts/contrast.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const pkg = JSON.parse(readFileSync(join(root, 'package.json'), 'utf8'));
const read = file => readFileSync(join(root, file), 'utf8');

// Parse with Lightning CSS: syntax errors throw, invalid declarations come back as warnings.
function assertWellFormed(css, name) {
  const { warnings } = transform({ filename: name, code: Buffer.from(css), errorRecovery: true, targets: { safari: 17 << 16, chrome: 120 << 16 } });
  const real = warnings.filter(w => !/Unknown at rule: @(theme|custom-variant)/.test(w.message));
  assert.deepEqual(real.map(w => `${w.message} (line ${w.loc?.line})`), [], `${name} has CSS problems`);
  // CSS auto-closes blocks at the end of a file, so check the balance by hand.
  const bare = css.replace(/\/\*[\s\S]*?\*\//g, '').replace(/"[^"]*"|'[^']*'/g, '');
  assert.equal(bare.split('{').length, bare.split('}').length, `${name}: unbalanced braces`);
  assert.equal(bare.split('(').length, bare.split(')').length, `${name}: unbalanced parentheses`);
}

test('package.json is publishable', () => {
  assert.equal(pkg.name, '@hugocxl/design');
  assert.equal(pkg.publishConfig.access, 'public');
  assert.deepEqual(pkg.files, ['dist', 'skills', 'DESIGN.md', 'BRAND.md']);
  assert.equal(pkg.peerDependenciesMeta.react.optional, true);
});

test('every export points at a file', () => {
  for (const [key, target] of Object.entries(pkg.exports)) {
    const files = typeof target === 'string' ? [target] : Object.values(target);
    for (const file of files) assert.ok(existsSync(join(root, file)), `${key} -> ${file} is missing`);
  }
  for (const key of ['./css', './tokens.css', './tokens', './tailwind.css', './theme.js', './react']) {
    assert.ok(pkg.exports[key], `missing export ${key}`);
  }
});

test('the package resolves through its own exports', async () => {
  const require = createRequire(join(root, 'package.json'));
  for (const sub of ['css', 'tokens.css', 'tailwind.css', 'theme.js', 'design.js', 'tokens.json']) {
    assert.ok(existsSync(require.resolve(`@hugocxl/design/${sub}`)), sub);
  }
  const { tokens, vars } = await import('@hugocxl/design/tokens');
  assert.equal(tokens.color.light.canvas, '#ffffff');
  assert.equal(tokens.color.dark.canvas, '#0e0e0e');
  assert.notEqual(tokens.color.light.ink, tokens.color.dark.ink);
  assert.equal(tokens.color.dark.accent, '#0090ff');
  assert.match(tokens.font.sans, /^system-ui/);
  assert.match(tokens.font.mono, /^ui-monospace/);
  assert.equal(vars['color.ink'], 'var(--ds-ink)');
  assert.deepEqual(Object.keys(tokens.color.light), Object.keys(tokens.color.dark));
});

test('CSS files are well formed', () => {
  for (const file of ['dist/design.css', 'dist/tokens.css', 'dist/tailwind.css']) assertWellFormed(read(file), file);
});

test('design.css defines every custom property it uses, light and dark', () => {
  const css = read('dist/design.css');
  const defined = new Set([...css.matchAll(/(--ds-[\w-]+)\s*:/g)].map(m => m[1]));
  const used = new Set([...css.matchAll(/var\((--ds-[\w-]+)/g)].map(m => m[1]));
  for (const name of used) assert.ok(defined.has(name), `${name} is used but never defined`);
  assert.match(css, /@media \(prefers-color-scheme: dark\)/);
  assert.match(css, /:root\[data-theme=dark\]/);
});

test('no custom fonts, sounds or app-only pieces', () => {
  const css = read('dist/design.css');
  assert.doesNotMatch(css, /@font-face|url\(/);
  for (const gone of ['ds-sound', 'ds-menu', 'ds-pager', 'ds-input', 'data-layout=field', 'Allo']) assert.ok(!css.includes(gone), gone);
});

test('design.css ships the documented class vocabulary', () => {
  const css = read('dist/design.css');
  const classes = ['ds', 'ds-masthead', 'ds-wordmark', 'ds-theme', 'ds-hero', 'ds-eyebrow', 'ds-accent', 'ds-actions',
    'ds-button', 'ds-more', 'ds-wide', 'ds-media', 'ds-caption', 'ds-label', 'ds-section', 'ds-muted', 'ds-column',
    'ds-opening', 'ds-title', 'ds-meta', 'ds-index', 'ds-grid', 'ds-split', 'ds-panel', 'ds-icons', 'ds-gallery', 'ds-rows', 'ds-list', 'ds-shelf', 'ds-bento', 'ds-tile', 'ds-features', 'ds-cta', 'ds-mono', 'ds-table', 'ds-table-scroll', 'ds-code', 'ds-footer',
    'ds-icon', 'ds-vector', 'ds-visually-hidden', 'ds-points', 'ds-options', 'ds-footnote', 'ds-chip'];
  for (const name of classes) assert.match(css, new RegExp(`\\.${name}(?![\\w-])`), name);
});

test('tailwind.css maps the tokens into a Tailwind v4 theme', () => {
  const css = read('dist/tailwind.css');
  assert.match(css, /@theme inline \{/);
  for (const name of ['--color-canvas', '--color-ink', '--color-accent', '--font-sans', '--font-mono', '--text-display', '--spacing-space-4', '--radius-media', '--container-measure', '--container-wide', '--container-container']) {
    assert.ok(css.includes(`${name}:`), name);
  }
});

test('React components render the ds-* markup', async () => {
  const { renderToStaticMarkup } = await import('react-dom/server');
  const { createElement: h } = await import('react');
  const ui = await import('@hugocxl/design/react');
  for (const name of ['Page', 'Masthead', 'Hero', 'Title', 'Section', 'Button', 'Figure', 'Grid', 'Index', 'Footer', 'ThemeToggle']) {
    assert.equal(typeof ui[name], 'function', name);
  }
  assert.equal(typeof ui.themeScript, 'string');
  new Function(ui.themeScript); // parses

  const html = renderToStaticMarkup(h(ui.Page, {
    masthead: h(ui.Masthead, { wordmark: 'Tab', links: [{ label: 'Docs', href: 'docs.html' }], pageLink: { label: 'GitHub', href: '#' } }),
    footer: h(ui.Footer),
  },
  h(ui.Hero, { eyebrow: 'Tab', title: 'Hello', lead: 'Lead', actions: [h(ui.Button, { key: 1, href: '#' }, 'Download'), h(ui.Button, { key: 2, href: '#', variant: 'more' }, 'Docs')] }),
  h(ui.Figure, { src: 'a.png', alt: 'A', caption: 'Fig. 01 / A' }),
  h(ui.Section, { id: 's', title: 'Section' }, h('p', null, 'Body')),
  h(ui.Index, { items: [{ label: '3 Dec 2026', title: '0.1.0', description: 'First.' }] }),
  h(ui.Grid, { columns: 2, items: [{ title: 'One' }, { title: 'Two' }] })));

  for (const needle of ['class="ds"', 'data-layout="plain"', 'class="ds-masthead"', 'class="ds-wordmark"', 'aria-label="Main"',
    'class="ds-theme"', 'class="ds-column ds-opening"', 'class="ds-hero"', 'class="ds-eyebrow"', 'class="ds-actions"',
    'class="ds-button"', 'class="ds-more"', 'class="ds-wide"', 'class="ds-media"', 'class="ds-caption"', 'class="ds-label"',
    'class="ds-section"', 'class="ds-index"', 'class="ds-grid" data-columns="2"', 'class="ds-footer"', 'Hugo Corta']) {
    assert.ok(html.includes(needle), `missing ${needle}`);
  }
  assert.ok(renderToStaticMarkup(h(ui.Page, { layout: 'contained' })).includes('data-layout="contained"'));
  // Index entries are h3 unless the list follows the page's h1, as on a changelog.
  const entry = { label: '3 Dec 2026', title: '0.1.0' };
  assert.ok(renderToStaticMarkup(h(ui.Index, { items: [entry] })).includes('<h3>0.1.0</h3>'));
  assert.ok(renderToStaticMarkup(h(ui.Index, { level: 2, items: [entry] })).includes('<h2>0.1.0</h2>'));
  assert.ok(renderToStaticMarkup(h(ui.Grid, { items: [{ title: 'One' }] })).includes('<h3>One</h3>'));
  assert.ok(renderToStaticMarkup(h(ui.Grid, { level: 2, items: [{ title: 'One' }] })).includes('<h2>One</h2>'));
});

test('the example pages only use classes design.css defines', () => {
  const css = read('dist/design.css');
  for (const file of ['examples/index.html', 'examples/contained.html']) {
    const html = read(file);
    const used = new Set([...html.matchAll(/class="([^"]+)"/g)].flatMap(m => m[1].split(/\s+/)).filter(c => c.startsWith('ds')));
    for (const name of used) assert.match(css, new RegExp(`\\.${name}(?![\\w-])`), `${name} used by ${file} but not defined`);
  }
});

test('the contained layout gives every block one width, --ds-container', async () => {
  const { tokens } = await import('@hugocxl/design/tokens');
  assert.equal(tokens.layout.container, '45rem');
  const css = read('dist/design.css');
  assert.match(css, /--ds-container: 45rem;/);
  // Wins over the tile page's wider measure, which comes later in the file.
  assert.match(css, /\.ds\[data-layout="contained"\]:has\(\.ds-bento\) \{\s*--ds-measure: var\(--ds-container\);\s*--ds-wide: var\(--ds-container\);/);
  assert.match(css, /\.ds\[data-layout="contained"\] \.ds-masthead \{ padding-inline: [^}]*var\(--ds-container\)/);
  assert.match(css, /\.ds\[data-layout="contained"\] \.ds-bento \{\s*--ds-bento: min\(100%, var\(--ds-container\)\);/);
});

test('every pairing of words or a control with its ground holds WCAG AA', () => {
  const rows = audit();
  assert.ok(rows.length > 200, 'the audit found the themes and the card tones');
  const failed = rows.filter(row => !row.pass && !row.open);
  assert.deepEqual(failed.map(row => `${row.context}: ${row.what}, ${row.color} on ${row.ground} (${row.on}) is ${row.ratio.toFixed(2)}, needs ${row.min}`), []);
  // A colour design.css declares must be in the audit, so a new one cannot ship unchecked.
  const css = read('src/design.css').replace(/\/\*[\s\S]*?\*\//g, '');
  const declared = new Set([...css.matchAll(/[;{\s](?:outline-)?color:\s*([^;}]+?)\s*[;}]/g)].map(m => m[1]));
  const known = new Set([...pairings.map(pairing => pairing.color), ...unpaired]);
  for (const value of declared) assert.ok(known.has(value), `color: ${value} is not in scripts/contrast.mjs`);
});

test('feature cards: the fragment and the headline section', () => {
  const css = read('dist/design.css').replace(/\/\*[\s\S]*?\*\//g, '');
  assert.match(css, /\.ds-tile\[data-kind="feature"\] > figure:first-child:not\(:only-child\) \{[^}]*mask-image:/);
  assert.match(css, /\.ds-tile\[data-kind="feature"\]\[data-anchor="right"\] \{ --ds-fade: to left \}/);
  assert.match(css, /\.ds-section\[data-kind="headline"\] > h2 \{[^}]*font-size: var\(--ds-size-title\)/);
});

test('a page can lock its theme', () => {
  assert.match(read('dist/design.css'), /:root\[data-theme-lock\] \.ds-theme \{ display: none \}/);
  // The script keeps the locked theme, whatever the system and the stored choice, and ignores the button.
  const store = { 'ds-theme': 'light' };
  const listeners = {};
  const root = { dataset: { themeLock: 'dark' } };
  const document = { documentElement: root, addEventListener: (type, fn) => { listeners[type] = fn; } };
  const window = { matchMedia: () => ({ matches: false, addEventListener() {} }) };
  const localStorage = { getItem: key => store[key] ?? null, setItem: (key, value) => { store[key] = value; } };
  new Function('document', 'window', 'localStorage', read('dist/theme.js'))(document, window, localStorage);
  assert.equal(root.dataset.theme, 'dark');
  listeners.click({ target: { closest: () => ({}) } });
  assert.equal(root.dataset.theme, 'dark');
  assert.equal(store['ds-theme'], 'light');
});

test('the ink card is the opposite of the theme', async () => {
  const { tokens } = await import('@hugocxl/design/tokens');
  const { light, dark } = tokens.color;
  // A black card with light words in the light theme, a white card with dark words in the dark one.
  assert.equal(light.inverse, '#0a0a0a');
  assert.equal(dark.inverse, '#ffffff');
  for (const key of ['inverse', 'inverse-ink', 'inverse-muted', 'inverse-faint', 'inverse-accent', 'inverse-accent-text']) {
    assert.notEqual(light[key], dark[key], `${key} must differ between the themes`);
  }
  const css = read('dist/design.css').replace(/\/\*[\s\S]*?\*\//g, '');
  const [, rule] = css.match(/\n:is\(\.ds-panel, \.ds-tile\)\[data-tone="ink"\] \{([^}]*)\}/);
  assert.match(rule, /background: var\(--ds-inverse\);/);
  assert.match(rule, /color: var\(--ds-inverse-ink\);/);
  for (const name of ['--ds-ink', '--ds-muted', '--ds-faint', '--ds-rule', '--ds-surface', '--ds-accent', '--ds-accent-text', '--ds-action', '--ds-on-action']) {
    assert.match(rule, new RegExp(`${name}: [^;]*--ds-inverse`), `${name} follows the inverted palette`);
  }
  assert.doesNotMatch(rule, /night|border/);
  // color-scheme flips with the theme, under the same selectors tokens.css uses.
  assert.match(rule, /color-scheme: dark/);
  assert.match(css, /:root:not\(\[data-theme=light\]\) :is\(\.ds-panel, \.ds-tile\)\[data-tone="ink"\] \{ color-scheme: light \}/);
  assert.match(css, /:root\[data-theme=dark\] :is\(\.ds-panel, \.ds-tile\)\[data-tone="ink"\] \{ color-scheme: light \}/);
  // Audited as its own context in each theme, and against the page.
  const rows = audit();
  for (const theme of ['light', 'dark']) {
    assert.ok(rows.filter(row => row.context === `${theme}, ink card`).length >= 12, `${theme} ink card`);
    const page = rows.filter(row => row.context === theme && row.what === 'Ink card against the page');
    assert.equal(page.length, 2);
    for (const row of page) assert.ok(row.ratio > 15, `${theme}: the ink card reads as the page`);
  }
});

test('list titles take h2 or h3, so no recipe forces a skipped heading level', () => {
  const css = read('dist/design.css').replace(/\/\*[\s\S]*?\*\//g, '');
  for (const list of ['ds-points', 'ds-grid', 'ds-features', 'ds-index']) {
    assert.match(css, new RegExp(`\\.ds \\.${list} :is\\(h2, h3\\) \\{[^}]*max-width: none`), list);
    assert.doesNotMatch(css, new RegExp(`\\.${list}[^{,]* h3[ {]`), `${list} styles h3 alone`);
  }
});

test('points and options under a text section keep their space above', () => {
  const css = read('dist/design.css').replace(/\/\*[\s\S]*?\*\//g, '');
  // The lists reset their margin in a later rule of one class, so the section rule needs two.
  assert.match(css, /\.ds-section > :is\(\.ds-points, \.ds-options\) \{ margin-top: var\(--ds-space-6\) \}/);
  for (const list of ['ds-points', 'ds-options']) assert.match(css, new RegExp(`\\.${list} \\{[^}]*margin: 0`), list);
  // No section rule may set a margin through :where on the child itself: a later one-class reset would win.
  assert.doesNotMatch(css, /\.ds-section > :where\([^)]*\) \{[^}]*margin/);
});
