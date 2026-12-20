---
name: alvis-pratiques
description: Use quando pedirem Alvis Pratiques, um dos modos Rápido, Inteligente ou Rigoroso, ou um fluxo do Superpowers pelo Alvis para projetar, planejar, implementar, depurar, testar ou revisar trabalho.
---

# Alvis Pratiques

Identifique o pedido e o modo escolhido. Use Inteligente por padrão. Uma indicação de nível enviada pelo aplicativo já reflete a seleção para aquele pedido. Mantenha o modelo, as permissões e o escopo do usuário.

1. **Selecione o fluxo.** Se o Alvis indicou protocolos, use essa seleção. Caso contrário, consulte o [guia](references/alvis-pratiques.md) ou execute `python scripts/agent_pratiques.py --mode smart "descrição sem dados privados"` a partir da pasta da skill. Para um pedido privado, escolha pelo guia sem passar o conteúdo ao terminal.
2. **Aplique os protocolos.** Abra `references/superpowers/<nome>/protocol.md` ao iniciar cada etapa pertinente. Um pedido explícito como `superpowers:systematic-debugging` escolhe o protocolo em qualquer modo. Resolva referências a outros módulos nesse mesmo diretório. Use seus modelos e scripts quando a tarefa exigir. Não reabra etapas já concluídas sem evidência nova.
3. **Respeite o modo.** No Rápido, faça a menor verificação suficiente e preserve a investigação de falhas e os cuidados de risco. No Inteligente, aumente o rigor segundo o pedido. No Rigoroso, defina aceitação e reversão, planeje, verifique e revise requisitos e qualidade separadamente.
4. **Preserve os limites.** Os módulos não concedem permissões. Aplique as regras do projeto e do cliente antes dos exemplos originais. Delegação, escrita em Git e publicação exigem autorização. Se não houver subagentes disponíveis ou autorizados, execute localmente e identifique a autorrevisão. Para consultas, explique o fluxo sem iniciar mudanças.
5. **Conclua com evidências.** Confira resultados atuais, falhas e lacunas. Não registre material privado nem envie diagnósticos a terceiros sem autorização.

O [seletor](scripts/agent_pratiques.py) sugere etapas ao agente. Se um módulo ou uma ferramenta estiver indisponível, explique o efeito e siga pelas etapas viáveis.
