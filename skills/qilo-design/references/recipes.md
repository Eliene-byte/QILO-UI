# Recipes — page archetypes

Each recipe is a **plan**, not a layout to copy. Numbers are starting points; art direction comes from M1. Use the recipe that matches the object, then apply the direction vector.

If no recipe fits, treat it as a blank canvas: use `references/art-direction.md` composition systems and keep the floors.

---

## 1. Marketing landing page

**Sections:** Nav → Hero → Proof (specific) → Argument (how it works) → Differentiator (unique mechanism) → Evidence (numbers/testimonial with specifics) → Pricing or invitation → FAQ (objections) → Footer.

- **Hero:** one claim, one sub, one primary CTA, one supporting visual that is **the product or a typographic idea** — not a stock collage. Negative space ≥ 30% (P4/P1) or a dense composition with clear focal mass (P9).
- **Proof:** one specific number or named customer. No logo bar of gray rectangles; if logos exist, set them as type or duotone marks at one weight.
- **Argument:** choose a unique mechanism and show it — steps as ledger rows, a diagram, a split-screen before/after. Never three emoji cards.
- **Pricing:** 2–3 tiers, asymmetric emphasis (the recommended tier differs by scale *and* treatment), features as hairline rows, price in tabular numerals, annual/monthly toggle with a real state.
- **FAQ:** native `<details>` styled; questions as objections the buyer actually has.
- **Exit:** CTA should differ from hero CTA (different objection answered).

**Avoid:** "Trusted by" with 6 identical gray marks; feature grid of 9; testimonial trio with stars.

---

## 2. SaaS dashboard / app shell

**Sections:** Side rail (logo, nav groups, footer) → Topbar (breadcrumb, search ⌘K, actions, avatar) → Content header (title, range/meta, primary action) → Metric row → Primary chart/canvas → Secondary table/feed.

- **Skeleton order:** structure before data. Side rail 240–280px; content max ~1440 with 24px gutters; topbar 56–64px sticky.
- **Metrics:** 3–5 tiles; each with label, value (tabular), delta chip (arrow + sign + %), micro-sparkline. Delta color must also be labeled (não só cor).
- **Charts:** custom SVG using palette tokens — no default chart library blues; direct labels over legends where possible; gridlines at 1px, 8% ink; tooltip is a styled token surface.
- **Table:** sticky header, zebra-free (use hairlines), row hover lift-by-color, sort affordance, empty state with action, pagination or "load more" — not infinite without end.
- **States:** loading skeletons shaped like content; empty states that teach; error inline (not a modal); permission-denied copy.
- **Density toggle** (comfortable/compact) is a senior signal if it actually works.

**Avoid:** glass cards floating over a gradient; five accent colors; donut charts for single values; 3D.

---

## 3. Portfolio / personal

**Sections:** Opening statement (name or thesis, not "Bem-vindo") → Selected work (2–5, unequal weight) → About (short, specific, human) → Process or POV → Contact (real method).

- The work *is* the design: project cards must show the artifact (image/mock/animated preview), not a gradient placeholder.
- One project gets the lead slot (spans 2 cols / full-bleed), the rest follow smaller — hierarchy by scale.
- Case study links should state outcome ("reduziu o checkout de 4 para 1 etapa"), not "Ver projeto".
- Contact: mailto with real address formatting + one other channel; no contact form that goes nowhere.
- Type voice should say *who the person is*: experiment with display; body stays quiet.

**Avoid:** "I'm a passionate designer" openers; 6 identical thumbnails; skill percentage bars.

---

## 4. E-commerce / product detail

**Sections:** Announce (shipping/offer, one line) → Nav with search/cart → Product hero (image 7 / info 5) → Details (spec ledger, materials, size guide) → Social proof with specifics → Related (2–3, not 6) → Footer.

- Product hero: sticky info column on scroll; gallery with thumbnails tracked below image; image lift 2px on hover.
- Price: typographic event — display size or mono tabular; compare-at price struck with 1px line, not color chaos.
- Variant selector: real swatches with names; disabled variants explained.
- Buy bar: sticky on mobile, add-to-cart has visible loading + success without modal.
- Details: hairline ledger rows (Weight · 240 g / Origin · Porto Alegre).
- Photography: consistent crops, one background logic. If no photos, build product mocks in SVG/CSS and state it as a rendered preview.

**Avoid:** hero carousel auto-rotating; "SALE" stickers everywhere; three equal product cards as the opening.

---

## 5. Editorial article / blog post

**Sections:** Masthead/kicker → Headline (display) → Dek → Byline + date (mono) → Body (measure 62–72ch) → Pull quote → Footnotes/asides → Author card → Related (2) → Footer.

- Body type is the interface: choose serif for reading, keep UI quiet.
- Links: in-ink underline with 3px offset; visited state slightly muted.
- Pull quotes break the measure intentionally (hang into margin on ≥ 1024).
- Code blocks: mono, token-colored surface, copy button, scroll contained.
- Reading progress: a 2px rule at top — only if content is long.
- Related: curated with kickers, not a uniform card grid.

**Avoid:** centered everything; 16px gray paragraphs at 90ch; sticky social sharing bars jumping.

---

## 6. Docs / knowledge base

