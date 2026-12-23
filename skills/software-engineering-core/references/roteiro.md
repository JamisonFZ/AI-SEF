# Engenharia de software — decisões e critérios

## Seleção por responsabilidade

Limites de módulo ou API → software-architecture. Simplificação local → clean-code. Permissões ou dados pessoais → secure-development. Bug → systematic-debugging. Prova de comportamento → testing-qa.

Latência → performance-optimization. Persistência → database-engineering. Pipeline ou entrega → devops-engineering. Interface → frontend-engineering. Falha parcial ou telemetria → observability-resilience. Revisão → code-review. Uso ou decisão durável → technical-documentation.

## Definition of Done

Associar cada critério ao teste e resultado observado. Conferir compatibilidade, diff, ausência de segredos, erros, documentação e verificações exigidas pelo projeto. Distinguir falha anterior de regressão com uma linha de base. Marcar bloqueado se faltar evidência obrigatória. Se uma especialidade estiver indisponível, aplicar seus critérios essenciais manualmente e informar a limitação.

Para cancelamento, verificar pedido elegível, acesso negado, repetição sem estorno duplo e concorrência com envio. Separar decisões de produto das suposições técnicas.
