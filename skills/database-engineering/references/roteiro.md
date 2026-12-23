# Banco de dados — decisões e critérios

## Expansão e contração

Adicionar campo opcional, compatibilizar escritores e preencher lotes ordenados por chave estável. Atualizar somente pendentes e guardar progresso. Reconciliar escritas concorrentes antes de exigir preenchimento. Remover estrutura antiga apenas após retirar clientes dependentes.

## Recuperação

Simular interrupção no meio do lote e repetição. Confirmar compatibilidade da versão anterior. Para perda de informação, documentar restauração testada ou correção adiante. Não assumir que uma migração inversa recupera valores.
