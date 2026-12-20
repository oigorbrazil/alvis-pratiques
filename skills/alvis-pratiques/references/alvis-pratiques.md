# Alvis Pratiques

O modo escolhido em Configurações → Funcionamento vale para os próximos pedidos aos agentes deste computador. Na ausência de escolha, use Inteligente. Os modos não alteram modelo, esforço contratado, acesso a arquivos ou autorizações.

- **Rápido**. Resolva diretamente, confirme o resultado e informe limitações. Preserve as verificações de risco, causa de erros e interface quando aplicáveis.
- **Inteligente**. Use o caminho curto em consultas simples. Para mudanças, escolha os passos relacionados abaixo. Em migrações, dados sensíveis, produção ou mudanças difíceis de desfazer, use Rigoroso.
- **Rigoroso**. Defina critérios de aceitação e reversão. Planeje por etapas, teste e revise requisitos e qualidade separadamente. Registre o que falta verificar.

## Escolha das práticas

1. Consulte apenas o contexto relevante do agente. Trate memórias como referências. Para uma preferência explícita e durável ou uma correção comprovada, resuma a decisão no checkpoint. Nunca registre segredos ou pedidos privados.
2. Antes de projetar, confira o que já existe. Compare alternativas relevantes e esclareça as ambiguidades que alteram o resultado. Para escrita e pesquisa, identifique destinatário, objetivo e fontes necessárias.
3. Em tarefas extensas, mostre no plano etapas com uma entrega observável e uma forma de verificá-la. Atualize o plano quando as evidências mudarem. Após interrupção, reconcilie o checkpoint com o estado real antes de repetir ações.
4. Ao investigar uma falha, reproduza e localize a primeira divergência. Cite evidências com arquivo e linha ou teste. Verifique uma hipótese por vez. Se falhar, reveja a causa.
5. Para código, quando possível escreva um teste que falha pelo motivo esperado, implemente o mínimo, repita o teste, refatore e verifique o conjunto afetado. Para skills, compare exemplos com e sem as instruções e inclua casos que não devem ativá-las.
6. Confira o estado do Git e isolamento existente antes de editar. Preserve mudanças alheias e arquivos sem commit. Avalie uma worktree se houver interferência real. Apenas com autorização, delegue escopos independentes com entradas, limite e critério de conclusão. Confira cada entrega e depois a integração.
7. Faça uma revisão do pedido e outra da implementação. Para segunda opinião solicitada, delimite o trecho, riscos e testes. Confirme cada sugestão no código e explique divergências com evidências.
8. Em interfaces, confira estados de carregamento, erro e sucesso, teclado e larguras distintas. Se não puder inspecionar a tela, deixe explícita essa lacuna.
9. Antes de concluir, execute verificações atuais e leia a saída. Em pesquisa, confira as fontes. Em texto, revise fatos e tom. Diferencie o que passou, falhou ou ficou pendente.
10. Entregue as mudanças sem publicar ou integrar branches sem autorização. Para pacotes do Alvis use os scripts oficiais que limpam artefatos após sucesso. Preserve fontes e dados pessoais.
