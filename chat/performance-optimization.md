# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Desempenho

1. Definir operação, volume, concorrência, orçamento e métrica percebida. Fixar ambiente e conjunto representativo, separando cache frio e quente.
2. Medir baseline e usar profiling para atribuir tempo a CPU, memória, I/O, rede ou espera. Conferir complexidade, consultas N+1, tamanho de payload e contenção.
3. Mudar uma variável por vez. Avaliar paginação, lote, lazy loading ou cache com invalidação explícita. Limitar paralelismo e fila.
4. Repetir sob a mesma carga. Comparar mediana, cauda, vazão, erros e consumo. Informar dispersão e custo. Confirmar resultados equivalentes.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Desempenho — decisões e critérios

## Experimento

Comparar 10, 100 e 1000 registros sintéticos. Contar consultas e bytes por página. Se o número de consultas cresce por linha, experimentar busca em lote. Conferir ordenação estável e páginas sem sobreposição.

## Decisão

Registrar versão, hardware, concorrência, duração e amostras. Não estimar percentis altos com poucas medições. Se o ganho estiver dentro da variação, reportar inconclusivo. Usar carga limitada em ambiente autorizado e interromper diante de saturação.
