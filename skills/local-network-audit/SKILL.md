---
name: local-network-audit
description: Use quando a pessoa quiser inventariar ou avaliar riscos de dispositivos próprios em uma rede doméstica ou local, incluindo roteador, IoT, impressoras e celulares.
---

# Auditoria de rede local

Esta skill trata de dispositivos e redes. Para revisar código, configuração de software ou arquitetura, use `analise-de-vulnerabilidades`.

## Regras de segurança

- Trabalhe somente com ativos próprios ou com autorização explícita de seus responsáveis. Nunca deduza autorização pelo gateway, endereço local ou conexão ao Wi-Fi.
- Não faça scan da Internet. Delimite CIDR ou allowlist antes de qualquer descoberta e exclua dispositivos de visitantes ou terceiros.
- A autorização geral da rede permite somente descoberta e sondagens leves. Cada teste potencialmente disruptivo requer consentimento separado para o dispositivo e método exatos.
- Não explore por padrão, faça brute force, DoS, alteração de configuração, atualização automática, captura de tráfego ou varredura indiscriminada de scripts Nmap.
- Não prometa inventário completo nem conclua que uma porta aberta prova vulnerabilidade.

## Processo

### 1. Delimite e autorize

Antes de sugerir comandos, confirme que a rede e os aparelhos são próprios/autorizados, o CIDR ou allowlist exatos, a janela de execução e os dispositivos excluídos. Pergunte uma informação por vez quando faltar contexto. Não avance para execução sem autorização explícita.

Confirme também conectividade local, disponibilidade do Nmap e se o harness oferece terminal. Se não houver terminal ou Nmap, oriente coleta manual e interpretação de resultados; não instale ferramentas por conta própria. Considere permissões necessárias e impacto de executar como administrador.

### 2. Descoberta e sondagem leve

Com autorização e escopo definidos, proponha primeiro uma descoberta de baixa intensidade, limitada aos alvos autorizados. Use Nmap local no Linux apenas se estiver instalado e o usuário aprovar a operação no harness. Evite UDP amplo, credenciais, scripts intrusivos e opções agressivas. Explique o comando e o alcance antes de executá-lo.

Registre que hosts podem não responder e que descoberta/sondagem não identifica todos os aparelhos nem confirma vulnerabilidades. Interrompa se houver degradação, perda de acesso, mudança de escopo ou resultado inesperado.

### 3. Teste intrusivo opcional

Para qualquer teste potencialmente disruptivo, proponha primeiro o método Nmap específico para um único dispositivo e explique efeito possível no aparelho e na rede. Obtenha aprovação específica contendo dispositivo, método e janela; confirme backup ou plano de recuperação viável e critério de interrupção. Isso vale também para o roteador. Sem qualquer confirmação, não execute nem monte o teste. Não proponha teste destrutivo sem recuperação viável.

Rechecagem posterior exige nova autorização. Não amplie escopo com base em resultados encontrados.

### 4. Avalie evidências

Por dispositivo, anote IP local, tipo, fabricante/modelo/firmware somente quando confirmados, portas e serviços observados, data e método. Não trate versão extraída de banner como firmware confirmado. Considere falsos positivos, filtragem e dispositivos indisponíveis.

Compare versões apenas com boletins oficiais do fabricante ou fontes públicas confiáveis. Cite URL e data de consulta. Associe CVE somente se modelo e versão exatos corresponderem à fonte; caso contrário, marque como hipótese e explique como confirmar manualmente. Se não houver acesso a fontes, não invente confirmações.

### 5. Relate e recomende

Use este formato para cada achado:

- **Ativo:** nome anonimizado quando necessário; IP local somente em relatório privado.
- **Evidência e método:** observação, data e limite do teste.
- **Status:** confirmado, suspeito ou não verificado.
- **Risco:** impacto, probabilidade e severidade contextual, com justificativa.
- **Referência:** fonte/CVE exata quando verificada; caso contrário, indique hipótese ou ausência de fonte.
- **Prioridade e ação:** atualização pelo canal oficial do fabricante, após backup e com validação posterior; ou mitigação alternativa como desativar serviço, trocar credenciais, segmentar rede ou restringir acesso.
- **Risco residual:** o que não foi testado e quando uma nova checagem exigirá autorização.

Não recomende atualização automática. Preserve evidências suficientes para explicar conclusões sem expor dados desnecessários.

## Proteção de dados

Guarde relatórios reais fora do repositório, em diretório privado no Linux (por exemplo, `~/relatorios-seguranca-local/` com permissões restritas), separados por data e escopo da sessão. Não inclua senhas, tokens ou dumps completos desnecessários. Não publique IPs, MACs, seriais ou topologia reais em README, prints ou exemplos; use dados fictícios ou anonimizados.
