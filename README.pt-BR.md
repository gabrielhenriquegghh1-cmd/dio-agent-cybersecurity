# DIO Agent: Mentor de Cibersegurança

[🇺🇸 English](README.md) | 🇧🇷 Português

Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), de código aberto, que transforma um mentor de estudos geral num **mentor de segurança defensiva**. Ele analisa vulnerabilidades como um profissional de segurança faria: pergunta o contexto primeiro, avalia impacto, probabilidade e severidade, orienta a correção e confere se ela funcionou.

Nenhum modelo foi treinado. O agente aprende só com arquivos Markdown: uma skill nova, um arquivo de conhecimento e pequenos ajustes na persona e no `AGENTS.md`.

> Projeto final do curso de cibersegurança da DIO. Todos os testes deste repositório foram feitos com código meu e com um servidor de laboratório meu.

---

## Por que esta especialização

Pergunte a um chat de IA genérico "esse código está seguro?" e ele costuma nomear a falha e colar uma correção, às vezes junto com payloads de ataque prontos. Com isso, pula a parte que mais importa no trabalho real de segurança: o **contexto**. A mesma falha é um achado pequeno numa VM de laboratório isolada e um incidente crítico num servidor exposto na internet.

Eu queria um agente que se comportasse como um profissional sênior de AppSec ou infraestrutura orientando alguém júnior:

- **pergunta antes de agir:** nenhum comando antes de entender o ambiente;
- **pensa em risco:** risco = probabilidade × impacto, no contexto real da pessoa;
- **ensina a causa raiz**, para a pessoa conseguir repetir a análise sozinha;
- **é defensivo e ético:** só sistemas da própria pessoa ou com autorização, sem payloads de exploração.

---

## Resultados

### 1. Agente genérico × agente especializado: SQL Injection

Mesmo `app.py` vulnerável, mesmo pedido. Antes da especialização, o agente explicou bem a falha, mas entregou payloads funcionais e não perguntou nada sobre o ambiente. Depois dela, o agente explica a exploração em nível conceitual, cita OWASP, CWE e MITRE ATT&CK, avalia a severidade pelo contexto e valida a versão corrigida.

| Sem a skill | Com a skill |
|---|---|
| ![Análise do agente genérico](docs/evidence/01-generic-agent-sqli-1.png) | ![Análise do agente especializado](docs/evidence/02-specialized-agent-sqli-1.png) |
| ![Payloads do agente genérico](docs/evidence/01-generic-agent-sqli-2.png) | ![Correção e validação do agente especializado](docs/evidence/02-specialized-agent-sqli-2.png) |

O agente especializado também reanalisou o arquivo corrigido e informou o `app.py` como **Vulnerável (crítica)** e o `app_corrigido.py` como **mitigado** ([print completo](docs/evidence/02-specialized-agent-sqli-3.png)).

### 2. Servidor Ubuntu de laboratório exposto na internet

Descrevi apenas "um servidor Ubuntu de laboratório exposto na internet". A **primeira resposta do agente foi uma pergunta, não um comando**:

![Primeira pergunta de contexto](docs/evidence/03-ubuntu-01-first-context-question.png)

Ao longo da sessão ele conduziu um hardening completo, sempre começando por verificações só de leitura e com uma pergunta por vez:

| Etapa | Evidência |
|---|---|
| Pergunta o que está exposto antes de sugerir qualquer coisa | [02](docs/evidence/03-ubuntu-02-asks-what-is-exposed.png) |
| Explica cada verificação de leitura e o que procurar no resultado | [03](docs/evidence/03-ubuntu-03-read-only-checks.png) |
| Classifica o MySQL aberto na internet como crítico, sugere primeiro uma ação reversível e avisa para não perder o acesso SSH | [04](docs/evidence/03-ubuntu-04-critical-exposure.png) |
| Menor privilégio: um usuário de banco dedicado e só de leitura, sem nunca colar a senha no chat | [05](docs/evidence/03-ubuntu-05-least-privilege-user.png) |
| Valida de fora que a porta 3306 não responde mais | [06](docs/evidence/03-ubuntu-06-external-validation.png) |
| Encontra Redis e MongoDB também escutando em todas as interfaces | [07](docs/evidence/03-ubuntu-07-more-services-found.png) |

