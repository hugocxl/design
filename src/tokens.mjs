// The single source of every value in @hugocxl/design. scripts/build.mjs turns this into
// dist/tokens.css, dist/tokens.js, dist/tokens.json, dist/tokens.d.ts and dist/tailwind.css.
// Each key becomes a --ds-* custom property; see `cssName` below for the mapping.

export const color = {
  // Light and dark. Neutral greys around one ink; text hierarchy is two tones: ink for the point,
  // muted (ink mixed 58% into the canvas) for what follows. Faint is a third, quieter grey for
  // section labels, on the canvas only. Surface is the card on the canvas. The blue glow and the
  // orange ember are the same in both themes; the inverse colors swap between them. Every grey that carries words holds 4.5:1 on the
  // grounds it sits on; scripts/contrast.mjs checks it, so change these with that script.
  light: {
    canvas: '#ffffff',
    ink: '#0e0e0e',
    muted: '#696969',
    faint: '#767676',
    rule: '#0e0e0e1f',
    surface: '#f2f2f1',
    edge: '#0e0e0e14',
    accent: '#0077e0',
    'accent-text': '#0068c4',
    action: '#0e0e0e',
    'on-action': '#ffffff',
    material: '#ffffffd9',
    'glow-a': '#5cb8ff',
    'glow-b': '#2a2f8f',
    'glow-c': '#0058c4',
    'glow-base': '#0077e0',
    'ember-a': '#ff9640',
    'ember-b': '#8f2a1a',
    'ember-c': '#d9480f',
    'ember-base': '#e2580a',
    // Pastel tones (data-tone="aurora" | "meadow" | "peach"), the same in both themes, with dark text.
    'aurora-a': '#7d8eee',
    'aurora-b': '#c4aaf3',
    'aurora-c': '#d991cf',
    'aurora-d': '#ea6e4f',
    'aurora-base': '#9b9cf0',
    'meadow-a': '#7ccfd0',
    'meadow-b': '#cfe8a8',
    'meadow-c': '#8fc2ec',
    'meadow-d': '#f2d48a',
    'meadow-base': '#a6dccb',
    'peach-a': '#fbd3a6',
    'peach-b': '#f19aa9',
    'peach-c': '#f7c98a',
    'peach-d': '#e7799a',
    'peach-base': '#f6b9a0',
    // Night: the fixed dark of the words on pastel cards and on the pills of gradient cards, the
    // same in both themes.
    night: '#0a0a0a',
    'night-ink': '#f0f0f0',
    'night-muted': '#808080',
    // The inverted card (data-tone="ink"): the opposite of the theme, a black card with light words here.
    inverse: '#0a0a0a',
    'inverse-ink': '#f0f0f0',
    'inverse-muted': '#808080',
    'inverse-faint': '#7b7b7b',
    'inverse-accent': '#0090ff',
    'inverse-accent-text': '#33a6ff',
  },
  dark: {
    canvas: '#0e0e0e',
    ink: '#f0f0f0',
    muted: '#8a8a8a',
    faint: '#7b7b7b',
    rule: '#f0f0f024',
    surface: '#181818',
    edge: '#f0f0f012',
    accent: '#0090ff',
    'accent-text': '#33a6ff',
    action: '#f0f0f0',
    'on-action': '#0e0e0e',
    material: '#0e0e0ed9',
    'glow-a': '#5cb8ff',
    'glow-b': '#2a2f8f',
    'glow-c': '#0058c4',
    'glow-base': '#0077e0',
    'ember-a': '#ff9640',
    'ember-b': '#8f2a1a',
    'ember-c': '#d9480f',
    'ember-base': '#e2580a',
    // Pastel tones (data-tone="aurora" | "meadow" | "peach"), the same in both themes, with dark text.
    'aurora-a': '#7d8eee',
    'aurora-b': '#c4aaf3',
    'aurora-c': '#d991cf',
    'aurora-d': '#ea6e4f',
    'aurora-base': '#9b9cf0',
    'meadow-a': '#7ccfd0',
    'meadow-b': '#cfe8a8',
    'meadow-c': '#8fc2ec',
    'meadow-d': '#f2d48a',
    'meadow-base': '#a6dccb',
    'peach-a': '#fbd3a6',
    'peach-b': '#f19aa9',
    'peach-c': '#f7c98a',
    'peach-d': '#e7799a',
    'peach-base': '#f6b9a0',
    // Night: the fixed dark of the words on pastel cards and on the pills of gradient cards, the
    // same in both themes.
    night: '#0a0a0a',
    'night-ink': '#f0f0f0',
    'night-muted': '#808080',
    // The inverted card (data-tone="ink"): the opposite of the theme, a white card with dark words here.
    inverse: '#ffffff',
    'inverse-ink': '#0e0e0e',
    'inverse-muted': '#696969',
    'inverse-faint': '#767676',
    'inverse-accent': '#0077e0',
    'inverse-accent-text': '#0068c4',
  },
};

// The system UI font for every word; the system monospace for code. No font files.
export const font = {
  sans: 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
  mono: 'ui-monospace, SFMono-Regular, Menlo, monospace',
};

export const size = {
  // One fluid text size carries almost everything: prose, leads, section labels and the words in
  // cards (about 17px on a phone, 21px at 1440px, at most 24.6px). The rest derive from it.
  prose: 'min(calc(.36vw + 1rem), 1.54rem)',
  lead: 'min(calc(.36vw + 1rem), 1.54rem)',
  heading: 'min(calc(.36vw + 1rem), 1.54rem)',
  display: 'clamp(2.125rem, calc(1.25rem + 2.4vw), 3rem)',
  title: 'max(calc(var(--ds-size-prose) * 1.4), min(calc(1.5vw + .5rem), 2.75rem))',
  panel: 'calc(var(--ds-size-prose) * 1.3)',
  body: 'calc(var(--ds-size-prose) * .82)',
  reading: '1rem',
  small: '.875rem',
  control: '1rem',
  label: '.8125rem',
  code: '.8125rem',
};

export const space = {
  1: '.25rem',
  2: '.5rem',
  3: '.75rem',
  4: '1rem',
  5: '1.25rem',
  6: '2rem',
  7: '2.5rem',
  8: '3.5rem',
  9: '5rem',
  10: '8rem',
};

export const radius = {
  control: '.75rem',
  media: '1.375rem',
  pill: '999px',
};

export const layout = {
  target: '40px',
  bar: '4rem',
  measure: '37rem',
  wide: '62rem',
  // data-layout="contained": one width for the masthead, prose, wide blocks, tiles and footer.
  container: '45rem',
  // Cards: 6px apart and 6px from the window's edge, up to --ds-cards wide, words inset by --ds-inset.
  gap: '.375rem',
  inset: 'clamp(1.5rem, 4.5vw, 4rem)',
  cards: '84rem',
};

export const motion = {
  ease: '160ms cubic-bezier(.25, .1, .25, 1)',
};

export const tokens = { color, font, size, space, radius, layout, motion };

// group + key -> custom property name.
export function cssName(group, key) {
  if (group === 'color' || group === 'font' || group === 'layout' || group === 'motion') return `--ds-${key}`;
  return `--ds-${group}-${key}`;
}
