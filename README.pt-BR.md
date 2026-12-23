# AI-SEF · Engenharia de software com IA

[English](README.md) · Português (Brasil) · [MIT](LICENSE) · v1.2

O AI-SEF reúne 13 skills reutilizáveis. A principal orienta o escopo e as verificações de cada tarefa. As outras 12 ajudam em decisões específicas, desde reproduzir um bug até planejar uma migração de dados.

Os dois guias gerais estão disponíveis em português e inglês. As skills, os arquivos de chat e o [manual offline](Guia.html) estão em português. Para ler os arquivos Markdown, basta um editor de texto. O serviço de IA escolhido pode ter custos próprios.

## Experimente sem instalar

Anexe [a skill principal](chat/software-engineering-core.md) ou cole seu conteúdo no chat. Forneça apenas trechos de código relevantes, sem dados privados. Experimente o pedido abaixo.

> Use o AI-SEF em AUTO. Analise como duas solicitações simultâneas de cadastro poderiam criar contas duplicadas. Identifique a regra que precisa ser preservada e proponha um teste de regressão. Por enquanto, não edite arquivos.

Espere uma avaliação de risco e um teste que confira quantas contas foram gravadas. Sem acesso ao código ou ao ambiente de testes, a IA deve distinguir uma proposta de um resultado observado.

## Instale em um agente de programação

Baixe e extraia o projeto. Copie as subpastas desejadas de [skills](skills/) para um dos diretórios abaixo. Comece por software-engineering-core. Mantenha as referências e os scripts dentro da respectiva pasta.

| Agente | Diretório no projeto |
|---|---|
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Gemini CLI | `.gemini/skills/` ou `.agents/skills/` |
| GitHub Copilot | `.github/skills/` ou `.agents/skills/` |

Confira, por exemplo, se existe `.agents/skills/software-engineering-core/SKILL.md`. Reabra o agente e selecione a skill pelo nome. Se ela não aparecer, confira se há uma pasta extra ou use a edição para chat. A descoberta automática varia conforme o cliente. Para desinstalar, remova apenas as pastas que você copiou.

## Escolha o escopo

AUTO usa ECO para ajustes isolados de baixo impacto, STANDARD para mudanças rotineiras e PRO para alterações sensíveis ou difíceis de reverter. AUDIT revisa um escopo definido e só altera arquivos quando solicitado. Os modos orientam o esforço, sem impor cotas de tokens ou conceder acesso.

| Skill | Tarefa | Versão avulsa |
|---|---|---|
| [software-engineering-core](skills/software-engineering-core/SKILL.md) | Planejar e coordenar | [Chat](chat/software-engineering-core.md) |
| [software-architecture](skills/software-architecture/SKILL.md) | Projetar módulos e APIs | [Chat](chat/software-architecture.md) |
| [clean-code](skills/clean-code/SKILL.md) | Refatorar com segurança | [Chat](chat/clean-code.md) |
| [secure-development](skills/secure-development/SKILL.md) | Proteger dados e permissões | [Chat](chat/secure-development.md) |
| [testing-qa](skills/testing-qa/SKILL.md) | Testar comportamento e regressões | [Chat](chat/testing-qa.md) |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Investigar a causa de bugs | [Chat](chat/systematic-debugging.md) |
| [performance-optimization](skills/performance-optimization/SKILL.md) | Medir desempenho | [Chat](chat/performance-optimization.md) |
| [database-engineering](skills/database-engineering/SKILL.md) | Planejar migrações de dados | [Chat](chat/database-engineering.md) |
| [devops-engineering](skills/devops-engineering/SKILL.md) | Preparar entregas e recuperação | [Chat](chat/devops-engineering.md) |
| [frontend-engineering](skills/frontend-engineering/SKILL.md) | Criar interfaces acessíveis | [Chat](chat/frontend-engineering.md) |
| [observability-resilience](skills/observability-resilience/SKILL.md) | Tratar falhas parciais | [Chat](chat/observability-resilience.md) |
| [code-review](skills/code-review/SKILL.md) | Revisar mudanças | [Chat](chat/code-review.md) |
| [technical-documentation](skills/technical-documentation/SKILL.md) | Escrever guias técnicos | [Chat](chat/technical-documentation.md) |

## Retome em outra sessão

Quando precisar, peça à IA que atualize o registro já usado pela equipe ou copie o [modelo de contexto](skills/software-engineering-core/references/CONTEXTO.md) para CONTEXTO.md no projeto. Registre resultados confirmados, restrições e próximo passo. Remova dados privados antes de compartilhar o resumo com outro agente e peça que ele confira o código atual. O histórico não é transferido automaticamente.

## Confira as evidências

Na raiz do projeto, salve o exemplo em `report.json` com codificação UTF-8. Substitua os dados fictícios pelos resultados reais.

```json
[{"criterio":"cadastro","estado":"bloqueado","evidencia":"banco de testes indisponível"}]
```

Execute `python3 skills/code-review/scripts/gates.py report.json` com Python 3. O exemplo retorna 1. Use critérios únicos, evidências preenchidas e os estados `aprovado`, `falhou`, `bloqueado` ou `não aplicável`. O código 0 exige ao menos uma aprovação e nenhuma falha ou bloqueio. O código 1 indica pendência ou falha. O código 2 indica entrada inválida ou ilegível. O script confere as declarações. Execute os testes do projeto separadamente.

## Como contribuir

Inclua um exemplo sem dados privados, o comportamento esperado e os resultados das verificações. Mantenha os dois guias e a versão para chat alinhados. Não publique credenciais ou anotações privadas.
