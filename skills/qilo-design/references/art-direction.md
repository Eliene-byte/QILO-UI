# Art Direction Engine

Read this at M1. Everything here exists to answer one question: **what is the most specific, ownable visual world this particular brief could live in — and why is it this one?**

---

## 1. Reference hierarchy — steal structure, never surface

When you need inspiration, go down the abstraction ladder, not across it.

1. **Visual idea** (structural): a way of organizing attention — "the menu as a magazine spread", "the dashboard as a cockpit checklist", "the product on a plinth in a gallery".
2. **Composition** (relational): proportion, rhythm, asymmetry, negative space.
3. **Type treatment** (voice): scale contrast, tracking, case, alignment.
4. **Color logic** (strategy): quiet field + loud accent; duotone; material color.
5. **Surface** (skin): texture, grain, shadow, border.

Copying from level 1 is design thinking. Copying from level 5 is screenshotting. When referencing a known style (Swiss, brutalist, editorial, Y2K), cite 2–3 *principles* you are taking (e.g., "Hofmann's asymmetric grid + Vignelli's scale contrast + a single fluorescent seam") and then evolve at least one of them into something new — otherwise you are cosplaying.

---

## 2. Profiles

Each profile is a coherent stance — a bundle of recommendations across the five axes. **A profile is a starting point, not a uniform.** Pick one, then deviate deliberately in ≥ 2 places so the result is yours.

---

### P1 · Editorial Asymmetric *(magazine, culture, food, fashion, architecture)*
- **Stance:** the page is a spread. Reading is a journey, not a scan.
- **Type:** high-contrast serif or condensed grotesk display; body in a humanist serif or neutral sans; scale contrast 4× between display and body; hanging punctuation.
- **Color:** bone/paper ground, ink text, one editorial accent (oxblood, olive, ochre). Photos duotone or full-bleed.
- **Layout:** 12-col grid with 7/5 or 8/4 splits; text blocks that overhang images; rules (0.5–1px) as separators; folios and section numbers.
- **Motif:** numbered chapters, standing heads, drop caps, marginal notes, captions in mono.
- **Motion:** editorial reveal — content rises 12–20px with 60ms stagger; images clip-reveal.
- **Avoid:** centered “magazine” hero, symmetric columns, three equal cards.
- **Fits:** restaurants, studios, cultural venues, portfolios, long-form products, fashion.

### P2 · Swiss Rational *(fintech, B2B, tools, documentation, systems)*
- **Stance:** clarity is the aesthetic. Structure is visible and proud.
- **Type:** neo-grotesk (Helvetica lineage) or rational geometric; tight tracking on display; numerals tabular; one weight jump does the hierarchy work.
- **Color:** high-contrast off-white/near-black; one signal color (red, blue, or chartreuse) used only for meaning.
- **Layout:** strict 12-col, visible hairlines, left-aligned text, generous margins, grid as ornament.
- **Motif:** coordinate labels, rules, tabular data shown as type, numbered sections.
- **Motion:** almost none — opacity fades ≤ 200ms; numbers count up only if meaningful.
- **Avoid:** soft shadows, rounded-everything, floating glass panels, “friendly” blobs.
- **Fits:** SaaS dashboards, dev tools, APIs, legal/finance, technical products.

### P3 · Brutalist Block *(agencies, music, dev tools, portfolios, events)*
- **Stance:** honesty as spectacle. Structure is content.
- **Type:** heavy grotesk or bitmap/mono display, ALL CAPS labels, oversized numerals, no finesse on display but perfect rhythm underneath.
- **Color:** paper + one screaming color + black; or monochrome with one acid panel; hard borders.
- **Layout:** hard-edged grid cells, visible borders, oversized type touching edges, offset blocks, deliberate crowding then huge voids.
- **Motif:** marquee, sticker labels, manifest blocks, raw tables, underlined links at full weight.
- **Motion:** snaps, hard cuts, 120–180ms linear-ish with overshoot only on hover.
- **Avoid:** gradients, soft shadows, rounded corners (unless a single system-wide 2px), elegant serifs.
- **Fits:** creative studios, music/events, avant-garde brands, indie tools.

