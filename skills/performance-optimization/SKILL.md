---
name: performance-optimization
description: "Medir gargalos e validar ganhos de desempenho. Usar para reduzir a latência da listagem de pedidos e tarefas equivalentes em projetos novos ou existentes."
---

# Desempenho

1. Definir operação, volume, concorrência, orçamento e métrica percebida. Fixar ambiente e conjunto representativo, separando cache frio e quente.
2. Medir baseline e usar profiling para atribuir tempo a CPU, memória, I/O, rede ou espera. Conferir complexidade, consultas N+1, tamanho de payload e contenção.
3. Mudar uma variável por vez. Avaliar paginação, lote, lazy loading ou cache com invalidação explícita. Limitar paralelismo e fila.
4. Repetir sob a mesma carga. Comparar mediana, cauda, vazão, erros e consumo. Informar dispersão e custo. Confirmar resultados equivalentes.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
