#!/usr/bin/env node
// Computes the WCAG 2 contrast ratio of every text and control colour pairing design.css ships, in
// light and dark and inside every card tone. The ink card is the opposite of the theme, so it is
// audited once as a black card (light) and once as a white card (dark), and against the page. `node scripts/contrast.mjs` prints the pairings
// under their minimum (`--all` prints every one) and exits 1 when one is not listed as open;
// test/build.test.mjs runs the same audit.
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { color as themes } from '../src/tokens.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

// AA: 4.5 for text, 3 for large text and for the parts of a control. Only the display and title
// sizes are always large (24px or more); prose and card headings are not, so they are held to 4.5.
const TEXT = 4.5;
const UI = 3;

// ─── Colours ─────────────────────────────────────────────────────────────
function split(args) {
  const parts = [];
  let depth = 0, start = 0;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '(') depth++;
    else if (args[i] === ')') depth--;
    else if (args[i] === ',' && depth === 0) { parts.push(args.slice(start, i)); start = i + 1; }
  }
  return [...parts, args.slice(start)].map(part => part.trim());
}

// Resolves a CSS colour (hex, rgb(), var(--ds-*), color-mix(in srgb, …), transparent) against a
// map of custom properties, to { r, g, b, a } with channels 0–255 and alpha 0–1.
export function resolve(value, vars) {
  const v = value.trim();
  if (v === 'transparent') return { r: 0, g: 0, b: 0, a: 0 };
  if (v.startsWith('#')) {
    const hex = v.length < 6 ? [...v.slice(1)].map(c => c + c).join('') : v.slice(1);
    const n = i => parseInt(hex.slice(i, i + 2), 16);
    return { r: n(0), g: n(2), b: n(4), a: hex.length === 8 ? n(6) / 255 : 1 };
  }
  const inner = v.slice(v.indexOf('(') + 1, -1);
  if (v.startsWith('var(')) {
    const name = inner.trim();
    if (!(name in vars)) throw new Error(`${name} is not defined`);
    return resolve(vars[name], vars);
  }
  if (v.startsWith('rgb(')) {
    const [r, g, b, a = 1] = inner.split(/[\s/]+/).filter(Boolean).map(Number);
    return { r, g, b, a };
  }
  if (v.startsWith('color-mix(')) {
    const [, first, second] = split(inner);
    const [, expr, percent] = first.match(/^(.*?)\s+([\d.]+)%$/);
    const p = Number(percent) / 100;
    const x = resolve(expr, vars), y = resolve(second, vars);
    const a = x.a * p + y.a * (1 - p);
    const mix = k => a ? (x[k] * x.a * p + y[k] * y.a * (1 - p)) / a : 0;
    return { r: mix('r'), g: mix('g'), b: mix('b'), a };
  }
  throw new Error(`Cannot read the colour ${value}`);
}

export const over = (top, under) => {
  const mix = k => top[k] * top.a + under[k] * (1 - top.a);
  return { r: mix('r'), g: mix('g'), b: mix('b'), a: 1 };
};

const luminance = ({ r, g, b }) => {
  const lin = c => (c /= 255) <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4;
  return .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b);
};

export function ratio(x, y) {
  const [hi, lo] = [luminance(x), luminance(y)].sort((a, b) => b - a);
  return (hi + .05) / (lo + .05);
}

export const hex = ({ r, g, b }) => `#${[r, g, b].map(c => Math.round(c).toString(16).padStart(2, '0')).join('')}`;

