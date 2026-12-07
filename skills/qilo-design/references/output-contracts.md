# Output Contracts

The loop is stack-independent. These contracts define what "done" means per stack. Default when unspecified: **single-file HTML**.

---

## 1. Single-file HTML (default)

Deliver **one `.html` file** that opens directly in a browser with zero setup.

**Required**
- `<!doctype html>`, `<html lang="…">` matching the copy language.
- `<head>`: `charset`, `viewport`, `<title>` (≤ 60ch), meta description (120–160ch), theme-color, inline SVG favicon, OG title/description.
- One `<style>` block: tokens first (`:root` custom properties), then reset-lite, then layout, then components, then utilities, then media queries, then `prefers-reduced-motion`.
- One `<script>` block (only if interaction needs it): IIFE or module, guarded element access, no globals, `defer` behavior implied by placement.
- Semantic structure: skip link, header/nav, main (one h1), footer.
- All interactive states styled; all targets real (no `href="#"`).
- Responsive verified at 360 / 390 / 768 / 1024 / 1440 / 1920; no horizontal scroll.
- Inline SVG icons (one stroke/weight system) and favicon; no icon fonts.
- Fluid type via `clamp()`; spacing via tokens.
- Comments only where they explain intent (tokens, tricky alignment), max ~15 short comments.

**Forbidden**
- Frameworks/CDN JS for a static page; jQuery; icon libraries.
- Lorem ipsum / placeholder content.
- `transition: all`; `outline: none` without replacement.
- External media without fallback and dimensions.
- `100vh` alone on full-height mobile sections.

**Budget guide:** ≤ 150KB text before media; ≤ 20KB JS; ≤ 2 web-font families; first paint not blocked by non-critical fonts (`display=swap`).

**Optional senior signals (when they fit):** print stylesheet for print-worthy content (menu, ticket, receipt), `<noscript>` for JS-dependent sections, inline critical CSS only if splitting files.

---

## 2. React + Tailwind

- Tokens live in CSS variables (`index.css`) and are mapped into `tailwind.config` theme (colors, spacing, radius, fonts, motion). Components must not use raw hex/px outside tokens.
- Components: functional, typed if TS is present; accessible primitives (`<button>`, `<label htmlFor>`, `<input>`); no div-buttons.
- State: local by default; loading/empty/error rendering explicit; forms with validation summary and inline errors.
- Dark mode: `dark:` classes derived from the re-derived token ladder — not inverted utilities.
- Motion: CSS transitions/keyframes with tokenized durations; `motion-reduce:` variants mandatory for any transform animation.
- Images: `width`/`height` or `aspect-*`; `next/image` if Next.js.
- No arbitrary values (`text-[#7c3aed]`, `p-[37px]`) unless a documented optical adjustment (e.g., `-tracking-[0.02em]` via token).
- File layout: one component per concern; styles co-located; no 600-line page components — compose sections.

**Deliverable message:** name the entry file, the command (`npm run dev`), and any env needs.

---

## 3. Vue / Svelte

Same contract as React; use single-file components, scoped styles for component-level, tokens global; `<slot>` for composition; accessibility identical; no store for local UI state.

---

## 4. Design spec only (no code)

When the user asks for a design *specification* (Figma-style, for a developer, for another tool):

1. **Foundations table:** colors (name, OKLCH, hex, role, contrast pairs), type (role, family, size/line/tracking per breakpoint), space scale, radius, borders, shadows, motion tokens.
2. **Layout spec:** annotated wireframe (ASCII), container/grid, breakpoints with recomposition rules (not just stacking).
3. **Components:** anatomy, variants, states matrix (default/hover/active/focus/disabled/loading/error), do/don't with reasoning.
4. **Content deck:** real copy for every slot — headlines, subheads, CTAs, microcopy, errors, empty states.
5. **Acceptance criteria:** the craft floors as a checklist the implementer can verify.

No lorem; no "TBD"; every decision justified in ≤ 1 line.

---

## 5. Mobile (React Native / SwiftUI / Flutter / web app)

- Touch targets ≥ 44px; safe areas respected (notch/home indicator); thumb-zone considerations for primary actions.
- Typography: system font stack unless the brand voice demands custom (then embed properly); dynamic type/`adjustsFontForContentSizeCategory`.
- Lists: virtualization for > 50 items; pull-to-refresh with real state; empty/error states.
- Motion: native-feeling (spring/haptic where available), reduced-motion respected.
- Navigation: platform conventions over brand novelty (back gesture/title placement).

---

## 6. Email (HTML email)

- Table-based layout, inline critical CSS; ≤ 600px; dark-mode meta (`color-scheme`).
- Web-safe fonts or embedded with fallback; no external JS; alt text on all images.
- Single primary CTA, real `href` (utm-free unless asked); plain-text version mentioned.
- Test mental model: Outlook (word rendering), Gmail (stripped CSS), Apple Mail dark.

---

## 7. Static site / multi-page

- Shared token sheet + component partials; one art direction across pages; nav state correct per page.
- Each page has its own `<title>`/description; cross-links real; 404 designed.
- Build only if asked; otherwise hand-authored HTML with a documented structure.

---

## 8. Modifying an existing codebase

1. Read the token layer and the 3 most representative components before writing anything.
2. **Respect the existing system.** Brand colors/fonts supplied are hard constraints; win on composition, typography detail, and states — not by overriding tokens.
3. Extend the system (new tokens with reasons) instead of bypassing it.
4. Never rename/remove public tokens or classes without asking.
5. Match the repo's formatting, naming, and file organization.
6. Deliver a diff-level summary and list any new tokens added.

---

## 9. Universal done-definition

Regardless of stack:

- [ ] Opens/runs with zero or exactly one named command.
- [ ] All craft floors met (type, color, space, motion, states, a11y).
- [ ] Zero critical defects (`slopscan --strict`).
- [ ] Static craft index ≥ 85 (`craft_check`).
- [ ] Responsive at 360→1920 without overflow.
- [ ] Real content in the user's language and locale.
- [ ] Delivery message per SKILL.md §11.
- [ ] Three signatures max; deletion pass done.
