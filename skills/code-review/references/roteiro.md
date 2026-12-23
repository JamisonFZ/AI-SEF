# Revisão de código — decisões e critérios

## Quality gates

Conferir critérios de aceite, testes relevantes, lint, tipos, build, segurança, documentação e recuperação conforme o projeto. Marcar aprovado, falhou, bloqueado ou não aplicável com justificativa. Verificar se os testes falhariam diante do defeito.

Para consolidar resultados já coletados, usar python3 scripts/gates.py relatorio.json a partir desta pasta. Exemplo de entrada em uma linha

`[{"criterio":"teste de reenvio","estado":"aprovado","evidencia":"teste_reenvio passou"}]`

O script valida a declaração e devolve 0 se houver aprovação sem falha ou bloqueio, 1 se pendente ou reprovada, 2 para dados inválidos. Conferir cobertura e evidências manualmente. Ele não executa testes.
