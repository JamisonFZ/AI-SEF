---
name: testing-qa
description: "Projetar testes de comportamento, integração e regressão. Usar para testar o reenvio de uma operação sem duplicar efeitos e tarefas equivalentes em projetos novos ou existentes."
---

# Testes e QA

1. Converter requisitos em cenários Dado, Quando, Então. Obter o resultado esperado de uma regra independente da implementação.
2. Preferir teste unitário para decisão pura, integração para banco e adaptadores, contrato para consumidores e E2E para jornada crítica. Controlar relógio, aleatoriedade e estado compartilhado.
3. Para bug reproduzível, demonstrar falha antes, aplicar correção mínima e repetir. Em TDD, refatorar após passar. Nunca remover asserções para obter sucesso.
4. Executar subconjunto afetado e ampliar por risco. Reportar comandos, resultados, falhas intermitentes e partes simuladas.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
