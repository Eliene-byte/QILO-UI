# Defect Catalog — signs of generic, junior, or AI-default design

Use at M6 and any time output is "competent but forgettable". Each entry: **symptom → why it fails → fix**. Severity: **[C]** critical (auto-fail) · **[H]** high (≥ 5 pts) · **[M]** medium · **[L]** polish.

---

## A. Concept defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| A1 [C] | Purple/indigo gradient blob behind a centered hero; gradient clipped into headline text | the visual equivalent of "Hi, I'm a startup" — category-agnostic by construction | return to M1; derive palette from the brand world; one accent ≤ 10% |
| A2 [C] | The design could be swapped onto a competitor's site without anyone noticing | no art direction; template with brand colors | category test; new thesis |
| A3 [H] | Every section is a centered stack: kicker → h2 → paragraph → cards | no layout grammar; reading rhythm flat | choose composition system; alternate 7/5, full-bleed, ledger |
| A4 [H] | Five signature ideas fighting (marquee + grain + gradient + blob + 3D tilt) | boldness inflation; nothing lands | 3-signature budget; one bold move |
| A5 [M] | “Modern minimal” with nothing else said | aesthetic as absence of decisions | state a direction and a point of view |
| A6 [C] | Copy that says nothing specific ("Soluções inovadoras para o seu futuro") | content is part of the design; vague copy produces vague layout | write concrete claims, real numbers, real names |

## B. Typography defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| B1 [H] | Everything the same size and weight; hierarchy from color only | readers can't rank information | 5+ deliberate sizes; weight/case contrast |
| B2 [H] | Display text with default tracking at large sizes (looks airy, amateur) | optical correction missing | −0.02 to −0.04em above 40px |
| B3 [M] | Body measure > 80ch or < 45ch | reading fatigue or choppiness | max-width in ch, 60–75 |
| B4 [H] | 3+ font families or 5+ weights | noise; no voice | ≤ 2 families (+mono), ≤ 4 weights |
| B5 [M] | Fake bold/serif simulation, stretched type | visible kitsch | real weights, real italic cuts |
| B6 [M] | Numbers in proportional figures inside tables/prices | misalignment reads as sloppiness | `font-variant-numeric: tabular-nums` |
| B7 [L] | No hanging punctuation / optical alignment where type meets edges | type looks *placed*, not *set* | hang quotes, align curves |
| B8 [H] | Lorem ipsum, "Your headline here", "Título de exemplo" | placeholder = unfinished | real content or nothing |
| B9 [M] | All-caps paragraphs, letter-spaced lowercase body | legibility abuse | caps only for labels ≤ 3 words |

## C. Color defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| C1 [C] | Body/UI contrast below AA (especially light gray on white, white on yellow) | inaccessible and visibly weak | `theme.py check`; fix tokens |
| C2 [H] | Pure black text on pure white, pure white on pure black | harsh; no atmosphere | tint neutrals; near-black ink |
| C3 [H] | Accent everywhere (links, icons, buttons, headings, backgrounds) | no focal point | accent ≤ 10%, one home |
| C4 [H] | Gradient text on the headline | trend-cliché + contrast risk | solid ink; let composition impress |
| C5 [M] | Rainbow chart palettes / default library blues and reds | visual noise; no palette identity | derive chart hues from palette; patterns + direct labels |
| C6 [M] | Dark mode = inverted light mode | shadows and borders break; looks broken | re-derive ladder; elevation via lightness |
| C7 [H] | Status by color alone (red dot = error) | inaccessible | dot + label + shape |
| C8 [M] | Glow/neon shadows as default depth | AI-kitsch | system: glow only for primary focus |
| C9 [L] | Brand hue drifting across the page (three different "brand blues") | undermines system | one accent token |

## D. Layout & space defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| D1 [C] | Horizontal scroll at 360px; content clipped; `100vh` hero hiding CTA on mobile | broken, not "responsive" | test 360; `100svh`; fix offending box |
| D2 [H] | Uniform spacing everywhere (all margins 24) | no grouping, no rhythm | 1.5× proximity law; 7–9-step scale |
| D3 [H] | Three equal cards as the whole argument | filler as structure | asymmetric features, bento with hierarchy, editorial river |
| D4 [H] | Desktop simply stacked on mobile (side-by-side becomes vertical list) | ignores mobile as a medium | recompose leader/full-bleed/split→toggle |
| D5 [M] | Symmetrical 50/50 hero with everything centered | a shrug in layout form | asymmetry; one focal side |
| D6 [M] | Card inside card inside card | visual noise | flatten one layer; use rules |
| D7 [L] | Misaligned baselines across columns | subconscious sloppiness | shared type scale, alignment checks |
| D8 [H] | Every section same height/padding/background | no macro-rhythm; readers lose place | vary section density; full-bleed breaks; tonal shifts |