**Sections:** Top search (⌘K) → Left nav tree → Content (measure 65ch) → Right TOC → Prev/next. Optional "On this page" mobile sheet.

- Navigation must be keyboard-perfect and fast; active state uses accent + weight.
- Code samples copyable; language tabs with real state.
- Callouts: 4 semantic types (note, tip, warning, danger) with icon + label + tinted surface — never color alone.
- Search empty state teaches ("tente: webhooks, tokens").
- Version selector if the product has versions.

**Avoid:** marketing hero on docs home; cards inside nav; oversized headings.

---

## 7. Portfolio gallery / showcase

**Sections:** Title strip → Filter/sort (real state) → Masonry or tiled grid with intentional sizes → Lightbox → Footer.

- Vary tile sizes in a repeating rhythm (2-1-1-2) — the grid itself is composition.
- Hover: image lifts + caption slides; on touch, captions always visible.
- Lightbox: keyboard arrows, esc, focus trap, counter (mono).
- Empty filter result: designed state, not blank.

---

## 8. Restaurant / food / local service

**Sections:** Hero with identity and hours → Menu (the product) → Story/place → Gallery of space → Visit (address, map, hours, phone) → Footer.

- **Menu as the hero:** sections with names, descriptions with one specificity (origin, technique), prices in tabular mono, dietary marks as system.
- Hours must show today's state ("Aberto até 22h").
- Address: real layout with a stylized inset map (SVG) or a designed address block; phone as `tel:`.
- Reservation: if implemented, real states; if not, a designed invitation to call/WhatsApp with prefilled message.
- Photography of food/space preferred; fallback to duotone SVG compositions with captions.

**Avoid:** hand-drawn bean icons; brown + cream cliché; "Bem-vindo ao nosso restaurante".

---

## 9. Event / conference / launch

**Sections:** Poster hero (date, place, name) → Speakers/lineup (unequal cards) → Schedule with time ledger → Venue/travel → Tickets (tiers) → Partners → FAQ → Footer.

- Date and place are typographic events at poster scale; time ledger in mono with a live "now" marker on the day.
- Speaker cards: image + name + role, consistent crop; one keynote speaker gets a larger slot.
- Tickets: tier difference by scale and detail; one recommended tier; "esgotado" state designed.
- Countdown only if real; otherwise omit.

---

## 10. Newsletter / subscription

**Sections:** Masthead → Issue archive (issue numbers as system) → Latest issue lead → Subscribe module (real form states) → About → Footer.

- Archive as an instrument: issue numbers, dates in mono, one-line descriptions.
- Subscribe: inline form with validation, success copy, no popup interrupt.
- Sample issue visible above the fold — show, don't describe.

---

## 11. Auth / onboarding / settings

**Sections:** Brand panel (4) + form panel (8), or centered card 400–440px. Onboarding: 3–5 steps with progress; Settings: nav + panels with autosave states.

- Forms: labels, helper text, inline errors on blur, password visibility toggle, strength with real rules, OAuth buttons with real marks.
- Onboarding steps show *why*, not just *what*; progress visible; back always possible.
- Settings: destructive actions separated, confirmation for irreversible ones, toasts for save.

**Avoid:** centered card in the middle of a gradient void with a floating blob; "Remember me" without explanation when it matters.

---

## 12. Design system / component library showcase

**Sections:** Overview → Foundations (type, color, space, radius, motion) → Components (with states matrix) → Patterns → Content guidelines.

- Everything must be live and interactive (real hover/focus/disabled).
- Tokens shown as swatches with OKLCH values and usage notes.
- Component pages: anatomy, do/don't, states matrix (default/hover/active/focus/disabled/loading/error).
- The system's own page must exemplify the system — no exceptions.

**Avoid:** static screenshots of components; "coming soon" tiles.

---

## 13. Admin / operational tool (CRUD-heavy)

**Sections:** Rail/nav → Toolbar (search, filters as chips, bulk actions) → Data table → Row detail drawer → Bulk flow.

- Filters as chips with clear remove; results count live; "limpar" affordance.
- Bulk actions appear only with selection; confirm irreversible bulk ops.
- Drawer over modal for detail (context preserved); keyboard esc closes, focus returns.
- Columns: prioritise by user question, not database schema order.

---

## 14. API / developer tool

**Sections:** Hero with live request/response → Quickstart (copyable) → Endpoint explorer → Keys/auth → Errors catalog → Changelog.

- Show a real request/response pair in the hero, monospaced, with the endpoint as the headline idea.
- Status codes with semantic tint + label; errors documented with resolution.
- Keys: masked display, copy, last-used timestamp, rotation explained.

---

## 15. Nonprofit / cause / education

**Sections:** Claim with evidence → Problem (specific, cited or clearly framed) → Approach → Impact numbers with provenance → Ways to help (unequal) → Transparency → Footer.

- No fabricated stats or credentials. If the data is illustrative, label it in the UI ("dados de demonstração").
- Imagery: human without exploitation; captioned; dignity first.
- Donation/volunteer CTAs must have real, complete flows or honest alternatives.

---

## Cross-recipe quality checklist

- One unique mechanism shown (not just claimed) per page.
- Section density varies (tight/medium/silent).
- Every CTA answers a different objection.
- Mobile recomposes the leader element.
- All states exist for every component shown.
- Nothing in the page exists in the category default.
