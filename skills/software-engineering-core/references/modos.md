# Calibrar esforço em casos ambíguos

| Pedido | Escolha e limite |
|---|---|
| Corrigir acento na tela de pagamento | ECO se for texto isolado. Verificar interpolação e exibição. |
| Incluir filtro opcional em listagem | STANDARD. Exercitar filtro preenchido e ausente, paginação e resultado vazio. |
| Ajustar uma condição que filtra dados por organização | PRO. Testar isolamento entre organizações e ausência de alteração indevida. |
| Auditar somente o módulo de exportação | AUDIT. Rastrear entrada até saída, permissões e dados expostos. Delimitar exclusões e não corrigir sem escopo para isso. |
| Investigar falha rara sem causa conhecida | Começar focalmente em STANDARD. Passar a PRO se houver indícios de perda, duplicação ou impacto crítico. |

## Economizar com evidência

Antes de expandir, identificar qual decisão depende do próximo arquivo ou teste. Preferir busca por símbolo e trechos com linhas de contexto. Em mudança de contrato público, incluir consumidores indiretos e configurações relevantes. Evitar despejar logs inteiros ou reabrir referências sem alterações.

Se o usuário definir um orçamento, verificar se há medição real. Sem contador, declarar que o limite é aproximado. Priorizar segurança, correção e evidência. Se o limite impedir validação, entregar estado parcial explícito. Não transformar tempo, palavras ou arquivos em números fictícios de tokens.

Ao comparar economia, usar tarefas equivalentes, mesmo modelo e mesmo critério de aceite. Incluir retrabalho, resultados de testes e falhas. Registrar somente métricas disponíveis. Uma resposta curta sozinha não comprova economia.