### P4 · Gallery Aperture *(luxury, jewelry, watches, artists, architecture)*
- **Stance:** scarcity of information, abundance of space. The scroll is a walkthrough.
- **Type:** tiny, wide-tracked sans labels (11–12px, 0.12em) + sculptural display serif or extended grotesk; extreme scale contrast.
- **Color:** chalk/bone or deep charcoal; one metallic or pigment accent; images are the color.
- **Layout:** full-bleed image moments alternating with dense small-type captions; enormous margins; everything aligned to a shared optical axis.
- **Motif:** aperture frames, thin keylines around images, vertical captions, plate numbers.
- **Motion:** slow (400–600ms) opacity/scale 1.02; images cross-fade; nothing bounces.
- **Avoid:** dense UI, multiple accents, playful motion, busy backgrounds.
- **Fits:** jewelry, watches, luxury goods, galleries, architecture, high-end services.

### P5 · Bento, With Hierarchy *(product launches, features, aggregators)*
- **Stance:** many stories, one page — but proportion must encode importance, never equal cards.
- **Type:** geometric sans display + neutral body; feature titles 24–32, body 15–16.
- **Color:** surface ladder (bg → card → inner) with tinted neutrals; one accent used for the “hero cell” only.
- **Layout:** 12-col bento where the hero cell spans 6–8 cols and 2 rows; supporting cells 3–4 cols; one cell intentionally *empty* (breathing slot); varied radii *within one logic* (outer 20, inner 12).
- **Motif:** micro-diagrams (sparkline, toggle, mini-table) inside cells; coordinate headers; corner labels.
- **Motion:** stagger fade-up at 60ms; interactive cells respond with 2px lift and border-color shift.
- **Avoid:** the 3×3 equal grid, same padding in every cell, decorative icons with no data.
- **Fits:** product launches, feature pages, integrations, dashboards-as-marketing, marketplaces.

### P6 · Split-Screen Dialectic *(fintech consumer, edtech, AI products, marketplaces)*
- **Stance:** two worlds in tension — before/after, human/machine, chaos/order.
- **Type:** one family, two treatments (serif vs mono; heavy vs light) — the split is typographic as well as spatial.
- **Color:** each side gets its own ground (e.g., chalk vs ink); one shared accent to bind.
- **Layout:** 50/50 or 60/40 split, persistent on desktop, transforms into a toggle/tabs on mobile — **the split must survive conceptually**.
- **Motif:** center seam with labels, mirrored layouts, arrows crossing the seam, duplex grids.
- **Motion:** synchronized counter-motion (left rises while right settles).
- **Avoid:** splitting with a gradient blur; splitting with two random pastel panels.
- **Fits:** AI tools, comparisons, onboarding, “old way / new way” narratives.

### P7 · Sticky Rail / Console *(docs, changelogs, search, knowledge bases)*
- **Stance:** navigation is the product. The page is a tool that happens to be beautiful.
- **Type:** UI sans, 14–16 body, mono for code/keys; tabular numerals; small caps or tracked labels for rails.
- **Color:** quiet surfaces, hairline separators, accent only for selection/focus/active.
- **Layout:** fixed left rail 240–280px, content measure 65ch, right TOC on ≥ 1280; dense but breathable; 1px rules everywhere instead of cards.
- **Motif:** section counters, keyboard hints (⌘K), breadcrumb coordinates, copyable code blocks.
- **Motion:** 120–160ms for UI feedback; content swaps with 80ms fade; no page-level choreography.
- **Avoid:** marketing whitespace inside a tool; cards inside cards; oversized hero on a docs home.
- **Fits:** documentation, developer tools, admin consoles, CMS, dashboards with depth.

### P8 · Magazine Flow *(blogs, newsletters, media, category-rich commerce)*
- **Stance:** curation as interface. A feed with an editor’s brain.
- **Type:** serif for reading, grotesk for meta, mono for timestamps; measure 62–72ch; drop caps optional but systematized.
- **Color:** paper ground, ink text, one “editor’s pen” accent for highlights and links.
- **Layout:** lead story 7/5, secondary river of 2-col cards of *unequal* weight, horizontal rule separators, section kickers in caps.
- **Motif:** kickers, bylines, pull quotes that break the measure, “read time” chips, footnote-style numbers.
- **Motion:** almost none; hover reveals underlines that grow.
- **Avoid:** uniform card grid, all headlines the same size, infinite-scroll slop.
- **Fits:** blogs, news, newsletters, editorial commerce, community platforms.

