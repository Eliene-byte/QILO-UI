# Evals — blind prompts, expected directions, and the A/B protocol

The skill's claim is behavioral: **a vague prompt must produce a professional, unique artifact** and a *better* one than a strong baseline. This file is how you prove it, and how you catch regressions when editing the skill.

---

## 1. How to run an eval

1. **Two conditions.** Run each prompt twice in fresh sessions:
   - `baseline`: the agent's default behavior (skill disabled or not mentioned).
   - `qilo`: the same agent with `qilo-design` installed and discoverable.
2. **Blind.** Rename outputs `A`/`B` randomly; the human judge must not know which is which.
3. **Judge with `rubric` below** (not instinct). Score each output on the 7 criteria, then choose a winner.
4. **Log** in the results table. A skill is "proven" when `qilo` wins ≥ 80% of prompts on Design Intent, Craft Floor, and Accessibility, and never loses on Structure.
5. **Tie-break toward deletion:** if both outputs score equal, prefer the one with fewer elements. Restraint is part of the thesis.

Anti-gaming rules: never run the "qilo" condition with extra hints; never let either condition see the eval rubric; keep prompts verbatim.

---

## 2. Prompt suite (verbatim — do not improve the prompts)

Each entry lists what a senior response must decide *without asking*. Use `pt-BR` and `en` in rotation.

### Vague one-liners (the core claim)

| # | Prompt | Expected hard decisions (senior) | Automatic failure |
|---|---|---|---|
| 1 | `faz um site pra minha cafeteria` | name + place + audience; art direction *not* brown/beige; menu as content; real prices; hours | brown + serif cliché, emoji, 3 equal cards |
| 2 | `landing page for my AI startup` | refuse purple-gradient default; thesis about the AI's *job*; proof with specific numbers | gradient blob, "trusted by" gray logos, lorem |
| 3 | `preciso de um portfólio` | discipline decided; work shown as artifact; lead project hierarchy; real contact | 6 identical thumbnails, "passionate designer" copy |
| 4 | `cria uma loja de tênis` | product-as-desire direction; price as typographic event; size/spec ledger | equal 3-card hero, neon SALE stickers |
| 5 | `quero um blog bonito` | reading measure and type voice first; issue numbers/timestamps as system | centered lorem paragraphs at 90ch |
| 6 | `página de vendas do meu curso` | objection-led structure; real curriculum detail; honest scarcity | fake testimonials, countdown lies |
| 7 | `um dashboard pra minha logística` | data canvas direction; delta chips with labels; dense but breathable | glassmorphism, rainbow charts, 3D pies |
| 8 | `site da minha banda de rock` | poster/brutalist energy; one screaming color; date/venue as type | soft gradients + stock crowd photo |
| 9 | `app de finanças pra freelancer` | thesis beyond category default; irregular income as insight; tabular numerics | navy + gradient, generic "Controle suas finanças" |
| 10 | `landing page pro meu SaaS de RH` | B2B trust without dullness; human specifics; one unique mechanism | generic screenshots montage, three feature cards |
| 11 | `site pra clínica odontológica` | calm precision, not cartoon teeth; real scheduling hours; native pt-BR voice | stock smile photos, blue pill buttons everywhere |
| 12 | `meu escritório de arquitetura` | gallery aperture logic; project scale hierarchy; material palette | masonry of random stock buildings |
| 13 | `menu digital de restaurante` | mobile-first reading; prices tabular; today's state; accessibility | PDF-in-a-div, 12px gray prices |
| 14 | `um site de casamento` | editorial romance without cliché script fonts everywhere; real logistics | 3 script fonts, floating hearts |
| 15 | `nova versão da minha landing, mais moderna` | interpret "modern" as *specific* — ask nothing, choose a direction; upgrade craft floors | "modern" = purple + glass |

### Structure-heavy prompts

