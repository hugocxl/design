// The single source of every value in @hugocxl/design. scripts/build.mjs turns this into
// dist/tokens.css, dist/tokens.js, dist/tokens.json, dist/tokens.d.ts and dist/tailwind.css.
// Each key becomes a --ds-* custom property; see `cssName` below for the mapping.

export const color = {
  // A pale page, ink #151515 and its greys (64% muted, 36% faint, 8% rules), one orange accent.
  light: {
    canvas: '#f8f8f8',
    ink: '#151515',
    muted: '#151515a3',
    faint: '#1515155c',
    rule: '#15151514',
    surface: '#ffffffcc',
    edge: '#ffffff',
    accent: '#f56300',
    'accent-text': '#f56300',
    action: '#151515',
    'on-action': '#ffffff',
    material: '#f8f8f8cc',
    band: '#ffffff',
  },
  dark: {
    canvas: '#151515',
    ink: '#ffffff',
    muted: '#ffffffc9',
    faint: '#ffffff80',
    rule: '#ffffff14',
    surface: '#ffffff0a',
    edge: '#ffffff0a',
    accent: '#f56300',
    'accent-text': '#f56300',
    action: '#ffffff',
    'on-action': '#151515',
    material: '#151515cc',
    band: '#000000',
  },
};

// The system UI font for every word; the system monospace for code. No font files.
export const font = {
  sans: 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
  mono: 'ui-monospace, SFMono-Regular, Menlo, monospace',
};

export const size = {
  reading: '1rem',
  display: 'clamp(2.25rem, calc(1.5rem + 3vw), 3.5rem)',
  title: '2rem',
  heading: '1.25rem',
  lead: '1.125rem',
  small: '.875rem',
  control: '.9375rem',
  label: '.875rem',
  code: '.875rem',
  // Showcase pages (data-layout="showcase") only.
  hero: 'clamp(2.75rem, calc(1.25rem + 5.5vw), 5rem)',
  statement: 'clamp(2.25rem, calc(1.25rem + 3.25vw), 3.5rem)',
  intro: 'clamp(1.125rem, calc(1rem + .4vw), 1.3125rem)',
  tile: '1.5rem',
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
  control: '8px',
  media: '12px',
  tile: '28px',
  pill: '999px',
};

export const layout = {
  target: '40px',
  bar: '3.25rem',
  measure: '40rem',
  wide: '51.25rem',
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
