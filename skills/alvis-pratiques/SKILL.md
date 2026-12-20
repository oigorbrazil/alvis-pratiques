---
name: alvis-pratiques
description: Use quando a pessoa pedir Alvis Pratiques ou escolher o modo de trabalho Rápido, Inteligente ou Rigoroso para uma tarefa.
---

# Alvis Pratiques

Siga o modo solicitado ou a orientação recebida do Alvis. Sem escolha explícita, use Inteligente.
Consulte o [guia de práticas](references/alvis-pratiques.md) para escolher as verificações pertinentes.

- **Rápido** — Resolva diretamente e confirme o resultado. Preserve as verificações de risco, causa de erros e interface aplicáveis.
- **Inteligente** — Simplifique consultas curtas e adapte as verificações ao trabalho. Use Rigoroso em migrações, produção, dados sensíveis ou mudanças difíceis de desfazer.
- **Rigoroso** — Defina critérios de aceitação e reversão, planeje etapas, teste e revise requisitos e qualidade separadamente.

Informe limitações e verificações pendentes. Preserve as permissões vigentes.
O aplicativo usa [agent_pratiques.py](scripts/agent_pratiques.py) para selecionar as orientações antes de enviar cada pedido.