### P9 · Data Canvas *(analytics, ops, monitoring, fintech dashboards)*
- **Stance:** the screen is an instrument panel, not a form.
- **Type:** compact UI sans 12–14 for data, tabular numerals, mono for IDs; hierarchy through weight and color, not size explosion.
- **Color:** dark re-derived surfaces OR light gray ladder; semantic colors (success/warn/danger) strictly for meaning; accent for the single most important metric.
- **Layout:** 12-col dashboard with a dominant chart (spans 6–8) and supporting tiles; sticky date-range bar; dense but gridded; 4px spacing unit.
- **Motif:** sparklines, delta chips, axis labels as type, status dots with labels (never color alone).
- **Motion:** data-calm — 200ms transitions on values, no bounce, no parallax; respect reduced motion.
- **Avoid:** glassmorphism, decorative gradients, rainbow chart palettes, 3D pies.
- **Fits:** analytics, admin, trading, monitoring, logistics.

### P10 · Product Ledger *(e-commerce, marketplaces, booking)*
- **Stance:** product as object of desire; price as typographic event.
- **Type:** grotesk or serif brand voice for hero/product names; mono or tabular for prices and specs.
- **Color:** product photography supplies color; UI stays quiet with one accent for price/CTA.
- **Layout:** asymmetric product hero (image 7 / info 5), detail ledger with hairline rows, gallery with tracked thumbnails; sticky buy bar on scroll.
- **Motif:** spec tables as type, serial numbers, size/fit grids, “in stock” micro-labels.
- **Motion:** tactile — image lift 2px, price fade-up, add-to-cart confirmation without modals.
- **Avoid:** three-column equal product grids as hero, neon “SALE” clutter, carousel-as-main-ui.
- **Fits:** commerce, marketplaces, booking, configurators.

### P11 · Tiled Poster *(events, launches, music, culture, campaigns)*
- **Stance:** the page is a poster you can scroll into.
- **Type:** one display gesture at extreme scale, set tight; supporting type tiny and precise.
- **Color:** 2 colors + ground, printed feel (risograph/duotone), misregistration allowed as a controlled effect.
- **Layout:** full-viewport poster hero, tiled repetition below, one composition rhythm repeated with variations.
- **Motif:** printed grain, overprint shadows, barcode/date blocks, tickets, stamps.
- **Motion:** poster stays still; scroll reveals details like turning prints.
- **Avoid:** gradients that "make it modern", more than 3 colors.
- **Fits:** events, festivals, launches, campaigns, portfolios with attitude.

### P12 · Scroll Narrative *(stories, product tours, nonprofit, education)*
- **Stance:** one idea per viewport; the story is the navigation.
- **Type:** large calm display for statements, small precise captions; body ≤ 62ch.
- **Color:** scenes rather than sections — each viewport can shift ground while sharing one accent.
- **Layout:** full-viewport chapters (100svh), pinned media, step markers, progress rail.
- **Motif:** chapter numbers, progress line, annotations around media, footnotes.
- **Motion:** scroll-linked but subtle (translate ≤ 15%, opacity ≥ 0.2 floor); never trap scroll; `prefers-reduced-motion` gets static chapters.
- **Avoid:** parallax everywhere, scroll-jacking, seven identical full-screen heroes.
- **Fits:** product tours, impact reports, feature explainers, onboarding stories.

---

## 3. Palettes by world

Strategy first, hex second. Names indicate the *world*, not the category. All values are starting points — derive final tokens in OKLCH via `scripts/theme.py` so contrast is guaranteed.

