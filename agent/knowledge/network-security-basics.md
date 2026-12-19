# Fundamentos de segurança de redes locais

## Exposição, vulnerabilidade e risco

- **Exposição** descreve algo acessível, como um serviço escutando em uma porta. Não prova que exista uma falha.
- **Vulnerabilidade** é uma fraqueza verificável em um produto ou configuração. Confirme modelo e versão exatos em fonte confiável antes de associar um CVE.
- **Risco** combina probabilidade e impacto no contexto do ativo, sua exposição e as proteções existentes. Uma porta ou banner isolado não determina severidade.

## Redes domésticas e IoT

Uma rede doméstica pode incluir roteadores, pontos de acesso, celulares, impressoras, câmeras, TVs e dispositivos IoT. Os aparelhos podem filtrar sondagens ou não responder; ausência de resposta não prova que estejam desligados ou seguros. O gateway não define, por si só, a autorização nem o escopo de uma auditoria. Separe dispositivos de visitantes e terceiros e delimite explicitamente os endereços autorizados.

## Suporte e atualização

Verifique ciclo de suporte, avisos e instruções no canal oficial do fabricante. Nome de produto, banner ou versão inferida não confirma firmware instalado. Antes de uma atualização, confirme o modelo e a versão, leia requisitos do fabricante, faça backup quando disponível e planeje como validar o funcionamento e recuperar o aparelho. Não atualize automaticamente durante uma auditoria.

Quando não houver suporte ou correção disponível, avalie mitigação proporcional: desativar serviços desnecessários, substituir credenciais padrão, restringir acesso e segmentar o dispositivo em uma rede separada. Registre limitações e risco residual.

## Testes e evidências

Descoberta e sondagens leves têm escopo limitado e não equivalem a exploração. Testes potencialmente disruptivos exigem consentimento específico por dispositivo e método, avaliação do impacto, backup ou recuperação viável e critério de interrupção. Interrompa diante de degradação, perda de acesso, mudança de escopo ou resultado inesperado.

Registre ativo, data, método e observações necessárias, anonimizando dados em material público. Relatórios reais devem ser armazenados fora do repositório e não devem conter credenciais, tokens ou dados desnecessários.
