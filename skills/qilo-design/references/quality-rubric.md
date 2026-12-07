# Quality Rubric — 100 points, 7 dimensions

Score every dimension strictly. When uncertain between two anchors, take the lower. **Any critical defect (`slopscan` [C]) = automatic fail**, regardless of total.

Bands: **94–100** premium/hero · **90–93** ship · **80–89** fix before shipping · **< 80** redesign from M1.

Weights: Hierarchy & Composition 18 · Typography 18 · Color & Contrast 14 · Craft Detail & Consistency 14 · Originality & Art Direction 14 · UX, States & Accessibility 12 · Motion & Performance 10.

---

## 1. Hierarchy & Composition — 18

**0–6 · Weak.** Reader cannot rank content; centered stacks; every section same density; hero has no focal mass; symmetric 50/50 with no idea; three equal cards.

**7–11 · Competent.** Clear section breaks, readable order, some asymmetry, but the page reads as a sequence of blocks rather than one composition; no macro-rhythm (all sections same height/tone).

**12–15 · Strong.** One unmistakable focal mass; 7–5/8-4 splits; density varies in ≥ 3 speeds (tight/medium/silent); grid breaks exactly once with intent; negative space in hero ≥ 30%; mobile recomposed (leader transformed, not stacked); grayscale hierarchy survives.

**16–18 · Exceptional.** The composition itself argues the thesis (the ledger, the split, the poster); eye path is deliberate and rewards a second look; optical alignment where type meets edges; every section is *irreplaceable*.

## 2. Typography — 18

**0–6.** One size/weight rhythm; default tracking at display; gray-on-white body; 3+ families; placeholder text.

**7–11.** A scale exists and reads; pairings sensible; but measure drifts, no optical corrections, labels inconsistent, display lacks voice.

**12–15.** Deliberate scale (5–8 steps, one ratio); display has opinion (tracking −.02…−.04, LH ≤ 1.1); body 60–75ch, LH 1.5–1.65; ≤ 2 families + mono, ≤ 4 weights; tabular numerals where comparative; hanging punctuation or optical fixes present; labels ≥ 11–12px with tracked caps.

**16–18.** Type *is* the identity: voice carries personality, details are measured (numeric systems, small caps/italic usage, line-break control, optical spacing); text renders identically across breakpoints without dead levels.

## 3. Color & Contrast — 14

**0–4.** Purple/indigo reflex; gradient text; contrast failures; accent on everything.

**5–8.** Coherent palette, decent contrast, but neutrals pure gray, dark mode inverted, or accent overspent; semantic colors default-library.

**9–12.** OKLCH-derived; tinted neutrals; ≤ 3 brand hues; accent ≤ 10%; AA verified (4.5 body / 3 large+UI / 3 focus); status not color-alone; dark mode re-derived (elevation via lightness); palette survives grayscale meaning.

**13–14.** The palette is a *world* (oxblood on bone, acid on ink) and every surface/state derives from it; photography/code/charts obey it; zero color decisions without a token.

## 4. Craft Detail & Consistency — 14

**0–4.** Random radii/shadows; mixed icon systems; emoji icons; misaligned elements; inconsistent paddings.

**5–8.** Mostly consistent system, a few leftovers (one odd radius, mixed stroke widths, spacing off by 4–8px); states partially styled.

**9–12.** One radius logic (nested = outer − padding), one border language, one shadow system; 7–9-step spacing with proximity law; one icon family (consistent stroke); focused/unfocused alignment holds; hover/active/focus/disabled complete; empty/loading/error designed; rules 1px consistent.

**13–14.** Sub-pixel care: numerals align across rows, icons optically centered, border colors tuned per surface, transitions only where feedback is owed; three signatures max, each repeated ≥ 3× as a system.

## 5. Originality & Art Direction — 14

**0–4.** Category default; could be any competitor; "modern minimal" with nothing said.

**5–8.** Some personality (palette or type), but the layout and argument are category-standard; the category test fails.

**9–12.** Ownable thesis visible in every section; explicit rejection of the default; art direction explains *why this brand*; one bold move executed with control; copy specific with real names/numbers; no AI tells.

**13–14.** The concept is a mechanism, not a mood — the unique way the page *works* teaches the product/brand; a professional would ask which studio; the category test passes emphatically.

## 6. UX, States & Accessibility — 12

**0–4.** Dead links; `outline:none`; form without labels; keyboard traps; contrast failures; broken at 360; no states.

**5–8.** Basic semantics and contrast; some states missing (disabled/error/empty); focus visible but default; `prefers-reduced-motion` unhandled; targets < 44.

**9–11.** Full state matrix; labels + described errors; focus ring ≥ 3:1 offset; landmarks + single h1 + ordered headings; `lang` correct; targets ≥ 44; reduced-motion honored with real alternative; zoom 200% survivable; real links/CTAs with honest behavior.

**12.** Accessibility is *felt*: keyboard flows are fast/pleasant, empty states teach, microcopy anticipates errors, loading respects layout; AA is a floor, not an achievement.

## 7. Motion & Performance — 10

**0–3.** `transition: all` everywhere; default easing; animations > 800ms on entry; layout-property animation; heavy framework for a static page; font blocking.

**4–6.** Some motion but unfocused (multiple signatures); durations arbitrary; reduced-motion partial; budgets loose.

**7–8.** One signature + micro-feedback; 160–320ms UI, 400–700 editorial; custom cubic-beziers; transform/opacity only; stagger 40–80ms; reduced-motion alternative real; fonts ≤ 2 with swap/preconnect; images sized; JS lean.

**9–10.** Motion is invisible craft — it confirms action and never performs; performance budget met with headroom (no CLS, fast first paint); page feels instant even on a slow connection.

---

## Scoring procedure

1. Run static gates first: `slopscan --strict` (must be 0 critical) and `craft_check` (trend indicator).
2. Score each dimension with one sentence of evidence **per dimension** (what you saw, not adjectives).
3. Sum; compare with `craft_check` index (they measure different things; expect ±8).
4. If total < 90: fix in the order **thesis → hierarchy → typography → color → spacing → motion → detail**, then rescore only affected dimensions.
5. Bands decide the action. No partial shipping of a < 90 deliverable unless the user explicitly asks for a direction check.

## Evidence discipline

- "Feels premium" is not evidence. "Display tracking −.03em, body 64ch, accent 7% area, focus 3.4:1 verified" is.
- Self-scoring must be adversarial: the goal is to find the weakest dimension, not to justify the work.
- Log the final score line in the delivery message exactly: `rubric 93/100 · slopscan 0 critical · static index 91`.
