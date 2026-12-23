# Testes e QA — decisões e critérios

## Matriz de cobertura

Particionar por válido, vazio, inválido, limite inferior e superior e vizinhos. Incluir permissão negada, timeout, resposta parcial, reenvio e concorrência conforme o contrato. Conferir resposta e efeito persistido.

## Profundidade

Em repetição com a mesma chave, verificar uma gravação e resultado consistente. Com outra chave, permitir nova operação válida. Usar property-based testing para invariantes, entradas geradas em ambiente isolado para parsers e mutation testing para detectar asserções fracas. Guardar seed e reduzir falha ao menor exemplo. Evitar metas de cobertura sem relação com risco.
