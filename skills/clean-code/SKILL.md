---
name: clean-code
description: "Refatorar e reduzir complexidade preservando comportamento. Usar para simplificar uma função de checkout sem alterar a API e tarefas equivalentes em projetos novos ou existentes."
---

# Código limpo

1. Capturar entradas, retornos, erros e ordem de efeitos por testes de caracterização. Separar mudanças funcionais da refatoração.
2. Nomear conceitos do domínio. Extrair decisões independentes e deixar a função principal coordenar etapas. Usar guard clauses para estados inválidos, tipos para invariantes e comentários para decisões surpreendentes.
3. Aplicar DRY a regras com o mesmo motivo de mudança. Usar KISS e YAGNI para remover abstrações especulativas. Evitar fragmentação por limite arbitrário de linhas.
4. Comparar antes e depois com os mesmos testes, lint e tipos. Verificar que formatação incidental e mudanças públicas ficaram fora do diff.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
