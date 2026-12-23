---
name: observability-resilience
description: "Diagnosticar falhas parciais com métricas, logs e traces. Usar para tratar timeout de pagamento sem duplicar cobranças e tarefas equivalentes em projetos novos ou existentes."
---

# Resiliência

1. Mapear dependências, falhas parciais e objetivo de serviço. Distribuir orçamento de tempo entre chamadas e propagá-lo com cancelamento.
2. Classificar erros permanentes, transitórios e resultados desconhecidos. Repetir apenas operações seguras com limite, backoff e jitter. Isolar filas e considerar circuit breaker e degradação controlada.
3. Correlacionar logs estruturados, métricas e traces com identificadores opacos. Remover dados pessoais e segredos. Evitar rótulos de alta cardinalidade.
4. Simular indisponibilidade e recuperação local. Verificar limites de repetição, ausência de efeitos duplicados, alerta acionável e reconciliação.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
