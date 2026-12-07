# QILO-UI

**QILO Design** — uma skill de *design engineering* para agentes de IA que transforma prompt vago em design de estúdio, com craft medido e verificação executável.

```
prompt:  "faz um site pra minha cafeteria"
saída:   Casa Amora — direção editorial assimétrica, bone + terracota,
         Fraunces + Archivo, capítulos numerados, dark mode re-derivado.
         rubrica 95/100 · slopscan 0 críticos · craft index 93
```

Sem perguntas de volta. Sem lorem ipsum. Sem gradiente roxo.

---

## O problema

Agentes de IA produzem, por padrão, o mesmo design: hero centralizado, gradiente roxo-azul, dois botões-pílula, três cards iguais com emoji, tudo espaçado igual. É *funcional* e *intercambiável*. Skills de design prontas atacam isso com um prompt maior — e caem no mesmo lugar, porque **opinião não é procedimento** e **estética não é verificável**.

## A solução

A QILO Design é um sistema com sete camadas que se reforçam:

| Camada | Mecanismo | Resultado |
|---|---|---|
| **Loop** | 7 movimentos com critério de saída (BREAK → THESIS → SYSTEM → COMPOSITION → BUILD → ASCEND → AUDIT) | nenhum código sem tese |
| **Direção** | 12 perfis × 5 eixos + anti-clichê por categoria + teste da categoria | design que ninguém adivinharia pelo segmento |
| **Craft** | pisos numéricos: escala tipográfica, ritmo de espaço 1.5×, OKLCH, 160–320 ms, AA | qualidade mensurável, não “feels premium” |
| **Verificação** | `slopscan` (anti-slop) + `craft_check` (0–100) + rubrica de 100 pontos | o gate decide, não o entusiasmo |
| **Cor** | `theme.py`: OKLCH → hex com correção automática de contraste | AA garantido por matemática |
| **Calibração** | exemplos antes/depois + catálogo de defeitos + testes perceptuais | julgamento treinável |
| **Prova** | 30 evals A/B cega + 19 testes de unidade + fixtures regressivas | “melhor que o padrão” é medido, não afirmado |

Detalhes completos em [`skills/qilo-design/README.md`](skills/qilo-design/README.md).

---

## Início rápido

```bash
git clone https://github.com/Eliene-byte/QILO-UI.git
cd QILO-UI

# instalar (Claude Code, projeto)
mkdir -p .claude/skills && cp -r skills/qilo-design .claude/skills/

# verificar
python3 skills/qilo-design/scripts/validate_skill.py
```

Instruções para Codex, Cursor, Gemini e claude.ai em [`INSTALL.md`](INSTALL.md).

### Já sem instalar: experimente as ferramentas

```bash
cd skills/qilo-design

# paleta com contraste garantido (corrige o que falhar)
python3 scripts/theme.py build --world terracotta-sun --mode dark

# auditoria completa de um HTML
python3 scripts/slopscan.py examples/casa-amora.html --strict
python3 scripts/craft_check.py examples/casa-amora.html

# o pior caso, detectado
python3 scripts/slopscan.py scripts/tests/slop-fixture.html --strict   # exit 1, 7 críticos

# testes de regressão
python3 -m unittest discover -s scripts/tests -v                        # 19 OK
```

---

## Exemplos

| Arquivo | O que demonstra | Gates |
|---|---|---|
| [`examples/casa-amora.html`](skills/qilo-design/examples/casa-amora.html) | cafeteria em Natal — direção editorial, dark mode re-derivado, menu como conteúdo | 0 críticos · craft 93 |
| [`examples/before-after.html`](skills/qilo-design/examples/before-after.html) | o mesmo brief em dois níveis, lado a lado, com diagnóstico linha a linha | 0 críticos · craft 91 |
| [`assets/template.html`](skills/qilo-design/assets/template.html) | esqueleto com todos os pisos implementados | 0 críticos · craft 100 |
| [`evals/prompts.md`](skills/qilo-design/evals/prompts.md) | 30 prompts + protocolo de avaliação A/B cega | — |

---

## Estrutura do repositório

```
QILO-UI/
├── skills/qilo-design/       # a skill (padrão Agent Skills)
│   ├── SKILL.md              # o cérebro
│   ├── references/           # 7 documentos de profundidade
│   ├── scripts/              # theme · slopscan · craft_check · validators + testes
│   ├── assets/               # template + schema de tokens
│   ├── examples/             # casos de calibração
│   └── evals/                # prompts e protocolo A/B
├── .github/workflows/        # CI: valida skill + roda testes
├── INSTALL.md                # instalação por agente
└── README.md
```

---

## Os gates (o que “pronto” significa)

| Gate | Critério | Ferramenta |
|---|---|---|
| Anti-slop | 0 defeitos críticos, 0 high | `slopscan --strict` |
| Craft estático | índice ≥ 85 | `craft_check` |
| Rubrica perceptual | ≥ 90 (≥ 94 premium) | `references/quality-rubric.md` |
| Responsivo | 360 → 1920, sem overflow | verificação visual |
| Acessibilidade | WCAG 2.2 AA | `theme.py check` + rubrica |

Qualquer defeito crítico reprova o deliverable inteiro — exatamente como faz um bom diretor de arte.

---

## Compatibilidade

Skill no padrão aberto **Agent Skills**: Claude Code, claude.ai, Codex CLI, Cursor, Cline, Windsurf, Gemini CLI ou qualquer agente que leia arquivos. Scripts exigem apenas Python 3.9+ (biblioteca padrão).

## Licença

MIT.
