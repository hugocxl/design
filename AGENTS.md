# AGENTS.md

`@hugocxl/design`: the web-only design system for @hugocxl product pages and the personal site. Not for apps. No Swift, SwiftUI or React Native.

## Layout

- `src/tokens.mjs`: every value. The only place to change a color, font, size, space or radius.
- `src/design.css`: the `ds-*` classes. Uses only `--ds-*` properties.
- `src/theme.js`, `src/design.js`: the optional page scripts. `src/react.js` + `src/react.d.ts`: React components, written with `createElement` (no JSX, no compile step).
- `scripts/build.mjs`: plain Node, writes `dist/` (gitignored). `test/build.test.mjs`: `node --test`.
- `examples/index.html`: the specimen (Tab home page). Every `ds-*` class it uses must exist.
- `DESIGN.md` (rules), `BRAND.md` (voice), `skills/design/SKILL.md` (agent usage) ship in the package.

## Commands

- `npm test`: build and run every check. Run before each commit.
- `npm pack --dry-run`: confirm the tarball holds only `dist/`, `skills/`, `DESIGN.md`, `BRAND.md`, `README.md`, `LICENSE`, `package.json`.

## Rules

- Keep it small. Add a class only when a real page needs it, and document it in `DESIGN.md` and the skill.
- System fonts only. Never add `@font-face`, `url()` assets, sounds or app-only components.
- Keep the `ds-*` class names and `--ds-*` properties stable; renaming one is a breaking change (bump the minor while 0.x).
- Every token must exist in light and dark, with the same value: the system is dark only.

## Releasing

Bump `version` in `package.json` and push to `main`. `.github/workflows/release.yml` tests, then publishes with provenance through npm trusted publishing if that version is not on npm yet, and tags `v<version>`.

## Commits

Enable the hook once: `git config core.hooksPath .githooks`. Messages are `<Added|Changed|Removed|Improved|Fixed>: <One user-facing sentence.>`, without file names or dev prefixes. Push straight to `main`.
