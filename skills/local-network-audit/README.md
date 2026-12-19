# Auditoria de rede local

Skill para orientar o inventário e a avaliação cuidadosa de dispositivos próprios em uma rede doméstica ou local. Usa o Nmap instalado no Linux pelo harness, quando ele oferece terminal e a pessoa aprova a operação. Sem terminal ou Nmap, o agente orienta coleta manual e interpreta os dados fornecidos.

## Segurança e escopo

A pessoa precisa autorizar explicitamente a sub-rede ou allowlist, confirmar propriedade/autorização dos dispositivos e definir janela e exceções antes da descoberta. Essa autorização cobre apenas descoberta e sondagens leves. Qualquer teste potencialmente disruptivo exige consentimento específico para cada dispositivo e método, análise do risco, backup/plano de recuperação e critério de interrupção. Isso também se aplica ao roteador.

A skill não explora por padrão, não faz brute force ou negação de serviço, não altera configurações nem atualiza firmware. Uma porta aberta não comprova vulnerabilidade, e a auditoria não garante detecção completa.

## Relatórios

Relatórios reais devem ficar fora do repositório, em diretório privado, sem credenciais ou dados desnecessários. Compartilhamentos públicos devem anonimizar IPs, MACs, seriais e topologia. Achados distinguem confirmação de hipótese e incluem evidência, severidade contextual, fonte, prioridade, mitigação e limites do teste.
