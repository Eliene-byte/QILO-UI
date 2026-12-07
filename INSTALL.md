# Instalar a skill QILO Design

A QILO Design é uma **Agent Skill** (padrão aberto `SKILL.md`). Escolha o seu agente.

---

## Claude Code

```bash
# no projeto (versionável)
mkdir -p .claude/skills
cp -r skills/qilo-design .claude/skills/

# ou global
mkdir -p ~/.claude/skills
cp -r skills/qilo-design ~/.claude/skills/
```

Reinicie a sessão. Verifique com `/skills` (a skill deve aparecer como `qilo-design`) ou peça: *“o que você sabe fazer com a skill qilo-design?”*.

## claude.ai (web/app)

1. Empacote a skill:
   ```bash
   cd skills && zip -r qilo-design.zip qilo-design
   ```
2. **Settings → Capabilities → Skills → Upload** → selecione `qilo-design.zip`.
3. Ative a skill no seletor do chat.

## Codex CLI / OpenAI

```bash
mkdir -p ~/.codex/skills
cp -r skills/qilo-design ~/.codex/skills/
```

O Codex lê `SKILL.md` automaticamente. Se desejar metadados de UI, crie `agents/openai.yaml` ao lado do `SKILL.md`:

```yaml
name: QILO Design
description: Design engineering senior — do prompt vago ao design de estúdio.
icon: palette
```

## Cursor / Cline / Windsurf / Continue

Copie como regra:

```bash
# Cursor (regra de projeto)
mkdir -p .cursor/rules
cp skills/qilo-design/SKILL.md .cursor/rules/qilo-design.mdc
```

Mantenha `skills/qilo-design/references/` e `scripts/` no repositório: o agente consulta sob demanda. Cole no topo do arquivo de regra:

```markdown
Sempre que o pedido envolver criar, redesenhar ou avaliar interfaces,
siga skills/qilo-design/SKILL.md e consulte references/ conforme indicado.
```

## Gemini CLI / outros agentes com skills

```bash
mkdir -p ~/.gemini/skills   # ou o diretório de skills do seu agente
cp -r skills/qilo-design ~/.gemini/skills/
```

## Qualquer agente com “instructions”

1. Cole o conteúdo de `skills/qilo-design/SKILL.md` nas instruções de sistema.
2. Deixe a pasta `skills/qilo-design/` acessível ao agente (referências e scripts).
3. Se o agente não tiver acesso a arquivos, use a versão compacta gerada por:
   ```bash
   python3 skills/qilo-design/scripts/validate_skill.py --json
   ```

---

## Verificar a instalação

```bash
python3 skills/qilo-design/scripts/validate_skill.py
# → result: PASS
```

Teste rápido:

> “faz uma landing page para uma marca de café em Natal”

Resposta esperada: **zero perguntas**, uma direção de arte nomeada, um arquivo HTML autocontido e um relatório `rubric … · slopscan … · static index …`.

## Requisitos

| Componente | Requisito |
|---|---|
| `SKILL.md` + `references/` | nenhum (texto puro) |
| `scripts/*.py` | Python 3.9+ (só biblioteca padrão) |
| `scripts/tests` | Python 3.9+ |

Sem dependências, sem rede, sem chaves de API.

## Solução de problemas

| Sintoma | Causa provável | Correção |
|---|---|---|
| Skill não aparece | pasta no nível errado | o caminho deve ser `.../skills/qilo-design/SKILL.md` |
| Nome rejeitado | `name` ≠ nome da pasta | mantenha `qilo-design` |
| `validate_skill.py` falha | referência quebrada | o validador indica o arquivo exato |
| Agente ignora a skill | descrição não casa com o pedido | reforce: “use a skill qilo-design” |
| Script não roda | Python < 3.9 | atualize o Python |

## Desinstalar

```bash
rm -rf ~/.claude/skills/qilo-design      # Claude Code global
rm -rf .claude/skills/qilo-design        # Claude Code projeto
# claude.ai: Settings → Capabilities → Skills → remover
```
