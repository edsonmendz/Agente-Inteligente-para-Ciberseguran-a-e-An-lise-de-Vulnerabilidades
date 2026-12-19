# Agente de avaliação de rede local

Agente de IA para ajudar a inventariar e avaliar, com cautela, dispositivos próprios em uma rede doméstica ou local. O projeto deriva do DIO Agent, mas foi adaptado para orientar auditorias de rede e explicar os resultados de forma didática.

O agente pode orientar uma descoberta leve com o Nmap instalado localmente no Linux, se o harness oferecer terminal e a pessoa aprovar a operação. Também pode interpretar resultados que você coletar por conta própria. Não é um scanner automático nem garante que todos os dispositivos ou vulnerabilidades serão encontrados.

## O que ele faz

- Ajuda a definir o escopo autorizado, como a sub-rede ou uma lista de IPs, a janela da auditoria e os dispositivos que devem ser excluídos.
- Orienta a descoberta de hosts e a sondagem leve de serviços, dentro do escopo confirmado.
- Explica os resultados, distinguindo serviços expostos, vulnerabilidades confirmadas e hipóteses.
- Organiza achados por ativo, evidência, status, impacto, probabilidade, prioridade, mitigação e limites do teste.
- Recomenda conferir atualizações e instruções nos canais oficiais dos fabricantes, sem atualizar dispositivos automaticamente.

A análise de código, configuração de software e arquitetura continua separada na skill [`analise-de-vulnerabilidades`](skills/analise-de-vulnerabilidades/SKILL.MD). A auditoria de dispositivos e redes usa [`local-network-audit`](skills/local-network-audit/SKILL.md).

## Como usar

1. Instale ou abra um harness de agente de IA que leia `AGENTS.md`. Para executar o Nmap pelo agente, o harness também precisa oferecer terminal. A compatibilidade depende do harness; se ele não tiver terminal, você ainda pode pedir orientação para coletar os dados manualmente e compartilhar resultados para interpretação.
2. Clone este repositório e abra a pasta do projeto no harness:

   ```bash
   git clone https://github.com/edsonmendz/Agente-Inteligente-para-Ciberseguran-a-e-An-lise-de-Vulnerabilidades.git
   ```

3. Confira se o Nmap está instalado no Linux. O agente não o instala automaticamente.
4. Inicie a conversa explicando que deseja inventariar sua rede. Por exemplo:

   ```text
   Quero inventariar os dispositivos da minha rede doméstica. Estou no Linux.
   Oriente o processo com segurança e peça as informações de escopo que faltarem.
   ```

5. Responda às perguntas sobre propriedade/autorização, intervalo autorizado, dispositivos excluídos e janela. Antes de qualquer comando, o agente deve explicar o que será sondado e aguardar sua aprovação.
6. Revise a saída com o agente. Uma porta aberta ou um banner de versão, isoladamente, não confirma uma vulnerabilidade.

Não use um CIDR de exemplo sem confirmar que ele corresponde à sua rede. Se não souber o intervalo, peça orientação para identificá-lo no Linux antes de iniciar qualquer varredura.

## Consentimento e limites

- Audite somente redes e aparelhos próprios ou para os quais você tenha autorização explícita. Nunca faça varredura da Internet nem amplie o escopo com base em hosts descobertos.
- A autorização geral da rede cobre apenas descoberta e sondagens leves. Um teste potencialmente disruptivo exige aprovação separada para um único dispositivo e método, explicação do risco, plano de backup/recuperação e critério de interrupção. Isso inclui o roteador.
- Interrompa se houver degradação, perda de acesso, mudança de escopo ou resultado inesperado. Não faça brute force, negação de serviço, exploração por padrão, captura de tráfego de terceiros, alteração de configuração ou atualização automática.
- Hosts podem não responder, e uma varredura limitada pode deixar serviços de fora. O resultado não é uma garantia de segurança.
- Versões detectadas em banners não devem ser tratadas como firmware confirmado. Associe CVEs somente quando modelo e versão exatos forem verificados em fonte confiável.
- O agente só executa ferramentas se o harness oferecer terminal e a pessoa aprovar a operação. Sem terminal ou Nmap, use coleta manual.

## Privacidade dos relatórios

Guarde resultados reais fora do repositório, em diretório privado no Linux, como `~/relatorios-seguranca-local/`, com permissões restritas. Evite salvar senhas, tokens ou dumps desnecessários. Não publique IPs, MACs, seriais, nomes de dispositivos ou topologia reais; anonimize-os ou substitua-os por exemplos fictícios antes de compartilhar.

## Arquivos principais

- `AGENTS.md`: instruções que orientam o agente e indicam quando usar cada skill.
- `agent/persona.md`: tom e princípios de atuação.
- `agent/knowledge/network-security-basics.md`: fundamentos sobre exposição, risco, IoT e atualizações.
- `skills/local-network-audit/SKILL.md`: processo de auditoria de rede local.
- `skills/analise-de-vulnerabilidades/SKILL.MD`: análise de código, configuração e arquitetura.