| World | Ground | Ink | Accent | Secondary | Notes |
|---|---|---|---|---|---|
| Quiet Bone | `#F4F1EA` | `#17150F` | `#8A5A2B` | `#DBD4C5` | paper feel; warm neutrals |
| Deep Ink | `#0E1414` | `#F2EFE9` | `#C6F24E` | `#26302F` | dark re-derived; acid accent |
| Chromatic Field | accent as ground | ink | inverse | tint ladder | max 3 hues; accent is the stage |
| Duotone Editorial | `#F6F2EA` | `#1B1B1B` | `#B3251E` | `#1B1B1B` | images in duotone |
| Acid Pop | `#F2F2EE` | `#111` | `#D6FF3F` | `#2B2B2B` | one scream only |
| Earth Pigment | `#EFE7DA` | `#22201C` | `#9C3D2E` | `#5F6F52` | clay, olive, ochre |
| Nordic Light | `#F5F7F6` | `#16201F` | `#2F6F6A` | `#DDE5E2` | cool tint; sea-glass |
| Cobalt & Chalk | `#F7F7F5` | `#131313` | `#1E3EC8` | `#D9DEE8` | art-press blue |
| Terracotta Sun | `#F3EDE4` | `#21201B` | `#C2622E` | `#7B8B6F` | warm coastal |
| Midnight Instrument | `#0F1216` | `#E8E6E1` | `#6FB4FF` | `#1C2229` | console calm |
| Oxblood & Bone | `#F1ECE3` | `#1A1512` | `#6E1E23` | `#C9BFAE` | editorial luxury |
| Forest Archive | `#EEEDE6` | `#1A241C` | `#3E5C3A` | `#C9C7B8` | botanical, archival |

**Rules:** accent ≤ 10% area · hover/active derive from accent in OKLCH (ΔL −0.06, chroma ×1.05) · focus ring must hit 3:1 against *both* the adjacent surface and the accent · dark mode = re-derived ladder (bg 0.16L, surface 0.20L, sunken 0.13L), never inversion.

---

## 4. Motif library

A motif is a **repeated system**, not a sticker. Each entry: what it is → how to systematize it → where it breaks.

| Motif | Systematize | Failure mode |
|---|---|---|
| Hairline rules | one weight (1px), one color, used as separators/section markers | rules on everything → ledger noise |
| Numbered chapters | mono, 2 digits, consistent placement (01, 02…) | inconsistent widths, decorative numbers |
| Marquee | one speed, pause on hover, duplicated track | multiple marquees competing |
| Paper grain | SVG noise 3–5% over ground only | grain over type (muddy) |
| Halftone | one angle, one dot pitch, applied to imagery | halftone on UI chrome |
| Oversized numerals | tabular, display size, tight tracking | numerals that don't align optically |
| Keylines | 1px inset frames around media, consistent offset | random offsets per image |
| Stamp labels | rotated ≤ 2°, uppercase mono, 10–11px | everything rotated/stamped |
| Coordinates | corner labels (lat/long, section codes, timestamps) | fake precision without meaning |
| Optical rules | hanging punctuation, baseline alignment across columns | misalignment marketed as “hand-made” |
| Duotone SVG | 2-color generative figures, one art direction | clipart with two colors |
| Underline-as-ink | underline grows/redraws on hover, 2px offset | multiple underline styles in one page |
| Empty slot | one intentional void in a grid | voids everywhere = no rhythm |

---

## 5. Motion signatures

| Signature | Curve | Durations | Use when | Reduced-motion alternative |
|---|---|---|---|---|
| Editorial reveal | `cubic-bezier(.16,1,.3,1)` | 500–700ms, 60ms stagger | magazine, gallery | opacity only, no translate |
| Still & considered | `ease-out` | 160–220ms feedback only | Swiss, luxury, docs | instant states |
| Kinetic type | `cubic-bezier(.7,0,.2,1)` | 300–450ms | poster, brutalist | static type |
| Tactile product | `cubic-bezier(.2,.8,.2,1)` | 180–260ms, 2px lift | commerce | no lift, border change |
| Data calm | `ease` | 200ms value transitions | dashboards | no tween, final value |
| Gallery drift | `linear` | 400–600ms opacity | aperture | static crossfade off |

One signature per page. Micro-feedback (hover/active/focus) is not the signature — it is table stakes. Never animate layout properties; never `transition: all`.

---

## 6. Composition systems

Pick **one per view**, then break it exactly once.