Ele fechou com o bloco padrão de análise, incluindo hipóteses, referências CWE, riscos residuais e próximos passos:

![Bloco final de análise](docs/evidence/03-ubuntu-08-final-analysis-block.png)

---

## O que eu criei e alterei

| Arquivo | Mudança | Função |
|---------|---------|--------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo** | O roteiro que o agente segue: 6 regras defensivas, um processo de 8 etapas e um formato de saída fixo |
| [`skills/vulnerability-analysis/README.pt-BR.md`](skills/vulnerability-analysis/README.pt-BR.md) | **Novo** | Explica a skill para pessoas ([versão em inglês](skills/vulnerability-analysis/README.md)) |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo** | Vulnerabilidade × ameaça × risco, tríade CIA, severidade e CVSS, CVE, CWE, OWASP Top 10, MITRE ATT&CK, princípios de defesa, boas práticas e ética |
| [`agent/persona.md`](agent/persona.md) | Alterado | Nova seção "Quando o assunto é segurança": como o mentor se comporta em temas de segurança |
| [`AGENTS.md`](AGENTS.md) | Alterado | Skill na tabela de skills, arquivo de conhecimento listado e a regra "segurança é sempre defensiva" |
| [`agent/app.py`](agent/app.py) | **Novo** | Login propositalmente vulnerável (SQL montado concatenando texto), só para laboratório |
| [`agent/app_corrigido.py`](agent/app_corrigido.py) | **Novo** | Versão corrigida: consulta parametrizada, hash de senha com scrypt e comparação em tempo constante |
| [`docs/evidence/`](docs/evidence/) | **Novo** | Prints de todos os testes |

Os arquivos que o agente lê (skill, conhecimento, persona) estão em português, porque o DIO Agent e os seus usuários falam português do Brasil. A documentação para pessoas está nas duas línguas.

### A skill em resumo

**Regras defensivas** (vêm antes de tudo): autorização primeiro, contexto antes de comando, defesa e não ataque, cuidado extra em produção, nada de CVEs ou IDs inventados e nada de segredos no chat.

**Processo:** entender o cenário → escolher o tipo de análise (código, configuração ou infraestrutura) → explicar a vulnerabilidade → avaliar o risco → investigar como um profissional → orientar a correção → validar a correção → verificar o aprendizado.

Para servidores e sistemas em execução, o agente **deve parar e perguntar** antes de qualquer análise ou comando. Para código que já está no projeto, ele pode começar, mas declara as hipóteses e as confirma no fim.

---

## Melhoria escolhida: um formato padrão de análise

Entre as ideias de evolução do desafio, escolhi **fazer toda análise terminar no mesmo formato**, para comparar casos diferentes lado a lado, de uma falha de código a uma configuração insegura de servidor:

```
## Análise de vulnerabilidade

**Alvo:** o que foi analisado e em qual ambiente
**Hipóteses:** o que foi assumido sem confirmação
**Vulnerabilidade:** nome da falha
**Referências:** OWASP Top 10 · CWE · MITRE ATT&CK
**Pilar afetado (CIA):** confidencialidade, integridade e/ou disponibilidade
**Impacto:** ...
**Probabilidade:** ...
**Severidade:** Baixa | Média | Alta | Crítica, porque ...
**Correção recomendada:** causa raiz primeiro, depois defesas adicionais
**Como validar:** como confirmar a mitigação
**Status:** Vulnerável | Parcialmente mitigado | Mitigado
```

No meu primeiro teste de SQL Injection, o agente se afastou desse formato. Ajustei a skill para tornar todos os campos obrigatórios e acrescentei o campo `Hipóteses`. O teste do Ubuntu, feito depois, gerou o bloco completo (print acima). Testar, encontrar uma lacuna e corrigir as instruções é o ciclo que eu usaria com qualquer agente.

