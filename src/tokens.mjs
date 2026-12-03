// The single source of every value in @hugocxl/design. scripts/build.mjs turns this into
// dist/tokens.css, dist/tokens.js, dist/tokens.json, dist/tokens.d.ts and dist/tailwind.css.
// Each key becomes a --ds-* custom property; see `cssName` below for the mapping.

export const color = {
  // Dark only: near-black, warm white ink and its greys, one orange accent, and the four colors of
  // the soft glow. Light carries the same values so every theme resolves to the dark look.
  light: {
    canvas: '#111311',
    ink: '#f1f1ee',
    muted: '#8c8e89',
    faint: '#5e605c',
    rule: '#262826',
    surface: '#1a1c1a',
    edge: '#222422',
    accent: '#f56300',
    'accent-text': '#ff7a2e',
    action: '#efefec',
    'on-action': '#111311',
    material: '#111311cc',
    'glow-a': '#ff9a52',
    'glow-b': '#7a2a6e',
    'glow-c': '#a8321f',
    'glow-base': '#c4461f',
  },
  dark: {
    canvas: '#111311',
    ink: '#f1f1ee',
    muted: '#8c8e89',
    faint: '#5e605c',
    rule: '#262826',
    surface: '#1a1c1a',
    edge: '#222422',
    accent: '#f56300',
    'accent-text': '#ff7a2e',
    action: '#efefec',
    'on-action': '#111311',
    material: '#111311cc',
    'glow-a': '#ff9a52',
    'glow-b': '#7a2a6e',
    'glow-c': '#a8321f',
    'glow-base': '#c4461f',
  },
};

// The system UI font for every word; the system monospace for code. No font files.
export const font = {
  sans: 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
  mono: 'ui-monospace, SFMono-Regular, Menlo, monospace',
};

export const size = {
  reading: '1rem',
  display: 'clamp(2.25rem, calc(1.5rem + 2.4vw), 3.25rem)',
  title: '2.25rem',
  panel: 'clamp(1.625rem, calc(1.2rem + 1.3vw), 2.125rem)',
  heading: '1.25rem',
  prose: '1.25rem',
  lead: '1.25rem',
  small: '.9375rem',
  control: '1rem',
  label: '.8125rem',
  code: '.875rem',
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
  control: '1rem',
  media: '1.5rem',
  pill: '999px',
};

export const layout = {
  target: '40px',
  bar: '4rem',
  measure: '37rem',
  wide: '62rem',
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
