# Código limpo — decisões e critérios

## Critérios de extração

Extrair se houver nome preciso, entradas claras e teste isolável. Manter junto se o leitor precisar saltar entre diversos arquivos para entender uma única condição. Preferir uma fonte de verdade para valores derivados.

## Exemplo

Em checkout, separar calcularTotal de cobrar. Manter arredondamento e ordem de descontos. Comparar carrinho vazio, desconto integral, fração de centavo e falha de pagamento. Confirmar que a cobrança ocorre uma única vez.
