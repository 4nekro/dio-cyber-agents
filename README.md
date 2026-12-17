# DIO Agent com análise de vulnerabilidades

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) pra atuar como mentor de AppSec. A ideia é que o agente, quando chega um código ou um cenário de servidor, pare antes de responder, entenda o contexto e conduza uma análise de segurança no formato que um profissional da área usaria, em vez de soltar diagnóstico ou comando direto.

## A especialização

Escolhi análise de vulnerabilidades porque é o ponto onde o reflexo da maioria dos agentes genéricos trai o resultado: pedem "veja se tem falha nesse código" e o agente responde na hora, sem perguntar onde esse código roda, quem acessa, que dado passa. Na vida real, a análise sem contexto erra feio, classifica como crítico o que é teste local e ignora o que está na internet aberta.

A skill força o agente a sempre:

- Confirmar o contexto antes de qualquer análise.
- Nomear a falha e localizar no trecho mostrado.
- Classificar risco no mesmo formato (impacto, probabilidade, severidade).
- Citar a técnica correspondente do MITRE ATT&CK quando couber.
- Orientar a correção pelo conceito, não entregando código pronto mastigado.
- Nunca fornecer payload ou comando ofensivo, mesmo sob rótulo de laboratório.

## O que criei ou alterei

- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md): o processo que o agente segue, no mesmo formato das skills nativas do DIO Agent.
- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md): a explicação da skill pra quem ler o repositório.
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md): fundamentos que a skill apoia (vulnerabilidade × ameaça × risco, tríade CIA, boas práticas, régua de classificação).
- [`agent/persona.md`](agent/persona.md): seção nova "Quando o assunto é segurança", mais um item na lista de "O que o DIO Agent não faz" sobre payload e exploit.
- [`AGENTS.md`](AGENTS.md): linha nova na tabela de skills e menção ao arquivo de conhecimento na base.
- [`lab/app_vulneravel.py`](lab/app_vulneravel.py) e [`lab/app_corrigido.py`](lab/app_corrigido.py): SQL Injection na versão quebrada e com consulta parametrizada, pra usar como teste da skill.

## Como rodar o agente

1. Instala um harness (Google Antigravity, Claude Code, Codex, OpenCode ou Hermes, o mesmo que o DIO Agent original já suporta).
2. Clona este repositório: `git clone https://github.com/4nekro/dio-agent-vulnerability-analysis.git`.
3. Abre a pasta no harness. Ele lê o `AGENTS.md` sozinho e o agente já carrega a skill nova junto com as originais.
4. Pra testar a análise, cola o conteúdo de `lab/app_vulneravel.py` no chat e pede: "me ajuda a entender se esse login tem problema de segurança". O agente deve começar perguntando contexto, não apontando a falha direto.

## A melhoria que escolhi

A base do desafio é só ter a skill funcionando. A parte que levei além foi o formato fixo de saída de risco (impacto, probabilidade, severidade), seguindo a sugestão de que análises em formato padrão permitem comparação entre casos. Isso está tanto na skill (como passo obrigatório) quanto no arquivo de conhecimento (como régua), pra o agente aplicar sempre do mesmo jeito, mesmo em cenários diferentes.
