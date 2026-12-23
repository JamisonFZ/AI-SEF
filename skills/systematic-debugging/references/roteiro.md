# Diagnóstico de bugs — decisões e critérios

## Pedidos duplicados

Comparar identificadores da intenção, chamadas recebidas, mensagens entregues e gravações. Uma gravação com duas linhas visuais sugere apresentação ou junção. Duas gravações para uma intenção exigem examinar repetição e atomicidade.

## Falha intermitente

Registrar sequência de eventos com identificador sintético. Controlar ordem por barreiras em teste isolado. Repetir o cenário sem depender de pausas arbitrárias. Se persistir, manter hipóteses abertas e informar taxa observada.