// ─── Where words sit ─────────────────────────────────────────────────────
// A context is a theme, or a theme and a card tone: the custom properties in force there and the
// backgrounds words can land on. A gradient counts as each of its colours, so the lightest and
// the darkest corner are both covered.
const css = () => readFileSync(join(root, 'src/design.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
const blocks = source => [...source.matchAll(/([^{}]+)\{([^{}]*)\}/g)].map(m => [m[1].trim(), m[2]]);
const declarations = body => body.split(';').map(d => d.trim()).filter(Boolean).map(d => [d.slice(0, d.indexOf(':')).trim(), d.slice(d.indexOf(':') + 1).trim()]);

export function contexts(source = css()) {
  // The rules that set a tone on the card itself: :is(.ds-panel, .ds-tile)[data-tone="…"].
  const toneRules = blocks(source).filter(([selector]) => /^:is\(\.ds-panel, \.ds-tile\)(\[data-tone="\w+"\]|:is\([^)]*\))$/.test(selector));
  const tones = [...new Set(toneRules.flatMap(([selector]) => [...selector.matchAll(/data-tone="(\w+)"/g)].map(m => m[1])))];
  const list = [];
  for (const [theme, values] of Object.entries(themes)) {
    const base = Object.fromEntries(Object.entries(values).map(([key, value]) => [`--ds-${key}`, value]));
    list.push({ name: theme, theme, tone: null, vars: base, grounds: ['var(--ds-canvas)', 'var(--ds-surface)'] });
    for (const tone of tones) {
      const vars = { ...base };
      let grounds = [];
      for (const [selector, body] of toneRules) {
        if (!selector.includes(`"${tone}"`)) continue;
        for (const [property, value] of declarations(body)) {
          if (property.startsWith('--ds-')) vars[property] = value;
          if (property === 'background') grounds = value.match(/var\(--ds-[\w-]+\)/g);
        }
      }
      list.push({ name: `${theme}, ${tone} card`, theme, tone, vars, grounds });
    }
  }
  return list;
}

// ─── The pairings ────────────────────────────────────────────────────────
// `color` is the value design.css declares. `on` is a translucent background of the element
// itself, laid over each ground. `ground` replaces the grounds when the element sits on one fixed
// colour. `tones` limits a pairing to the page (null) or to some tones; without it, everywhere.
const ink60 = 'color-mix(in srgb, var(--ds-ink) 60%, transparent)';
const gradients = ['glow', 'ember'];
const pastels = ['aurora', 'meadow', 'peach'];
export const pairings = [
  { what: 'Text, headings, links', color: 'var(--ds-ink)', min: TEXT },
  { what: 'Muted text, labels, footer', color: 'var(--ds-muted)', min: TEXT },
  { what: 'Soft second line of a headline', color: ink60, min: TEXT, tones: [null, 'ink', ...gradients] },
  { what: 'Soft second line of a headline', color: 'var(--ds-muted)', min: TEXT, tones: pastels },
  { what: 'Muted detail on the current option row', color: 'var(--ds-muted)', on: 'color-mix(in srgb, var(--ds-ink) 4%, transparent)', min: TEXT },
  { what: 'Main pill', color: 'var(--ds-on-action)', ground: 'var(--ds-action)', min: TEXT },
  // Faint is for the canvas only: sections and the eyebrow never sit on a card.
  { what: 'Section label, eyebrow', color: 'var(--ds-faint)', ground: 'var(--ds-canvas)', min: TEXT, tones: [null] },
  // The accent phrase is for the canvas, a plain card or an ink card.
  { what: 'Accent phrase', color: 'var(--ds-accent-text)', min: TEXT, tones: [null, 'ink'] },
  { what: 'Soft pill', color: 'color-mix(in srgb, var(--ds-ink) 72%, transparent)', on: 'color-mix(in srgb, var(--ds-ink) 6%, transparent)', min: TEXT, tones: [null, 'ink'] },
  { what: 'Soft pill', color: 'var(--ds-night)', on: 'rgb(255 255 255 / .92)', min: TEXT, tones: gradients },
  { what: 'Soft pill', color: 'var(--ds-night)', on: 'rgb(255 255 255 / .45)', min: TEXT, tones: pastels },
  { what: 'Copy button of a code block', color: 'color-mix(in srgb, var(--ds-ink) 72%, transparent)', on: 'var(--ds-rule)', ground: 'var(--ds-surface)', min: TEXT, tones: [null, 'ink'] },
  { what: 'Focus ring', color: 'var(--ds-accent)', min: UI, tones: [null, 'ink'] },
  { what: 'Focus ring', color: 'var(--ds-ink)', min: UI, tones: [...gradients, ...pastels] },
  // The ink card: it must stand out from the page and from the plain cards beside it in both
  // themes, and what a card can hold (a faint detail, a code block) must read on it.
  { what: 'Ink card against the page', color: 'var(--ds-inverse)', min: UI, tones: [null] },
  { what: 'Faint detail', color: 'var(--ds-faint)', min: TEXT, tones: ['ink'] },
  { what: 'Words on a surface in the card, code', color: 'var(--ds-ink)', ground: 'var(--ds-surface)', min: TEXT, tones: ['ink'] },
  { what: 'Muted text on a surface in the card', color: 'var(--ds-muted)', ground: 'var(--ds-surface)', min: TEXT, tones: ['ink'] },
];

// Declared colours the audit cannot or need not pair: inherited ones, the caption over a picture
// (the picture decides), and the tone rules' own `color`, which repeat that tone's --ds-ink.
export const unpaired = ['inherit', 'rgb(255 255 255 / .86)', '#fff', 'var(--ds-inverse-ink)'];

// Open: white words on the glow and ember gradients do not hold AA on the lighter colours, and no
// small change fixes that (the light corner would have to go). They are reported, not failed,
// until the gradients are redrawn.
export const open = gradients;

export function audit(source = css()) {
  const rows = [];
  for (const context of contexts(source)) {
    for (const pairing of pairings) {
      if (pairing.tones && !pairing.tones.includes(context.tone)) continue;
      for (const ground of pairing.ground ? [pairing.ground] : context.grounds) {
        let back = resolve(ground, context.vars);
        if (pairing.on) back = over(resolve(pairing.on, context.vars), back);
        const fore = over(resolve(pairing.color, context.vars), back);
        const value = ratio(fore, back);
        const pass = value >= pairing.min;
        rows.push({ context: context.name, what: pairing.what, color: hex(fore), ground: hex(back), on: ground.replace(/var\(--ds-([\w-]+)\)/, '$1'), ratio: value, min: pairing.min, pass, open: !pass && open.includes(context.tone) });
      }
    }
  }
  return rows;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const rows = audit();
  const all = process.argv.includes('--all');
  const failed = rows.filter(row => !row.pass && !row.open);
  const known = rows.filter(row => row.open);
  for (const row of all ? rows : [...failed, ...known]) {
    console.log(`${row.pass ? 'ok  ' : row.open ? 'open' : 'FAIL'} ${row.ratio.toFixed(2).padStart(5)} (min ${row.min})  ${row.context.padEnd(20)} ${row.what.padEnd(40)} ${row.color} on ${row.ground} (${row.on})`);
  }
  console.log(`${rows.length} pairings: ${failed.length} under the minimum, ${known.length} open (glow and ember cards).${all ? '' : ' Pass --all to list every one.'}`);
  process.exit(failed.length ? 1 : 0);
}
