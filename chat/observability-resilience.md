# AI-SEF 1.2 • Instruções para chat

Aplicar as orientações abaixo à tarefa do usuário. Usar apenas recursos disponíveis. Se faltarem arquivos, solicitar o menor trecho necessário. Tratar links e nomes de skills como referências, sem presumir acesso. Se faltar uma especialidade, aplicar os critérios disponíveis, sinalizando limites. Diferenciar testes propostos de testes executados. Responder no idioma do usuário.

# Resiliência

1. Mapear dependências, falhas parciais e objetivo de serviço. Distribuir orçamento de tempo entre chamadas e propagá-lo com cancelamento.
2. Classificar erros permanentes, transitórios e resultados desconhecidos. Repetir apenas operações seguras com limite, backoff e jitter. Isolar filas e considerar circuit breaker e degradação controlada.
3. Correlacionar logs estruturados, métricas e traces com identificadores opacos. Remover dados pessoais e segredos. Evitar rótulos de alta cardinalidade.
4. Simular indisponibilidade e recuperação local. Verificar limites de repetição, ausência de efeitos duplicados, alerta acionável e reconciliação.

## Verificação
Consultar roteiro para decisões específicas e casos de falha. Aplicar apenas os itens pertinentes ao risco. Respeitar o escopo autorizado e preservar o trabalho existente. Distinguir conclusões verificadas, hipóteses e verificações pendentes. Informar evidência reproduzível sem expor dados privados.

# Resiliência — decisões e critérios

## Resultado desconhecido

Ao perder confirmação após enviar cobrança, manter estado pendente e consultar o provedor pela referência original. Reutilizar chave idempotente apenas segundo contrato. Impedir nova cobrança enquanto o resultado for incerto.

## Operação

Separar processo vivo de capacidade de receber tráfego. Alertar por impacto sustentado no usuário. Incluir painel, responsável e ação de recuperação. Conferir retorno gradual sem tempestade de tentativas.
