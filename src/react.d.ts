import type { ComponentPropsWithoutRef, ReactNode } from 'react';

export type Theme = 'light' | 'dark';

/** Inline in <head> to apply the stored or system theme before the page paints. */
export declare const themeScript: string;
export declare function getTheme(): Theme;
export declare function setTheme(theme: Theme): void;

export interface ThemeToggleProps extends ComponentPropsWithoutRef<'button'> {
  /** Accessible name. Default "Switch theme". */
  label?: string;
  /** Icon; defaults to a contrast icon. */
  children?: ReactNode;
}
export declare function ThemeToggle(props: ThemeToggleProps): ReactNode;

export interface PageProps extends ComponentPropsWithoutRef<'div'> {
  masthead?: ReactNode;
  footer?: ReactNode;
  /** Rendered inside main > article.ds-column.ds-opening. */
  children?: ReactNode;
}
export declare function Page(props: PageProps): ReactNode;

export interface NavItem {
  label: ReactNode;
  href: string;
  /** An icon element with class "ds-icon", shown alone on narrow screens. */
  icon?: ReactNode;
  current?: boolean;
}
export interface MastheadProps extends ComponentPropsWithoutRef<'header'> {
  wordmark: ReactNode;
  /** Wordmark link. Default "/". */
  href?: string;
  /** Up to three items. */
  links?: NavItem[];
  /** One link at the end, e.g. GitHub. */
  pageLink?: { label: ReactNode; href: string };
  /** Show the theme switch. Default true. */
  theme?: boolean;
}
export declare function Masthead(props: MastheadProps): ReactNode;

export interface HeroProps extends Omit<ComponentPropsWithoutRef<'section'>, 'title'> {
  eyebrow?: ReactNode;
  title: ReactNode;
  lead?: ReactNode;
  /** Buttons: one primary Button and at most one variant="more". */
  actions?: ReactNode;
}
export declare function Hero(props: HeroProps): ReactNode;

export interface TitleProps extends Omit<ComponentPropsWithoutRef<'hgroup'>, 'title'> {
  title: ReactNode;
  subtitle?: ReactNode;
  /** Small grey labels under the title (version, date). */
  meta?: ReactNode[];
}
export declare function Title(props: TitleProps): ReactNode;

export interface SectionProps extends Omit<ComponentPropsWithoutRef<'section'>, 'title'> {
  title?: ReactNode;
}
export declare function Section(props: SectionProps): ReactNode;

export interface ButtonProps extends ComponentPropsWithoutRef<'a'> {
  /** "primary" (ink, .ds-button) or "more" (wash with trailing icon, .ds-more). */
  variant?: 'primary' | 'more';
  /** Renders an <a> when set, otherwise a <button>. */
  href?: string;
  icon?: ReactNode;
}
export declare function Button(props: ButtonProps): ReactNode;

export interface FigureProps extends ComponentPropsWithoutRef<'figure'> {
  src?: string;
  alt?: string;
  width?: number;
  height?: number;
  /** Shown as a grey label, e.g. "Fig. 01 / A workspace". */
  caption?: ReactNode;
  /** Break out to the wide measure. Default true. */
  wide?: boolean;
  /** Custom media (e.g. a vector) instead of an <img>. */
  children?: ReactNode;
}
export declare function Figure(props: FigureProps): ReactNode;

export interface GridItem {
  key?: string | number;
  title: ReactNode;
  description?: ReactNode;
  href?: string;
  visual?: ReactNode;
}
export interface GridProps extends ComponentPropsWithoutRef<'ul'> {
  columns?: 2 | 3 | 4;
  items: GridItem[];
}
export declare function Grid(props: GridProps): ReactNode;

export interface BentoItem {
  key?: string | number;
  id?: string;
  title: ReactNode;
  label?: ReactNode;
  description?: ReactNode;
  href?: string;
  /** App icon URL, shown above the label. */
  icon?: string;
  /** Columns the tile spans, 1 to 4. */
  span?: 1 | 2 | 3 | 4;
  /** Rows the tile spans. */
  rows?: 1 | 2;
  tone?: 'inverse';
  /** Extra content after the line, such as a .ds-actions row. */
  children?: ReactNode;
  /** An img, picture or video that fills the foot of the tile. */
  media?: ReactNode;
}
export interface BentoProps extends ComponentPropsWithoutRef<'ul'> {
  items: BentoItem[];
}
export declare function Bento(props: BentoProps): ReactNode;

export interface IndexItem {
  key?: string | number;
  id?: string;
  label: ReactNode;
  title: ReactNode;
  href?: string;
  description?: ReactNode;
  children?: ReactNode;
}
export interface IndexProps extends ComponentPropsWithoutRef<'ol'> {
  items: IndexItem[];
}
export declare function Index(props: IndexProps): ReactNode;

export interface FooterItem {
  label: ReactNode;
  href?: string;
}
export interface FooterProps extends ComponentPropsWithoutRef<'footer'> {
  /** Default: "© <year> Hugo Corta". */
  start?: FooterItem[];
  /** Default: GitHub and npm. */
  end?: FooterItem[];
}
export declare function Footer(props: FooterProps): ReactNode;
