// @hugocxl/design React components: thin wrappers that render the ds-* markup of design.css.
// Import the stylesheet once (`import '@hugocxl/design/css'`) and put `themeScript` in <head>.
import { createElement as h, Fragment, useEffect, useRef } from 'react';

const cx = (...names) => names.filter(Boolean).join(' ');

// Inline this in <head> (before the page paints) to apply the stored or system theme.
export const themeScript = "(function(){try{var t=localStorage.getItem('ds-theme')}catch(e){}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')})()";

export function getTheme() {
  return document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
}

export function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  try { localStorage.setItem('ds-theme', theme); } catch {}
}

const ContrastIcon = () =>
  h('svg', { className: 'ds-icon', viewBox: '0 0 16 16', fill: 'none', 'aria-hidden': 'true' },
    h('path', { fill: 'currentColor', d: 'M1.48 8Q1.48 6.6739 1.9926 5.462Q2.4875 4.2918 3.3897 3.3897Q4.2918 2.4875 5.462 1.9926Q6.6739 1.48 8 1.48Q9.3261 1.48 10.538 1.9926Q11.7082 2.4875 12.6103 3.3897Q13.5125 4.2918 14.0074 5.462Q14.52 6.6739 14.52 8Q14.52 9.3261 14.0074 10.538Q13.5125 11.7082 12.6103 12.6103Q11.7082 13.5125 10.538 14.0074Q9.3261 14.52 8 14.52Q6.6739 14.52 5.462 14.0074Q4.2918 13.5125 3.3897 12.6103Q2.4875 11.7082 1.9926 10.538Q1.48 9.3261 1.48 8ZM2.52 8Q2.52 9.1152 2.9504 10.1329Q3.3663 11.1162 4.1251 11.8749Q4.8838 12.6337 5.8671 13.0496Q6.8847 13.48 8 13.48L8 2.52Q6.8848 2.52 5.8671 2.9504Q4.8838 3.3663 4.1251 4.1251Q3.3663 4.8838 2.9504 5.8671Q2.52 6.8848 2.52 8Z' }));

export function ThemeToggle({ label = 'Switch theme', children, className, ...rest }) {
  return h('button', {
    type: 'button',
    className: cx('ds-theme', className),
    'aria-label': label,
    onClick: () => setTheme(getTheme() === 'dark' ? 'light' : 'dark'),
    ...rest,
  }, children ?? h(ContrastIcon));
}

// The whole page: masthead, main > article.ds-column.ds-opening > children, footer.
export function Page({ masthead, footer, children, className, ...rest }) {
  return h('div', { className: cx('ds', className), 'data-layout': 'plain', ...rest },
    masthead,
    h('main', null, h('article', { className: 'ds-column ds-opening' }, children)),
    footer);
}

const NavLink = ({ label, href, icon, current }) =>
  h('a', { href, 'aria-current': current ? 'page' : undefined }, icon, label);

export function Masthead({ wordmark, href = '/', links = [], pageLink, theme = true, children, className, ...rest }) {
  const ref = useRef(null);
  useEffect(() => {
    const mark = () => ref.current?.toggleAttribute('data-scrolled', window.scrollY > 0);
    mark();
    window.addEventListener('scroll', mark, { passive: true });
    return () => window.removeEventListener('scroll', mark);
  }, []);
  return h('header', { ref, className: cx('ds-masthead', className), ...rest },
    h('a', { className: 'ds-wordmark', href }, wordmark),
    links.length ? h('nav', { 'aria-label': 'Main' }, links.map(link => h(NavLink, { key: link.href, ...link }))) : null,
    pageLink ? h('a', { href: pageLink.href }, pageLink.label) : null,
    children,
    theme ? h(ThemeToggle) : null);
}

