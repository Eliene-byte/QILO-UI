# Craft Rules — the numeric floors

Every rule states **what**, **the number**, **why it exists**, and **the exception** (if any). When code needs a decision, decide here; do not re-debate in the moment.

---

## 1. Typography

### 1.1 Scale
- One modular ratio per project: **1.2** (dense UI), **1.25** (product), **1.333** (editorial), **1.414** (magazine), **1.5+** (poster). Never mix ratios.
- Steps: **5–8 deliberate sizes**. Typical editorial set: 13 / 15 / 17 / 21 / 28 / 38 / 52 / 72+.
- Fluid: `clamp(min, calc + vw, max)`; min/max respect mobile 360 and desktop 1440. Example: `font-size: clamp(2.4rem, 1.6rem + 4vw, 5.2rem)`.
- No arbitrary 2px differences between adjacent levels — the eye reads that as error, not hierarchy.

### 1.2 Display type
- Tracking **−0.02em to −0.04em** above 40px; line-height **0.95–1.1**.
- Case: choose one system — all-lowercase headlines, sentence case, or caps-labels-only. **Never mix** all-lower display with title-case body.
- Max display width: 14–18 characters per line. If longer, break lines manually or widen.
- Optical fixes allowed and encouraged: manual line breaks, letter-spacing on the last word, hanging punctuation.

### 1.3 Body & reading
- 16–19px desktop; ≥ 15px mobile; line-height **1.5–1.65**.
- Measure **60–75ch** (hard max 80). Set `max-width` in `ch`.
- Paragraph spacing ≤ line-height × 1.5, or first-line indent — never both.
- Links: visible in body without hover (underline or weight/color change), underline thickness 1px with `text-underline-offset: 3px`.

### 1.4 Labels & meta
- ≥ **11px** absolute floor; ≥ 12px preferred; tracking **+0.08em to +0.14em** when uppercase.
- Numeric meta (dates, prices, counts): tabular numerals, consistent width.
- Never use weight 300 below 18px; never fake small caps with `text-transform` + letter-spacing at body sizes (choose a font with real small caps or use caps labels).

### 1.5 Families
- ≤ 3 families total including mono, ≤ 2 from Google Fonts.
- Pair by contrast of *role*, not similarity: serif display + neutral sans body; geometric display + mono meta.
- Fallback stacks must be real: `"Fraunces", Georgia, "Times New Roman", serif` — never bare `serif` swap from a display face with different proportions.
- `font-display: swap` + preconnect for web fonts.

---

## 2. Color

### 2.1 Construction
- Derive in **OKLCH**. Bands that read well:
  - Neutral ground L 0.93–0.985 (light) / 0.13–0.18 (dark)
  - Ink L 0.15–0.25 (light) / 0.92–0.96 (dark)
  - Accent L 0.55–0.75, chroma 0.08–0.25 (adjust per hue; yellows need higher L, blues higher chroma to read)
- **Tinted neutrals:** chroma **0.005–0.02** at theme hue. Pure gray is for data only.
- ≤ **3 brand hues**; semantic hues (success/warn/danger) do not count as brand, but must be tuned to the palette (no bootstrap green).
- Name tokens by role, not color: `--bg`, `--surface`, `--sunken`, `--border`, `--ink`, `--muted`, `--accent`, `--accent-ink`, `--focus`, `--success`, `--warn`, `--danger`.

### 2.2 Contrast (WCAG 2.2 AA)
| Pair | Minimum |
|---|---|
| Body text on ground | 4.5:1 |
| Large text (≥ 24px or ≥ 18.66px bold) | 3:1 |
| UI components & graphical objects | 3:1 |
| Focus indicator vs adjacent colors | 3:1 |
| Disabled text | exempt, but keep ≥ 3:1 for readability |
| Placeholder text | 4.5:1 (it is text) |

- Never rely on color alone (status dots need labels/shapes; charts need patterns or direct labels).
- Verify with `scripts/theme.py check` — token pairs are computed, not eyeballed (color perception ≠ math).