## E. Shape & surface defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| E1 [H] | Random radius mix (4, 14, 20, 50 along pills) | no system | radius ladder defined by nesting |
| E2 [H] | Same shadow on everything; floating cards on a floating page | false depth | one elevation logic; shadows for interactive layers only |
| E3 [H] | Glassmorphism as the default surface | decorative, weakens contrast | use only with a stated reason + contrast fallback |
| E4 [M] | Border + shadow + gradient on the same card | gilding | pick one depth signal |
| E5 [M] | Icons from 3 different stroke systems / emoji icons | inconsistency reads amateur | one icon set, consistent stroke ≤ 1.75px |
| E6 [L] | Noise on everything including text | muddiness | grain on grounds only, 3–5% |

## F. Motion defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| F1 [C] | `transition: all` + 300ms on everything; default `ease` | the "default AI" feel | curated curves/durations per interaction |
| F2 [H] | Animating width/height/top/left | jank | transform/opacity only |
| F3 [H] | No `prefers-reduced-motion` handling | accessibility failure | real reduced alternative |
| F4 [M] | Parallax on text/UI (not on media) | nausea + illegibility | media-only or none |
| F5 [M] | Entrance animation on every element, long delays | user waits for content | one choreography ≤ 900ms |
| F6 [M] | Scroll-jacking (wheel hijack, snap traps) | hostile | native scroll; optional subtle links |
| F7 [L] | Hover effects slower than 200ms | feels laggy | 120–200ms feedback |

## G. Interaction & state defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| G1 [C] | `href="#"` dead links; buttons that do nothing | prototype pretending to be product | real targets or non-interactive visuals |
| G2 [C] | `outline: none` without replacement | keyboard users lost | visible focus ring ≥ 3:1 |
| G3 [H] | Missing loading/empty/error/disabled states | incomplete under real conditions | state matrix per component |
| G4 [H] | Divs as buttons/links; no keyboard support | broken semantics | real `<button>`, `<a>` |
| G5 [H] | Form without labels (placeholder as label) | inaccessible + forgettable | persistent labels |
| G6 [M] | Hover-only information | touch/keyboard lose it | always visible or on tap |
| G7 [M] | Target < 24px; links glued together | motor difficulty | ≥ 44px targets, spacing |
| G8 [L] | Cursor followers, custom cursors that block | gimmick | only if it is the concept |

## H. Production defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| H1 [H] | Missing `lang`, title, meta description, favicon | unfinished product | ship the head |
| H2 [H] | Console errors; JS throwing on one path | broken | guard code, test all interactions |
| H3 [M] | Web fonts without preconnect/swap; 4 families loaded | slow first paint | 2 families, swap |
| H4 [M] | Images without dimensions / aspect-ratio | layout shift | reserve space |
| H5 [M] | `overflow-x: clip` hiding a real overflow bug | symptom suppression | fix layout |
| H6 [L] | Random comments narrating code | noise | comment only non-obvious intent |
| H7 [H] | Framework loaded for a static page | weight without value | vanilla or justify |
| H8 [M] | No dark mode when the brand/context implies it (dashboards, dev tools) | incomplete system | re-derived dark tokens |

## I. Copy & content defects

| Se | Sintoma | Por que falha | Correção |
|---|---|---|---|
| I1 [C] | Invented credentials, fake awards, medical/financial promises | unethical/illegal risk | no fabricated claims |
| I2 [H] | pt-BR with English tone ("Bem-vindo ao nosso website") or wrong currency/date | breaks the spell | native idiom, R$, correct dates |
| I3 [H] | CTA labels like "Clique aqui", "Saiba mais" | zero information | verb + object |
| I4 [M] | All headings the same rhetorical pattern | monotony | vary: claim, question, number |
| I5 [M] | Duplicated copy across sections (repeated value prop) | padding | one idea per section |
| I6 [M] | Testimonials with generic names + vague praise | reads fabricated | specific, plausible, or omit |
| I7 [L] | Exclamation marks and "incrível" inflation | undermines confidence | restraint |

---

## J. The 60-second triage

1. **Grayscale screenshot** → value hierarchy present? (A3/B1/C2)
2. **Squint** → one focal mass and a clear path? (A3/D5)
3. **Scroll at 360px** → recomposed or stacked? overflow? (D1/D4)
4. **Tab through** → focus visible, order sane? (G2)
5. **Count visual ideas** → more than 3? cut. (A4)
6. **Read only headings** → do they tell a story with specifics? (A6/I3)
7. **Hover every control** → states exist, ≤ 200ms, no `transition: all`? (F1/G3)
8. **Ask "which studio?"** → if "which template?", back to M1.

---

## K. Severity → action

- **Any [C]:** deliverable fails. Fix before shipping. No exceptions.
- **≥ 3 [H] or any [H] in hierarchy/typography/color:** fix; rubric cannot exceed 89.
- **[M]:** fix if time permits within loop; else log in delivery message under "next levers".
- **[L]:** polish pass; these are the last 5 points between 95 and 100.
