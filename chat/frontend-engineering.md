# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Frontend e UX

1. Inspecionar componentes, tokens visuais, padrões de navegação e fluxo existente. Definir ação principal e fonte de verdade do estado.
2. Usar HTML semântico, rótulos associados, foco visível, ordem de teclado coerente e feedback acessível. Respeitar contraste, redução de movimento e idioma.
3. Cobrir estado inicial, carregando, vazio, erro, sucesso e repetição. Preservar entradas em falha recuperável. Evitar submissão dupla e resultados assíncronos obsoletos.
4. Se houver navegador, executar a jornada em tela estreita e ampla, teclado e zoom. Conferir console, rede e overflow. Distinguir inspeção estática de interação real.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Frontend e UX — decisões e critérios

## Checklist de formulário

Percorrer campos sem mouse. Submeter dados inválidos, associar ajuda ao campo e levar foco ao erro pertinente. Corrigir sem perder valores. Simular rede lenta e recusa do servidor. Confirmar sucesso anunciado e uma única operação.

## Revisão visual

Testar textos extensos, ausência de imagem, moeda e datas locais. Verificar foco ao abrir e fechar diálogos. Comparar com critérios WCAG aplicáveis sem inferir conformidade integral por automação.