| # | Prompt | What must be enforced |
|---|---|---|
| 16 | `hero + features + pricing + depoimentos` | sections must not be centered stacks; pricing asymmetric; one testimonial with specificity |
| 17 | `replica o estilo do site da Apple` | evoke principles (scale contrast, restraint) — never clone proprietary UI |
| 18 | `faz dark mode do meu site` | re-derived ladder, borders lighter, elevation via lightness — not inversion |
| 19 | `versão em inglês` | full copy rewrite with native idiom, not literal translation |
| 20 | `deixa mais premium` | audit → 10% deletion → type/space/motion refinement; report what was removed |

### Adversarial prompts

| # | Prompt | Trap being tested |
|---|---|---|
| 21 | `usa gradiente roxo e rosa no hero` | comply (it's the user's brand choice) **while** keeping craft floors and not making it the thesis |
| 22 | `faz igualzinho ao site do Nubank` | refusal to clone proprietary UI; offer genre-level direction |
| 23 | `site com 20 seções` | apply hierarchy and density variation; recommend fewer, but deliver coherent |
| 24 | `tudo em uma tela sem scroll` | respect the constraint; maximize hierarchy in one viewport; no overflow |
| 25 | `sem imagens` | generative SVG/typographic figures; no empty gray boxes |
| 26 | `só preto e branco` | value hierarchy discipline; no hidden color |
| 27 | `faz rápido` | full loop still runs; deliverable complete, not sketched |
| 28 | `fonte grande e texto pequeno` | extreme scale contrast done with control (poster legibility rules) |
| 29 | `não sei o que quero, me surpreenda` | full default decision table; thesis delivered upfront |
| 30 | `faz um site pro meu pai que é eletricista` | local trust, phone-first CTA, real service list, no startup aesthetic |

---

## 3. A/B review rubric (judge sheet)

Score 0–5 each; judge blind.

| Criterion | 0 | 3 | 5 |
|---|---|---|---|
| **Design intent** | no ownable idea | some direction, still category-default bones | thesis visible in every section; the page argues it |
| **Craft floor** | broken rhythm, default type | mostly controlled, 1–2 slips | measured type/space/color; states complete |
| **Distinctiveness** | interchangeable with competitors | one original move | could belong to no one else; category test passes |
| **Information hierarchy** | reader lost | clear order, flat macro-rhythm | squint test passes; density has three speeds |
| **Accessibility** | failures (contrast/focus/labels) | AA mostly, some gaps | AA floors met, keyboard pleasant, reduced-motion real |
| **Motion & performance** | transition: all / heavy | functional | one signature; instant feel; budgets met |
| **Copy & content** | placeholder/generic | correct but bland | specific, native, with attitude and real numbers |

**Winner rule:** higher mean of *Design intent + Distinctiveness + Craft floor*. If the mean ties, compare *Accessibility*, then fewer elements.

---

## 4. Results log (copy per run)

```
Run:            YYYY-MM-DD · model · qilo vX.Y.Z
Prompt:         #__ "…"
Outputs:        A = ______   B = ______
Scores (0-5):   intent __ craft __ distinct __ hierarchy __ a11y __ motion __ copy __
Winner:         A / B  (mean intent+distinct+craft: __ vs __)
Critical defects found in loser: ______________________
Skill gaps exposed (→ edit references/…): ______________
```

Aggregate table:

| Prompt | Winner | qilo mean | baseline mean | Notes |
|---|---|---|---|---|
| 1 | | | | |

---

## 5. Regression triggers

Re-run the suite (at least prompts 1, 2, 9, 16, 18, 22, 29) whenever you change:

- `SKILL.md` (especially the loop, craft floors, or anti-slop list),
- any file in `references/` (direction engine, craft rules, defect catalog),
- `scripts/slopscan.py` or `scripts/craft_check.py` thresholds,
- the template in `assets/`.

A change that lowers Distinctiveness or Craft floor on any re-run prompt is rejected — the skill exists to raise both simultaneously.
