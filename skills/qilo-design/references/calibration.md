# Calibration — recognizing "fine" vs "senior"

All examples use the same brief. Read the *diagnosis* before the fix — the point is to acquire judgment, not to copy markup.

---

## 1. The brief

> "A landing page for **Atlas**, a personal finance app for Brazilian freelancers."

---

## 2. Weak (competent template — scores ~62)

```
[white page]
centered small gradient badge "Novo"
centered h1 sans, semibold, default tracking:
  "Controle suas finanças com inteligência"
gray paragraph, centered, 2 lines, max 600px
[button "Começar agora" - indigo] [button "Saiba mais" - outline]
purple-blue blurred blob behind hero
"Trusted by" logos row (gray rectangles)
3 equal feature cards: 📊 💰 🔒, 18px titles, gray 14px paragraphs
testimonial cards, 5 stars emoji, names "João S."
CTA band with indigo gradient background
footer with 4 link columns
```

**Diagnosis**
- A1/C4: gradient blob + tinted text = category default.
- A3/D3/D5: every section centered; three equal cards.
- B1/B2: one weight, one size rhythm, display lacks tracking correction.
- C3: indigo used for everything.
- I3: "Saiba mais" is a non-CTA.
- No specific claim, no data, nothing to remember. It *works*; it is also interchangeable with 40,000 pages.

---

## 3. Strong (scores ~93) — "O Livro-Razão"

**Thesis:** freelance income is irregular; Atlas brings the calm of an accountant's ledger written by hand — an editorial instrument, not a neon dashboard. One bold move: **the hero is a running ledger** (income entries with dates, tax set-asides, "reserva de segurança") rendered as beautiful type — the product shown as content.

- **Direction:** P7 Rail/P1 Editorial hybrid · Type: Instrument Serif display + Inter tight + JetBrains Mono numerics · Color: quiet bone `#F5F1E8`, ink, oxblood accent (financial seriousness), no green/blue clichés · Layout: 8/4 asymmetric, ledger occupies the wide column · Motifs: numbered chapters, hairline rules between entries, mono coordinates · Motion: editorial reveal on entry rows only.
- **Hero copy:** "Seu dinheiro, com horário de chegada." Sub: "O Atlas separa seu imposto, sua reserva e seu salário na mesma tarde em que o PIX cai."
- **Concrete details:**
  - Ledger rows: `14 nov · Cliente Vertex · + R$ 4.200,00 · guardar imposto − R$ 588,00`
  - A single oxblood rule marks the "security reserve" total.
  - Nav: `01 Produto · 02 Preço · 03 Diário` (chapters, not links-dump).
  - Feature section is a *ledger of capabilities* — hairline rows with mono codes `PF-01`…, not cards.
  - The "trust" section is one specific sentence with a real number: "1.412 freelancers fecharam o mês em dia."
  - CTA: "Abrir meu primeiro diário" + secondary text link "ver um diário de exemplo →".
- **Why it clears 90:** one ownable idea (ledger-as-hero), execution discipline (one accent, one rule system, mono numerics aligned), zero category clichés, copy with attitude and specificity, hierarchy that survives grayscale (serif mass vs mono detail), and three signature details max.

---

## 4. The diff, by dimension

| Dimension | Weak | Strong |
|---|---|---|
| Hero | centered slogan + blob | the product as a typographic object |
| Type | one sans, one weight | serif voice (authority) + mono (precision) + tight sans (UI) |
| Color | indigo — category reflex | oxblood on bone — accountant's ink |
| Layout | centered stack | asymmetric 8/4; ledger column carries the mass |
| Cards | 3 equal, emoji | hairline rows with codes and aligned numerics |
| Copy | “Controle suas finanças” | “com horário de chegada” + taxation mechanics |
| Proof | logo bar | one specific, plausible number |
| Motion | none / everything | one reveal, purposeful (the ledger writes in) |

---

## 5. Micro-before/after (typography)

**Before**
```css
.hero h1 { font-size: 48px; font-weight: 600; line-height: 1.2; }
.hero p  { font-size: 16px; color: #8a8a8a; }
```
Problems: no fluidity, default tracking at display size, gray too light (contrast ≈ 2.9:1), no viewport logic.

**After**
```css
.hero h1 {
  font-family: "Instrument Serif", Georgia, serif;
  font-size: clamp(2.75rem, 1.9rem + 3.6vw, 4.75rem);
  line-height: 1.02;
  letter-spacing: -0.025em;
  text-wrap: balance;
}
.hero p {
  font-size: clamp(1rem, 0.96rem + 0.2vw, 1.125rem);
  line-height: 1.6;
  max-width: 62ch;
  color: var(--ink-muted); /* ≥ 4.5:1 verified */
}
```

---

## 6. Micro-before/after (state craft)

**Before**
```css
.btn { background:#6366f1; border-radius:8px; transition: all .3s; cursor:pointer; }
.btn:hover { background:#818cf8; }
```

**After**
```css
.btn {
  --btn-bg: var(--accent);
  background: var(--btn-bg);
  color: var(--accent-ink);
  border-radius: var(--r-control);
  padding: 0.875rem 1.375rem;
  font-weight: 550;
  transition: transform .14s var(--ease-decisive), background-color .14s linear;
}
.btn:hover  { --btn-bg: var(--accent-hover); }
.btn:active { transform: scale(.98); }
.btn:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.btn[disabled] { --btn-bg: var(--surface-sunken); color: var(--ink-faint); cursor: not-allowed; }
```

Craft here = *intent*: specific durations, named easing, disabled state, focus ring, press feedback.

---

## 7. Micro-before/after (spacing rhythm)

**Before:** every block `margin: 24px 0`.
**After:** proximity law — `gap: 12px` between label and value, `24px` between groups, `96px` between sections, `160px` before the footer on desktop.

The page now has three speeds (tight / normal / silent), which is what "rhythm" means.

---

## 8. Judgment drills (use to self-critique)

1. **Three-second read:** blur the page. Name the first, second, third things the eye sees. They must match the intended priority exactly.
2. **Swap test:** replace your logo with a competitor's. If it still "works", the design is not specific. Return to M1.
3. **Removal test:** delete the most decorative element. If hierarchy improves and nothing is lost, it never belonged.
4. **Greyscale test:** if two statuses/CTAs collapse to the same gray, differentiate by weight/shape/position.
5. **Zoom test:** pick 4 typographic details; measure ratios (tracking, leading, rule weight, optical alignment). The page should feel measured, not guessed.
6. **Annotation test:** can you annotate every design decision with a *reason* tied to audience/brand? Un-annotatable decisions are accidents.
7. **Continuity test:** scroll fast. Does the page have a "voice" that persists, or does it become a different site every section?

---

## 9. Score anchors

- **62** — the weak example: functional, generic, no ownable idea.
- **78** — solid system but the brief's *specificity* never enters the design (e.g., a well-built but anonymous SaaS page).
- **85** — clear art direction, consistent execution, one or two generic leftovers.
- **90** — ownable thesis visible in every section; craft floors met; copy specific; states complete.
- **95** — 90 plus: optical details, intelligent copy, a reward on second look, and zero visible defaults.
- **98+** — museum-grade; reserve for when the thesis and the execution both surprise a professional.
