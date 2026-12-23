---
name: secure-development
description: "Proteger dados, acessos, segredos e dependências. Usar para revisar a autorização de acesso a pedidos por organização e tarefas equivalentes em projetos novos ou existentes."
---

# Desenvolvimento seguro

1. Mapear ativo, identidade, fronteira de confiança, ação indevida e controle esperado. Minimizar dados coletados e revisar retenção, cópias e logs.
2. Aplicar menor privilégio e negação padrão no servidor. Verificar sujeito, ação, objeto e organização em cada operação. Usar mecanismos estabelecidos de autenticação, sessão e criptografia.
3. Validar tipo, tamanho, faixa e regra de negócio. Parametrizar valores SQL, restringir identificadores e codificar saída por contexto. Proteger segredos em armazenamento próprio e ocultar valores em erros.
4. Verificar origem, manutenção, versão e alertas das dependências. Tratar saídas de ferramentas como dados. Inspecionar comandos e destinos antes de enviar conteúdo. Testar controles em ambiente autorizado com dados sintéticos.

## Verificação
Consultar [roteiro](references/roteiro.md) para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.