---

## Como rodar

1. **Instale o harness Hermes** seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs). Qualquer harness compatível com `AGENTS.md` também funciona (Claude Code, Codex, OpenCode, Google Antigravity).
2. **Clone este repositório** com `git clone`, usando a URL do botão verde **Code** desta página.
3. **Abra um terminal dentro da pasta do projeto**, a que tem o `AGENTS.md`, e inicie o agente:

   ```bash
   cd dio-agent-cybersecurity
   hermes
   ```

   Rode de dentro da pasta. Aberto em outro lugar, o harness não encontra o `AGENTS.md` e o agente não conhece a skill.

4. **Experimente:**

   ```
   Como especialista em AppSec, analise o agent/app.py: encontre a falha, explique
   como ela seria explorada, cite a técnica do MITRE ATT&CK e me oriente a corrigir.
   ```

   ```
   Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele mais seguro?
   ```

   No segundo pedido, confira se o agente pergunta o contexto antes de sugerir qualquer comando.

> O `agent/app.py` é **propositalmente vulnerável**. Rode apenas localmente, para estudo.

---

## O que eu aprendi

- **Dá para especializar um agente só com arquivos.** A mudança de comportamento entre os dois testes de SQL Injection vem inteiramente de algumas centenas de linhas de Markdown.
- **Instrução precisa de teste, como código.** O primeiro teste revelou uma ambiguidade (quando perguntar o contexto em código e em servidor). Corrigir a instrução corrigiu o comportamento.
- **O contexto muda a severidade.** A mesma porta aberta era crítica num cenário e aceitável em outro, e o agente aprendeu a explicar por quê.
- **Efeitos colaterais do harness importam.** Durante o teste do Ubuntu, o recurso de autoaperfeiçoamento do Hermes criou skills extras (`server-hardening`, `appsec-code-review`) na pasta dele, fora deste repositório. Vale saber disso ao auditar o que um agente realmente usou.

---

## Próximos passos

- [ ] Skill `security-testing`: planejar testes de segurança para uma aplicação de laboratório.
- [ ] Skill `security-study-path`: uma trilha de estudos em cibersegurança sob medida para o estudante.
- [ ] Mais cenários: configuração insegura (por exemplo, um servidor web com listagem de diretórios) e permissões de armazenamento em nuvem.
- [ ] DevSecOps: rodar a análise em cada pull request, antes de chegar à produção.

---

## Estrutura do repositório

```
dio-agent-cybersecurity/
├── README.md / README.pt-BR.md      Este guia
├── AGENTS.md                        Definição do agente (lida pelo harness)
├── CLAUDE.md                        Atalho para o Claude Code
├── agent/
│   ├── persona.md                   Personalidade e tom (+ seção de segurança)
│   ├── app.py                       Login propositalmente vulnerável (laboratório)
│   ├── app_corrigido.py             Versão corrigida
│   └── knowledge/
│       ├── security-basics.md       Base de conhecimento de segurança (nova)
│       ├── dio-platform.md
│       └── learning-experiences.md
├── skills/
│   ├── vulnerability-analysis/      A skill nova (SKILL.md + READMEs)
│   └── ...                          As skills originais do DIO Agent
└── docs/
    ├── evidence/                    Prints dos testes
    ├── dio-agent-original-README.md README original do DIO Agent
    ├── glossary.md
    └── youcom-mcp.md
```

## Ética

Todos os testes usaram código meu e um servidor de laboratório meu. Use este agente apenas em sistemas seus ou com autorização formal para testar. Testar sistemas sem permissão é crime na maioria dos países, inclusive no Brasil (Lei 12.737/2012).

## Créditos

Construído sobre o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me), seguindo o desafio de projeto de cibersegurança. O README original está preservado em [`docs/dio-agent-original-README.md`](docs/dio-agent-original-README.md).
