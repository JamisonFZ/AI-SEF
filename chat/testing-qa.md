# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Testes e QA

1. Converter requisitos em cenários Dado, Quando, Então. Obter o resultado esperado de uma regra independente da implementação.
2. Preferir teste unitário para decisão pura, integração para banco e adaptadores, contrato para consumidores e E2E para jornada crítica. Controlar relógio, aleatoriedade e estado compartilhado.
3. Para bug reproduzível, demonstrar falha antes, aplicar correção mínima e repetir. Em TDD, refatorar após passar. Nunca remover asserções para obter sucesso.
4. Executar subconjunto afetado e ampliar por risco. Reportar comandos, resultados, falhas intermitentes e partes simuladas.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Testes e QA — decisões e critérios

## Matriz de cobertura

Particionar por válido, vazio, inválido, limite inferior e superior e vizinhos. Incluir permissão negada, timeout, resposta parcial, reenvio e concorrência conforme o contrato. Conferir resposta e efeito persistido.

## Profundidade

Em repetição com a mesma chave, verificar uma gravação e resultado consistente. Com outra chave, permitir nova operação válida. Usar property-based testing para invariantes, entradas geradas em ambiente isolado para parsers e mutation testing para detectar asserções fracas. Guardar seed e reduzir falha ao menor exemplo. Evitar metas de cobertura sem relação com risco.
