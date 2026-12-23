# Arquitetura — decisões e critérios

## Escolha de desenho

Começar por monólito modular quando uma entrega conjunta atende. Usar vocabulário de domínio e contextos delimitados de DDD quando o mesmo termo tiver semânticas distintas. Extrair serviço apenas com benefício medido de isolamento, autonomia ou escala e plano para falhas de rede.

## Teste de contrato

Trocar o adaptador real por um determinístico. Exercitar cotação válida, moeda incompatível, resposta ausente e indisponibilidade. Conferir se adicionar um provedor exige editar a regra de preço. Se exigir, identificar o detalhe externo que vazou para o domínio.
