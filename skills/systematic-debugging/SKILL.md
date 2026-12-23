---
name: systematic-debugging
description: "Reproduzir falhas e demonstrar a causa raiz. Usar para investigar por que um pedido aparece duas vezes e tarefas equivalentes em projetos novos ou existentes."
---

# Diagnóstico de bugs

1. Fixar versão, ambiente, passos, esperado e observado. Preservar evidências sanitizadas. Medir frequência se intermitente.
2. Reduzir o exemplo e rastrear a primeira divergência entre entrada e efeito. Ordenar hipóteses por evidência. Para cada uma definir observação que a refutaria e variar um fator por vez.
3. Confirmar causalidade com teste de regressão ou experimento controlado. Corrigir na origem e remover instrumentação temporária.
4. Reexecutar reprodução e fluxos vizinhos. Explicar gatilho, mecanismo, impacto e prevenção. Se inconclusivo, indicar a próxima medição discriminante.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