### 2.3 Area & usage
- Accent ≤ **10%** of visible area; primary CTA is the accent's home.
- Text **never** on mid-chroma backgrounds without checking; large accent fields use `accent-ink` computed for that pair.
- One gradient maximum, and only if it *means* something (light, depth, transition). No gradient text. No multi-stop rainbows.
- Dark mode: re-derive the whole ladder; elevation = lighter surface, not bigger shadow. Borders go lighter (L +0.06). Images get a 5–8% dim.
- Test the palette in grayscale: hue must not carry meaning that value could.

---

## 3. Space & rhythm

- Base unit **4** (dense UI) or **8** (marketing). Steps: `4 8 12 16 24 32 48 64 96 128`.
- **Proximity law:** space *between* groups ≥ **1.5×** space *within* a group. If all gaps equal, hierarchy dies.
- Section rhythm (marketing): 96–160px desktop, 56–80 mobile. Inside cards: 20–32. Row gaps: 12–16.
- Container: `min(100% - 40px, 1200px)` typical; editorial 1080–1280; dashboards 1440–1600 with 24px gutters.
- Grid gutter: 16–32px; macro gaps 48–96px.
- Negative space: hero ≥ **30%**; luxury/gallery ≥ 45%.
- Alignment: everything shares an axis. When type meets an edge, use optical alignment (hang the punctuation/curve) over mathematical alignment.

---

## 4. Shape, border, depth

| System | Radius | Border | Shadow | Feels |
|---|---|---|---|---|
| Editorial paper | 0–2px | 1px hairline | none | confident, print |
| Soft product | 8/12/16 ladder | 1px subtle | one soft elevation `0 1px 2px rgba(0,0,0,.06), 0 8px 24px -12px rgba(0,0,0,.18)` | friendly, modern |
| Brutal hard | 0 or 2px | 2px solid | none | raw, loud |
| Luxury aperture | 0 | 1px keyline inset | none | restrained |
| Playful pill | pills for controls only | none | none | energetic |

Rules: **one system** page-wide. Inner radius = outer radius − padding (when nesting). Shadows must have a stated purpose (elevation of an interactive layer); glow effects need a system (only primary CTA, only on focus). Never stack border + shadow + gradient on the same surface as decoration.

---

## 5. Motion

- Duration: **160–320ms** UI feedback; 400–700ms editorial reveals; nothing > 800ms except intentional ambient loops.
- Easing: custom curves — `cubic-bezier(.16,1,.3,1)` (decisive out), `cubic-bezier(.2,.8,.2,1)` (tactile), `cubic-bezier(.7,0,.2,1)` (kinetic). Never default `ease` on everything.
- Animate only `transform` and `opacity`; `will-change` sparingly.
- Stagger 40–80ms; total reveal ≤ 900ms. One choreography per page.
- Hover: ≤ 200ms; press: scale 0.98, 120ms; focus: visible immediately, no transition delay.
- `prefers-reduced-motion: reduce` → remove transforms and continuous loops, keep ≤ 120ms opacity fades.
- Never: parallax on text, scroll-jacking, infinite bouncing, cursor followers that block clicks, animations that run below the fold.

---

## 6. Interaction & states

Every interactive element needs: default · hover · active · focus-visible · disabled. Components with data need loading · empty · error.

- Focus ring: `outline: 2px solid var(--focus); outline-offset: 2px` (or box-shadow equivalent ≥ 3:1). Never `outline: none`.
- Hit target ≥ **44×44px** (≥ 24px absolute minimum for dense desktop UI).
- Buttons: verb-first labels ("Reservar mesa", "Get started"), max 3 words. One primary per view.
- Forms: label above field, `for`/`id` pairing, error text linked with `aria-describedby`, validate on blur not on keystroke, success state visible.
- Loading: skeletons over spinners; optimistic UI where cheap.
- Disabled ≠ invisible: ≥ 3:1 text, cursor `not-allowed`, tooltip if the reason matters.
- No hover-only content (mobile/touch/keyboard fail).

---

## 7. Layout & responsive

Breakpoints are content-driven, but these stress points must be verified: **360, 390, 414, 768, 1024, 1280, 1440, 1920**.