export function Hero({ eyebrow, title, lead, actions, children, className, ...rest }) {
  return h('section', { className: cx('ds-hero', className), ...rest },
    eyebrow ? h('p', { className: 'ds-eyebrow' }, eyebrow) : null,
    h('h1', null, title),
    lead ? h('p', null, lead) : null,
    actions ? h('p', { className: 'ds-actions' }, actions) : null,
    children);
}

export function Title({ title, subtitle, meta, className, ...rest }) {
  return h(Fragment, null,
    h('hgroup', { className: cx('ds-title', className), ...rest },
      h('h1', null, title),
      subtitle ? h('p', null, subtitle) : null),
    meta?.length ? h('ul', { className: 'ds-meta' }, meta.map((item, i) => h('li', { key: i, className: 'ds-label' }, item))) : null);
}

export function Section({ title, children, className, ...rest }) {
  return h('section', { className: cx('ds-section', className), ...rest },
    title ? h('h2', null, title) : null,
    children);
}

export function Button({ variant = 'primary', href, icon, children, className, ...rest }) {
  const props = { className: cx(variant === 'more' ? 'ds-more' : 'ds-button', className), ...rest };
  if (href) return h('a', { href, ...props }, icon, children);
  return h('button', { type: 'button', ...props }, icon, children);
}

export function Figure({ src, alt = '', width, height, caption, wide = true, children, className, ...rest }) {
  return h('figure', { className: cx(wide && 'ds-wide', className), ...rest },
    h('div', { className: 'ds-media' }, children ?? h('img', { src, alt, width, height })),
    caption ? h('figcaption', { className: 'ds-caption' }, h('span', { className: 'ds-label' }, caption)) : null);
}

export function Grid({ columns = 3, items = [], className, ...rest }) {
  return h('ul', { className: cx('ds-grid', className), 'data-columns': String(columns), ...rest },
    items.map((item, i) => h('li', { key: item.key ?? i },
      item.visual,
      h('h3', null, item.href ? h('a', { href: item.href }, item.title) : item.title),
      item.description ? h('p', null, item.description) : null)));
}

// A bento: tiles of mixed sizes. span widens a tile (2 to 4 columns), rows: 2 makes it tall,
// tone: 'inverse' turns it to ink. A tile with href is one link; media fills its foot.
export function Bento({ items = [], className, ...rest }) {
  return h('ul', { className: cx('ds-bento', className), ...rest },
    items.map((item, i) => h('li', {
      key: item.key ?? i,
      id: item.id,
      'data-span': item.span > 1 ? String(item.span) : undefined,
      'data-rows': item.rows > 1 ? String(item.rows) : undefined,
      'data-tone': item.tone,
    },
      item.icon ? h('img', { className: 'ds-appicon', src: item.icon, alt: '' }) : null,
      item.label ? h('span', { className: 'ds-label' }, item.label) : null,
      h('h3', null, item.href ? h('a', { href: item.href }, item.title) : item.title),
      item.description ? h('p', null, item.description) : null,
      item.children,
      item.media ?? null)));
}

export function Index({ items = [], className, ...rest }) {
  return h('ol', { className: cx('ds-index', className), ...rest },
    items.map((item, i) => h('li', { key: item.key ?? i, id: item.id },
      h('span', { className: 'ds-label' }, item.label),
      h('div', null,
        h('h3', null, item.href ? h('a', { href: item.href }, item.title) : item.title),
        item.description ? h('p', null, item.description) : null,
        item.children))));
}

const year = () => new Date().getFullYear();
const FooterList = ({ items }) =>
  h('ul', null, items.map((item, i) => h('li', { key: i }, item.href ? h('a', { href: item.href }, item.label) : item.label)));

export function Footer({
  start = [{ label: `© ${year()} Hugo Corta` }],
  end = [{ label: 'GitHub', href: 'https://github.com/hugocxl' }, { label: 'npm', href: 'https://www.npmjs.com/~hugocxl' }],
  className,
  ...rest
}) {
  return h('footer', { className: cx('ds-footer', className), ...rest }, h(FooterList, { items: start }), h(FooterList, { items: end }));
}
