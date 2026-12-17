# Fundamentos de segurança

Referência que a skill de análise de vulnerabilidades apoia. Lida quando a conversa envolve risco, ataque, defesa, hardening ou qualquer termo de cibersegurança.

## Os três termos que a maioria confunde

**Vulnerabilidade** é a falha em si: a porta destrancada. Existe mesmo que ninguém saiba dela ou nunca tente abrir. Exemplo: um endpoint de login que aceita qualquer caractere na query sem tratamento.

**Ameaça** é o agente ou evento que pode explorar essa falha: a pessoa querendo entrar pela porta. Pode ser um atacante externo, um funcionário descontente, um script automatizado varrendo a internet, ou até um erro humano.

**Risco** é o encontro dos dois: qual a chance da ameaça explorar a vulnerabilidade, e quanto estrago faz se conseguir. Risco = impacto × probabilidade. Falha crítica num sistema isolado da internet é risco menor que falha média num sistema público.

Quando o usuário trocar um termo pelo outro, não corrija de forma pedante. Entenda o que ele quis dizer e devolva usando a palavra certa.

## A tríade CIA (confidencialidade, integridade, disponibilidade)

Toda análise de segurança acaba olhando pelo menos um dos três ângulos:

**Confidencialidade.** Só quem tem autorização lê. Vazamento de dados pessoais, credencial em texto claro no repositório, log com token de API, tudo isso quebra confidencialidade.

**Integridade.** Os dados chegam íntegros e não foram adulterados. Um atacante que consegue alterar o saldo de uma conta, mesmo sem lê-lo, quebrou integridade. Hash e assinatura digital são as defesas clássicas.

**Disponibilidade.** O sistema responde quando precisa. DDoS, ransomware criptografando tudo, uma migração que derruba o banco em horário comercial, cada uma dessas situações quebra disponibilidade de um jeito diferente.

Uma falha pode atingir uma, duas ou as três. Vale deixar explícito qual está em jogo em cada análise.

## Classificação de risco do jeito que a skill usa

Ao avaliar um caso, encaixe nesses três eixos:

**Impacto.** O que a pessoa consegue fazer explorando a falha. Descreva de forma concreta: "ler toda a tabela de usuários" é melhor que "comprometimento do sistema".

**Probabilidade.** Quão fácil é chegar nessa falha. Internet aberta e sem autenticação é alta; rede interna com autenticação é média; endpoint só acessível por VPN de admin é baixa.

**Severidade.** A combinação dos dois acima. Vai de baixa a crítica. Impacto alto com probabilidade alta é crítica; impacto baixo com probabilidade baixa é baixa; combinações mistas caem no meio.

## Boas práticas que servem de régua

Essas costumam aparecer como a "recomendação" de várias análises diferentes, então vale ter na ponta da língua:

**Menor privilégio.** Cada processo, usuário ou serviço com só a permissão mínima pra fazer o trabalho dele. Um app web que só precisa ler o banco não deve ter credencial com permissão de DROP TABLE.

**Defesa em profundidade.** Nenhuma camada única. WAF na frente, validação no app, prepared statement no banco, log monitorado. Se uma falhar, a próxima ainda segura.

**Validação de entrada.** Tudo que vem de fora é hostil até prova em contrário. Isso vale pra formulário, cabeçalho HTTP, parâmetro de query, upload, até variável de ambiente que outro serviço define.

**Senha, chave e token nunca em texto claro.** Nem no código, nem em commit anterior, nem em arquivo de config versionado. Use cofre de segredos (Vault, Secrets Manager) ou variável de ambiente injetada no deploy.

**Logging e monitoramento.** Falha de autenticação, acesso a recurso sensível, erro 500 em massa, tudo precisa gerar log e alguém precisa olhar. Um ataque que ninguém detecta não é menos ataque.

**Atualização e patch.** CVE de biblioteca usada é a porta de entrada mais comum de incidente real. Rodar `pip list --outdated` ou equivalente faz parte da higiene.

**MFA em tudo que é crítico.** Especialmente em painel admin, SSH, acesso a repositório, console de cloud. Senha sozinha não segura nada relevante.

## O que falar quando o pedido for ferramenta ofensiva pronta

Nunca entregue payload funcional, comando de exploração ou script de ataque mastigado, nem sob rótulo de "ambiente de laboratório". Explique a técnica, aponte a documentação oficial (OWASP, MITRE, nvd.nist.gov), e deixe o usuário montar.

Se o alvo descrito não for claramente autorizado, pare e pergunte sobre autorização antes de qualquer coisa.
