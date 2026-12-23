---
name: database-engineering
description: "Modelar persistência, consultas e migrações seguras. Usar para migrar uma coluna obrigatória sem interromper leitores antigos e tarefas equivalentes em projetos novos ou existentes."
---

# Banco de dados

1. Identificar motor e versão, cardinalidade, dados inválidos, consumidores e tamanho das tabelas. Definir chaves, nulabilidade, unicidade e integridade referencial.
2. Escolher limites transacionais e isolamento pelos conflitos possíveis. Garantir invariantes sob concorrência com restrições e operações atômicas. Analisar planos e custo de escrita dos índices.
3. Planejar expansão compatível, preenchimento retomável, validação, troca de leitores e retirada posterior. Avaliar locks, espaço, réplica e recuperação.
4. Ensaiar em cópia sanitizada. Comparar contagens, órfãos e invariantes. Exigir autorização específica para alteração destrutiva em produção.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
