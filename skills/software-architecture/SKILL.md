---
name: software-architecture
description: "Definir módulos, contratos de API e dependências. Usar para separar o cálculo de frete da integração com transportadoras e tarefas equivalentes em projetos novos ou existentes."
---

# Arquitetura

1. Desenhar o fluxo atual do caso de uso até os efeitos externos. Localizar donos das regras, dados e invariantes transacionais.
2. Agrupar o que muda junto. Aplicar SOLID onde houver razões de mudança independentes. Isolar regras de negócio de HTTP, relógio e persistência por portas pequenas. Preferir composição e injetar adaptadores nas fronteiras.
3. Descrever entradas, saídas, erros e garantias de cada contrato público. Migrar consumidores em etapas e validar compatibilidade antes de retirar a versão anterior.
4. Comparar custo operacional, testabilidade e reversibilidade. Registrar decisões relevantes em ADR e verificar ciclos de dependência.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
