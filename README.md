# Alvis Pratiques

**Três modos de trabalho para agentes de IA, com os 15 protocolos do Superpowers 7.1.0.**

O Alvis Pratiques ajuda o agente a decidir como conduzir um pedido. Uma consulta curta pode terminar com uma resposta direta. Um erro pede reprodução e teste de regressão. Uma migração em produção exige critérios de aceitação, plano de reversão e revisão.

[Instalação](#instalação) · [Modos](#modos) · [Protocolos](#protocolos) · [Terminal](#terminal) · [Testes](#testes)

## Modos

| Modo | Quando usar | Como o agente trabalha |
| --- | --- | --- |
| **Rápido** · `fast` | Consultas e ajustes pontuais | Verifica o essencial e mantém os cuidados com falhas, interface e risco. |
| **Inteligente** · `smart` | Uso diário · padrão | Escolhe o nível pelo tamanho, tipo e risco do pedido. Combina protocolos conforme a tarefa. |
| **Rigoroso** · `rigorous` | Migrações, produção e alterações difíceis de reverter | Define aceitação e reversão, planeja por etapas e revisa requisitos e qualidade separadamente. |

No Alvis, escolha o modo em **Configurações → Funcionamento → Alvis Pratiques**. A escolha vale para os próximos pedidos de texto. Modelo, esforço contratado e permissões permanecem iguais.

### O que muda na prática

| Pedido no Inteligente | Nível escolhido | Fluxo sugerido |
| --- | --- | --- |
| “Resuma este texto.” | Rápido | Resposta direta e conferência. |
| “Corrija a falha na tela de login.” | Inteligente | Reproduzir, isolar a causa, testar a correção e conferir a interface. |
| “Execute o plano aprovado.” | Inteligente | Conferir o plano, acompanhar as tarefas e verificar cada entrega. |
| “Migre o banco de dados em produção.” | Rigoroso | Planejar a reversão, conferir isolamento, testar, revisar e verificar. |

O seletor reconhece sinais em português e inglês. Em `smart`, quatro ou mais itens de lista ou sinais de risco elevam o nível para Rigoroso. Um pedido acima de 320 caracteres recebe pelo menos o nível intermediário. Os modos explícitos têm prioridade. O agente confere a intenção antes de agir.

## Instalação

A pasta instalável é [skills/alvis-pratiques](skills/alvis-pratiques). Mantenha `SKILL.md`, `references/` e `scripts/` juntos. Os protocolos estão incluídos e podem ser lidos offline.

**Windows · PowerShell**

Em uma pasta de sua escolha, clone o projeto e vincule a skill ao cliente. O exemplo usa o diretório de skills compartilhado pelo Codex. Para o Claude Code, use `$HOME/.claude/skills` como destino.

```powershell
git clone https://github.com/oigorbrazil/alvis-pratiques.git
$origem = (Resolve-Path './alvis-pratiques/skills/alvis-pratiques').Path
$destino = "$HOME/.agents/skills"
New-Item -ItemType Directory -Force -Path $destino | Out-Null
New-Item -ItemType Junction -Path "$destino/alvis-pratiques" -Target $origem
```

**macOS e Linux · terminal**

```sh
git clone https://github.com/oigorbrazil/alvis-pratiques.git
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/alvis-pratiques/skills/alvis-pratiques" "$HOME/.agents/skills/alvis-pratiques"
```

Se o destino já existir, confira a instalação atual antes de criar outro vínculo. Para atualizar uma instalação vinculada, execute `git pull --ff-only` na raiz do clone. Abra uma nova sessão do cliente e peça, por exemplo, **“Use Alvis Pratiques no modo Inteligente para revisar este PR.”**

### Integração com o aplicativo

O [módulo Python](skills/alvis-pratiques/scripts/agent_pratiques.py) preserva as funções `select(mode, prompt)` e `guidance(mode, prompt, private=False)`. A primeira escolhe o nível. A segunda monta as orientações que o Alvis envia ao agente. O valor interno `standard` corresponde ao nível intermediário do Inteligente.

O módulo procura a biblioteca junto à skill e depois em `~/.agents/skills/alvis-pratiques` e `~/.claude/skills/alvis-pratiques`. Se ela faltar, avisa o agente e mantém orientações básicas. A instalação da skill não atualiza o executável do Alvis. A seleção automática pelo aplicativo requer uma versão que use este módulo.

## Protocolos

O [guia em português](skills/alvis-pratiques/references/alvis-pratiques.md) explica as etapas e os critérios de uso. Os textos integrais, modelos e auxiliares estão em inglês. O agente abre o material de cada etapa conforme a necessidade. Para escolher diretamente, peça **“Use superpowers:systematic-debugging para investigar a regressão.”**

| Etapa | Protocolos disponíveis |
| --- | --- |
| Preparação | [Seleção de práticas](skills/alvis-pratiques/references/superpowers/using-superpowers/protocol.md) · [Exploração de ideias](skills/alvis-pratiques/references/superpowers/brainstorming/protocol.md) · [Escrita de planos](skills/alvis-pratiques/references/superpowers/writing-plans/protocol.md) |
| Implementação | [Worktrees Git](skills/alvis-pratiques/references/superpowers/using-git-worktrees/protocol.md) · [Execução de planos](skills/alvis-pratiques/references/superpowers/executing-plans/protocol.md) · [Desenvolvimento orientado a testes](skills/alvis-pratiques/references/superpowers/test-driven-development/protocol.md) |
| Colaboração | [Desenvolvimento com subagentes](skills/alvis-pratiques/references/superpowers/subagent-driven-development/protocol.md) · [Agentes em paralelo](skills/alvis-pratiques/references/superpowers/dispatching-parallel-agents/protocol.md) |
| Qualidade | [Depuração sistemática](skills/alvis-pratiques/references/superpowers/systematic-debugging/protocol.md) · [Solicitação de revisão](skills/alvis-pratiques/references/superpowers/requesting-code-review/protocol.md) · [Análise de feedback](skills/alvis-pratiques/references/superpowers/receiving-code-review/protocol.md) |
| Entrega | [Verificação final](skills/alvis-pratiques/references/superpowers/verification-before-completion/protocol.md) · [Encerramento de branch](skills/alvis-pratiques/references/superpowers/finishing-a-development-branch/protocol.md) |
| Manutenção | [Criação de skills](skills/alvis-pratiques/references/superpowers/writing-skills/protocol.md) · [Diagnóstico de sessões](skills/alvis-pratiques/references/superpowers/diagnosing-superpowers/protocol.md) |

## Terminal

A partir da raiz do repositório, use Python 3.9 ou superior. No Windows, substitua `python` por `py -3` se necessário. O seletor usa apenas a biblioteca padrão.

```sh
python skills/alvis-pratiques/scripts/agent_pratiques.py --list
python skills/alvis-pratiques/scripts/agent_pratiques.py --mode smart "Corrija a falha na tela"
python skills/alvis-pratiques/scripts/agent_pratiques.py --show systematic-debugging
```

O terminal mostra a seleção ou o protocolo completo. O agente e as ferramentas do cliente executam o trabalho. Os auxiliares de planos e revisão usam Git e Bash. O [auxiliar visual](skills/alvis-pratiques/references/superpowers/brainstorming/visual-companion.md) usa Node.js e Bash. A renderização de diagramas requer Node.js e Graphviz.

### Permissões e privacidade

- A delegação depende do suporte do cliente e de autorização. Sem subagentes, o agente pode executar e revisar localmente.
- A escolha de um modo não autoriza publicar, descartar trabalho ou alterar o Git.
- `--private` orienta o agente a omitir registros privados. O histórico do terminal pode guardar argumentos. Para conteúdo sensível, consulte o guia sem colocar o pedido na linha de comando.
- Antes de compartilhar um diagnóstico, confira o recorte da sessão e remova dados pessoais e segredos.

## Testes

```sh
python -B -m unittest discover -s tests -v
```

A suíte cobre os modos, os 15 protocolos, a seleção por tarefa, a privacidade, a ausência da biblioteca e a interface de terminal. Os testes de integração usam um repositório Git temporário e verificam o auxiliar visual sem abrir uma porta. Casos que exigem ferramentas ausentes aparecem como ignorados.

## Créditos

O Alvis Pratiques incorpora os 15 módulos da distribuição **Superpowers 7.1.0** de [Jesse Vincent](https://github.com/obra/superpowers), sob [licença MIT](skills/alvis-pratiques/references/superpowers/LICENSE). Consulte a [nota de integração](skills/alvis-pratiques/references/superpowers/NOTICE.md) para conhecer as adaptações.
