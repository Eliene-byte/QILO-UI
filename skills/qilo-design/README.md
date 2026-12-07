# QILO Design

**Uma skill de design engineering para agentes de IA.** Prompt simples entra, design de estúdio sai: direção de arte decidida, craft medido e auditado, código de produção.

```
você:   "faz um site pra minha cafeteria"
skill:  ── decide nome, público, tese, direção, paleta, tipografia, layout
        ── constrói a página completa, responsiva, acessível
        ── audita com slopscan + craft_check + rubrica 0–100
        ── entrega: "Casa Amora · editorial assimétrico · rubrica 95/100"
```

Sem perguntas de volta. Sem lorem ipsum. Sem gradiente roxo.

---

## Por que ela é diferente

Skills de design comuns são um prompt grande com opiniões. A QILO é um **sistema com gates verificáveis**:

| Camada | O que outras skills têm | O que a QILO tem |
|---|---|---|
| **Processo** | “seja criativo” | loop de 7 movimentos com critério de saída em cada um |
| **Direção de arte** | paletas e fontes genéricas | 12 perfis + 5 eixos + anti-clichê por categoria |
| **Craft** | “use bom espaçamento” | pisos numéricos (escala, ritmo, contraste, movimento) |
| **Unicidade** | estilos para copiar | motor que **deriva** a direção do brand world + teste da categoria |
| **Verificação** | subjetiva | `slopscan` (defeitos críticos) + `craft_check` (índice 0–100) + rubrica 7 dimensões |
| **Cor** | paleta no olho | OKLCH determinístico com **contraste WCAG garantido por matemática** (`theme.py`) |
| **Prova** | “melhor que o padrão” | suite de 30 evals A/B cega + fixtures de regressão + 19 testes de unidade |

O resultado é que a skill não depende só de sorte do modelo: mesmo em um prompt de dez palavras, ela é forçada a **encontrar uma tese específica**, executá-la com disciplina e **provar** que passou pelos gates.

---

## Instalação

A skill segue o padrão aberto **Agent Skills** (`SKILL.md` + `references/` + `scripts/`), compatível com Claude Code, Codex CLI, Cursor, Gemini CLI e qualquer agente que leia arquivos.

### Claude Code / claude.ai
```bash
# projeto
mkdir -p .claude/skills
cp -r skills/qilo-design .claude/skills/
# global (todos os projetos)
cp -r skills/qilo-design ~/.claude/skills/
```
Ou empacote e suba em **Settings → Capabilities → Skills**:
```bash
cd skills && zip -r qilo-design.zip qilo-design
```

### Codex CLI / OpenAI
```bash
mkdir -p ~/.codex/skills
cp -r skills/qilo-design ~/.codex/skills/
```

### Cursor / Cline / Windsurf
Copie `SKILL.md` como **rule** (ou cole o conteúdo em `.cursor/rules/qilo-design.mdc`) e mantenha a pasta `references/` no repositório para consulta sob demanda.

### Qualquer outro agente
Aponte o sistema para `skills/qilo-design/SKILL.md` como instrução de sistema, e deixe a pasta acessível para leitura dos `references/`.

**Verificar instalação:**
```bash
python3 skills/qilo-design/scripts/validate_skill.py
# result: PASS
```

---

## Como usar

### Zero configuração
Basta pedir:
> “faz uma landing page pra minha empresa de energia solar”

O agente carrega a skill, reconstrói o brief, escolhe a direção e entrega a página + o relatório de auditoria.

### Com controle (opcional, nunca obrigatório)
> “faz um site pra cafeteria — usa mundo `terracotta-sun`, perfil editorial, sem dark mode”

### Pedidos que a skill cobre
landing pages · SaaS · dashboards · portfólio · e-commerce · blogs · docs · restaurantes · eventos · newsletters · auth/onboarding · design systems · redesigns · críticas · especificações de design (sem código) · React/Tailwind/Vue/Svelte · mobile · email

---

## Ferramentas incluídas

```bash
# paleta OKLCH com contraste AA garantido (corrige automaticamente)
python3 scripts/theme.py build --world oxblood-bone --mode light
python3 scripts/theme.py build --ground "#F5F1E8" --ink "#17150F" --accent "#6E1E23" --mode dark
python3 scripts/theme.py scales --ratio 1.333 --format css

# auditoria de contraste de tokens em qualquer HTML/CSS
python3 scripts/theme.py check --file site.html

# detector de defeitos genéricos / anti-slop (exit 1 se houver crítico)
python3 scripts/slopscan.py site.html --strict

# índice de craft estático 0–100 (tokens, estados, a11y, responsivo…)
python3 scripts/craft_check.py site.html --min-score 85

# validação da própria skill contra o padrão Agent Skills
python3 scripts/validate_skill.py

# testes de regressão
python3 -m unittest discover -s scripts/tests -v
```

Só biblioteca padrão do Python 3.9+. Sem dependências, sem rede.

---

## Exemplos

| Arquivo | O que é |
|---|---|
| `examples/casa-amora.html` | **calibração forte** — cafeteria em Natal, editorial assimétrico, dark mode re-derivado. rubrica ~95 |
| `examples/before-after.html` | **instrumento de treino** — o mesmo brief em dois níveis, lado a lado, com diagnóstico |
| `examples/shots/` | capturas de referência (SVG + PNG) dos exemplos e da própria galeria |
| `assets/template.html` | esqueleto de partida com todos os pisos de craft já implementados |
| `assets/tokens.schema.json` | contrato de tokens, independente de stack (código, spec, handoff) |

Abra os exemplos no navegador: são autocontidos.

---

## Estrutura

```
qilo-design/
├── SKILL.md                  # o cérebro (~3.2k palavras, progressive disclosure)
├── README.md
├── references/               # profundidade carregada sob demanda
│   ├── art-direction.md      # 12 perfis, 5 eixos, paletas, motivos, composição
│   ├── craft-rules.md        # os números: tipo, cor, espaço, movimento, a11y
│   ├── recipes.md            # 15 arquétipos de página
│   ├── defect-catalog.md     # catálogo [C]/[H]/[M]/[L] de defeitos
│   ├── calibration.md        # julgamento: fraco × forte, micro-diffs
│   ├── output-contracts.md   # contrato por stack (HTML, React, mobile, email…)
│   └── quality-rubric.md     # rubrica de 100 pontos, 7 dimensões
├── scripts/                  # verificação determinística
│   ├── theme.py              # motor OKLCH + contraste automático + escalas
│   ├── slopscan.py           # detector de anti-padrões (crítico/high/medium/low)
│   ├── craft_check.py        # índice de craft 0–100
│   ├── validate_skill.py     # valida a skill contra o padrão
│   └── tests/                # 19 testes + fixture de slop
├── assets/                   # template + schema de tokens
├── examples/                 # casos de calibração completos
├── examples/shots/          # capturas de referência (SVG/PNG)
└── evals/                    # 30 prompts + protocolo de avaliação A/B cega
```

---

## Os gates

Um deliverable da QILO não é “entregue” até:

- `slopscan --strict` → **0 defeitos críticos, 0 high**
- `craft_check` → **índice ≥ 85**
- Rubrica perceptual → **≥ 90** (≥ 94 para premium/hero)
- Responsivo 360→1920 sem overflow · estados completos · AA verificado

Qualquer defeito crítico reprova o trabalho inteiro, independente do resto.

---

## Licença

MIT — use, modifique e distribua. Se você melhorar a skill, rode as evals antes de publicar: a regra é não aceitar mudança que reduza Distinção ou Craft.