1. **Rule of thirds** — focal mass on an intersection, not center. Use for photography-led pages.
2. **Golden ratio 61.8/38.2** — split hero into 8/5 or 5/3 columns; text gets the larger side when reading matters.
3. **Asymmetric 7/5 or 8/4** — the default editorial split; never 6/6 (that is a shrug).
4. **Swiss 12-col with visible gutter** — grid as ornament; hairlines between columns on ≥ 1024.
5. **Bento with hierarchy** — hero cell ≥ 2× area of any other; one empty cell.
6. **Overlap & overhang** — type crosses image edges by 8–24px, always with contrast plan; max 2 overlaps per page.
7. **Rotated baseline** — a 1–2° rotated element as a single gesture; never rotate body text.
8. **Full-bleed break** — one section escapes the container entirely; mark it with a caption or rule so it reads as intent.
9. **Sticky stack** — cards pile over each other with sticky positions; max 4 layers.
10. **Editorial river** — a narrow column (30–38%) of small content running beside a wide lead.

---

## 7. Typography voices

| Voice | Display suggestion (system-safe fallback) | Pairing | Words that fit |
|---|---|---|---|
| Editorial serif | Fraunces, Playfair Display, Instrument Serif → Georgia | + neutral grotesk for UI | heritage, craft, culture, luxury |
| Neo-grotesk | Inter, Archivo, Manrope → Helvetica/Arial | + mono for meta | tools, fintech, clarity |
| Humanist warm | Source Sans 3, Work Sans → Segoe UI | + serif voice | care, food, community |
| Geometric product | Sora, Space Grotesk → system-ui | + mono technical | startups, AI, hardware |
| Mono-technical | JetBrains Mono, IBM Plex Mono | + grotesk | dev tools, data, brutalist |
| Display experiment | Bricolage Grotesque, Unbounded | + quiet sans body | fashion, culture, launches |
| Slab / didone | Bodoni Moda, Zilla Slab | + sans caps labels | editorial luxury, spirits |

Rules: ≤ 2 families from Google Fonts + fallback stack; ≤ 4 weights total; display type always has one opinionated property (negative tracking, tight leading, or case); never fake-bold via stroke; numeric systems use tabular numbers.

---

## 8. Personality matrix — brief → vector starter

Use as *seed*, not answer. Deviate in ≥ 2 axes.

| Brief signals | Profile starter | Type | Color | Motif | Motion |
|---|---|---|---|---|---|
| prestige, heritage, craft | P4 Gallery | serif display | oxblood/bone | keylines | drift |
| speed, clarity, B2B | P2 Swiss | neo-grotesk | chalk/cobalt | coordinates | still |
| culture, food, place | P1 Editorial | serif + sans | earth pigment | chapters | reveal |
| playful, disruptive, youth | P3 Brutalist | heavy grotesk | acid pop | marquee | kinetic |
| trust, regulation | P2 Swiss or P7 Rail | grotesk | nordic | rules | still |
| desire, object, price | P10 Ledger | grotesk/serif mix | quiet + photo | serials | tactile |
| story, mission | P12 Narrative | calm display | earth | progress | scroll-linked |
| many features | P5 Bento | geometric | surface ladder | micro-diagrams | stagger |
| before/after, AI | P6 Split | duplex | dual ground | seam | counter-motion |
| data, operations | P9 Canvas | compact UI | midnight | sparklines | data-calm |

**Escape hatch:** if two rows apply, take the *less expected* one and borrow one element from the other. That collision is often where uniqueness lives.

---

## 9. Worked example — same prompt, two valid directions

**Prompt:** "landing page for a project management app"

- **Wrong (category default):** white bg, indigo gradient blob, centered headline + two pill buttons, three feature cards with emoji icons, logos bar, testimonial cards. It could be any of 40,000 products.
- **Direction A — *The Quiet Ledger* (P7/P2):** product-first. The hero *is* the app: a real-looking project board rendered in HTML, annotated with mono coordinates and red-flag callouts; marketing copy lives in a narrow rail beside it. Type: Inter tight + JetBrains Mono meta. Color: chalk + ink + signal red only for danger states. Motion: none beyond 160ms feedback. Argument: "so trustworthy it doesn't need to shout."
- **Direction B — *Tempo* (P6/P9):** the tension of plan vs. reality. Split-screen with a central time seam: left "planned" in cool gray-blue, right "actual" in warm amber; charts drawn as type; headline set in two weights across the seam. Color: deep ink ground + amber accent. Motion: counter-motion on scroll-in. Argument: "we make the mess legible."

Both pass craft floors. Neither resembles the other — or the category default. That is the bar.
