---
name: code-review
description: "Revisar alterações e verificar critérios de entrega. Usar para avaliar uma mudança de checkout e apontar regressões e tarefas equivalentes em projetos novos ou existentes."
---

# Revisão de código

1. Fixar escopo, base e requisitos. Em pedido de revisão, manter arquivos intactos. Ler diff e consumidores afetados. Derivar resultados esperados antes de ler os testes novos.
2. Rastrear entrada, permissões, estado persistido, efeitos e resposta. Procurar quebra de contrato, corrida, custo crescente, falha parcial e regressão de interface.
3. Confirmar achados com cenário mínimo, arquivo e linha, consequência e correção focada. Priorizar perda de dados e acesso indevido, depois erro funcional e manutenção. Separar preferências de defeitos.
4. Reportar achados por gravidade, verificações executadas e lacunas. Se nada for encontrado, delimitar cobertura. Distinguir autorrevisão de revisão independente.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
