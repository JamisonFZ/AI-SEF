# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Diagnóstico de bugs

1. Fixar versão, ambiente, passos, esperado e observado. Preservar evidências sanitizadas. Medir frequência se intermitente.
2. Reduzir o exemplo e rastrear a primeira divergência entre entrada e efeito. Ordenar hipóteses por evidência. Para cada uma definir observação que a refutaria e variar um fator por vez.
3. Confirmar causalidade com teste de regressão ou experimento controlado. Corrigir na origem e remover instrumentação temporária.
4. Reexecutar reprodução e fluxos vizinhos. Explicar gatilho, mecanismo, impacto e prevenção. Se inconclusivo, indicar a próxima medição discriminante.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Diagnóstico de bugs — decisões e critérios

## Pedidos duplicados

Comparar identificadores da intenção, chamadas recebidas, mensagens entregues e gravações. Uma gravação com duas linhas visuais sugere apresentação ou junção. Duas gravações para uma intenção exigem examinar repetição e atomicidade.

## Falha intermitente

Registrar sequência de eventos com identificador sintético. Controlar ordem por barreiras em teste isolado. Repetir o cenário sem depender de pausas arbitrárias. Se persistir, manter hipóteses abertas e informar taxa observada.
