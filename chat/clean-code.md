# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Código limpo

1. Capturar entradas, retornos, erros e ordem de efeitos por testes de caracterização. Separar mudanças funcionais da refatoração.
2. Nomear conceitos do domínio. Extrair decisões independentes e deixar a função principal coordenar etapas. Usar guard clauses para estados inválidos, tipos para invariantes e comentários para decisões surpreendentes.
3. Aplicar DRY a regras com o mesmo motivo de mudança. Usar KISS e YAGNI para remover abstrações especulativas. Evitar fragmentação por limite arbitrário de linhas.
4. Comparar antes e depois com os mesmos testes, lint e tipos. Verificar que formatação incidental e mudanças públicas ficaram fora do diff.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Código limpo — decisões e critérios

## Critérios de extração

Extrair se houver nome preciso, entradas claras e teste isolável. Manter junto se o leitor precisar saltar entre diversos arquivos para entender uma única condição. Preferir uma fonte de verdade para valores derivados.

## Exemplo

Em checkout, separar calcularTotal de cobrar. Manter arredondamento e ordem de descontos. Comparar carrinho vazio, desconto integral, fração de centavo e falha de pagamento. Confirmar que a cobrança ocorre uma única vez.
