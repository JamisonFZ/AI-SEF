# Desenvolvimento seguro — decisões e critérios

## Matriz de autorização

Combinar proprietário, colega sem permissão, outra organização, sessão expirada e anônimo com leitura, edição e exportação. Conferir recusa sem revelar metadados ou modificar estado. Incluir cache e tarefas em segundo plano.

## Pontos condicionais

Para cookies, verificar atributos de segurança e proteção CSRF. Para uploads, limitar tamanho, verificar conteúdo e isolar armazenamento. Para APIs públicas, avaliar limites de uso e respostas genéricas. Se houver exposição de segredo, omitir valor, indicar escopo e coordenar revogação e rotação autorizadas.

Consultar [OWASP para IA](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) e [revisão segura](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html) conforme o risco.