- Mobile is **recomposed**, not stacked: leader element becomes full-bleed, tables become lists, splits become toggles, side rails become bottom bars.
- Typography: clamp-based; no media-query font soup.
- No horizontal scroll ≥ 360px. `overflow-x: clip` is a bandage — find the offending box.
- `100svh` for full-height heroes with `100vh` fallback (never `100vh` alone on mobile).
- Grid: `repeat(auto-fit, minmax(..., 1fr))` with minmax ≥ 280px for card rivers; explicit 12-col for editorial.
- Images: `aspect-ratio` reserved; `srcset` for real photography; `alt` meaningful or empty.
- Print (optional but senior): hide chrome, set bg white/ink black, links show URLs.

---

## 8. Accessibility (WCAG 2.2 AA core)

- Landmarks: `header`, `nav`, `main` (one), `footer`; skip link first child of body.
- One `h1`; heading order without skips; sections labelled via `aria-labelledby` where generic.
- `lang` correct (`pt-BR` for Portuguese copy); `dir` if RTL.
- Keyboard: everything operable; visible focus; no traps; modals focus-trap *and* restore.
- Names: icon-only buttons need `aria-label`; SVG decorative → `aria-hidden="true"`; meaningful → `role="img"` + title.
- Forms as §6; `autocomplete` on identity fields.
- Motion: `prefers-reduced-motion` honored; no autoplay media > 5s without pause; no flashing > 3/s.
- Zoom 200% without loss; text spacing override (WCAG 1.4.12) survivable.
- Pointer target 24px minimum (AA 2.2), 44px recommended.

---

## 9. Content & microcopy

- Headline has a claim, a tension, or a point of view. Not "Bem-vindo ao futuro". Examples of altitude: *"Every invoice you'll ever chase." / "Um menu que muda com a maré." / "Seu dinheiro, com horário de chegada."*
- Subhead explains the *how* or removes doubt; ≤ 2 lines at desktop.
- CTA: verb + object; primary vs secondary must differ in tone, not just color.
- Real data everywhere: names from the audience's culture, locale-correct currency (`R$ 1.480,00`), plausible dates, coherent counts.
- pt-BR specifics: typographic quotes “ ” and dashes —, correct crase (à), no unnecessary English; verb-first buttons; formality mirror the brand (você by default, senhor only if the brand world demands it).
- Numbers: thousands separator `.`, decimals `,` in pt-BR; tabular in tables.
- Never invent: certifications, partner logos, medical/financial guarantees, testimonials attributed to real entities, prices that imply false discounts.
- Alt text describes intent, not pixels: "Vista da barra ao entardecer" not "imagem de praia".

---

## 10. Engineering quality

- Semantic HTML first; ARIA only when semantics fall short.
- CSS custom properties are the single source of truth; components consume tokens, never hex.
- Class naming: one convention (BEM or utility); no unreachable overrides; no `!important` unless documented.
- JS: progressive enhancement; guard for missing elements; clean listeners; no global leaks; no jQuery for a static page.
- Single-file deliverable budget: ≤ 150KB text before media; JS ≤ 20KB; no layout-shift; cache-friendly.
- Meta: `<title>` ≤ 60ch, description 120–160ch, favicon inline SVG, OG title/description, theme-color.
- Print stylesheet if the content is print-worthy (menus, receipts, tickets) — a senior signal where it fits.

---

## 11. The six perceptual tests — how to run them

1. **Squint:** step back until text is illegible. You should still see: anchor mass, secondary mass, whitespace paths, one obvious CTA. Failure = hierarchy carried by text only.
2. **Grayscale:** screenshot mentally (or actually) in grays. If meaning collapses (two statuses same value), fix values.
3. **Thumb:** 375px, first viewport, 3 seconds: who/what/where readable? Failure = hero overloaded.
4. **Zoom:** 4xs around type edges, numeral alignment, icon strokes, rules. Inconsistency ≤ 1px is invisible; > 1px is sloppy.
5. **Stranger:** "which studio?" vs "which template?" — answer honestly.
6. **Second look:** is there a reward (optical detail, a number system, a micro-interaction with purpose)? If nothing rewards, add one — inside the 3-signature budget.

---

## 12. Deletion protocol (the senior edit)

After M5, delete **10%**:
- one color from the palette (usually the secondary),
- one type size (the middle one nobody needs),
- one shadow or border,
- one word per headline,
- one element per section that only repeats what another says,
- one state animation.

Then re-run the squint test. If hierarchy improved, the deletion was correct. Most junior→senior jumps are removals, not additions.
