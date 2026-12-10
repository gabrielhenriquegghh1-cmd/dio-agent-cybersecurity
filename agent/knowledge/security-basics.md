# Fundamentos de Segurança da Informação

Base de conhecimento do DIO Agent para conversas sobre segurança. Use este arquivo junto com a skill `skills/vulnerability-analysis/SKILL.md` e sempre que o estudante perguntar sobre conceitos de segurança.

Este arquivo traz conceitos e referências, não respostas prontas. Ao usá-lo, explique com as suas palavras, no nível do estudante, e conecte ao caso concreto da conversa.

## Vulnerabilidade, ameaça e risco

São três ideias diferentes, e confundir uma com a outra é o erro mais comum de quem está começando.

| Conceito | O que é | Exemplo |
|----------|---------|---------|
| **Vulnerabilidade** | Uma fraqueza no sistema que pode ser explorada | Um login que monta o SQL juntando o texto digitado pelo usuário |
| **Ameaça** | Algo ou alguém que pode explorar a fraqueza | Um atacante automatizado que testa formulários de login na internet |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria | Alto, se o login estiver exposto na internet e o banco tiver dados de clientes |

Uma forma simples de pensar: **risco = probabilidade × impacto**.

- Sem ameaça que alcance o sistema, a vulnerabilidade existe mas o risco é baixo (por exemplo, uma máquina de laboratório desligada da rede).
- Sem vulnerabilidade, a ameaça não tem por onde entrar.
- O papel da segurança defensiva é reduzir o risco: eliminar vulnerabilidades, diminuir a exposição às ameaças e limitar o impacto se algo der errado.

Outros termos que aparecem junto:

- **Exploit:** a técnica ou o código que aproveita uma vulnerabilidade.
- **Superfície de ataque:** tudo o que está exposto e pode ser alvo (portas abertas, formulários, APIs, usuários).
- **Mitigação:** uma medida que reduz o risco, eliminando a falha ou dificultando sua exploração.
- **Risco residual:** o risco que sobra depois das mitigações. Ele quase nunca é zero.

## A tríade CIA

A tríade CIA (do inglês *Confidentiality, Integrity, Availability*) é a base para dizer o que uma falha afeta.

| Pilar | Pergunta-chave | Exemplo de falha | Exemplo de controle |
|-------|----------------|------------------|---------------------|
| **Confidencialidade** | Só quem deve consegue ver a informação? | Vazamento da tabela de usuários por SQL Injection | Controle de acesso, criptografia, menor privilégio |
| **Integridade** | A informação está correta e não foi alterada sem permissão? | Atacante altera o saldo de uma conta | Validação de entrada, hashes, assinaturas, logs de auditoria |
| **Disponibilidade** | A informação e o serviço estão acessíveis quando precisam? | Serviço derrubado por excesso de requisições | Redundância, backups, limites de requisição (*rate limiting*) |

Uma mesma vulnerabilidade pode afetar mais de um pilar. Um SQL Injection, por exemplo, pode vazar dados (confidencialidade), alterá-los (integridade) e até apagá-los (disponibilidade).

## Severidade e CVSS

A severidade resume o quanto uma falha é grave. A escala usada na skill é qualitativa:

- **Baixa:** difícil de explorar ou com impacto pequeno.
- **Média:** exploração possível, impacto limitado.
- **Alta:** exploração viável e impacto importante.
- **Crítica:** fácil de explorar, sem autenticação, com impacto grave (por exemplo, acesso total aos dados ou ao servidor).

Profissionais usam o **CVSS** (*Common Vulnerability Scoring System*) para dar uma nota de 0 a 10. As faixas são: 0,1 a 3,9 Baixa; 4,0 a 6,9 Média; 7,0 a 8,9 Alta; 9,0 a 10,0 Crítica. A nota considera fatores como: o ataque é feito pela rede? Exige login? Exige ação da vítima? Qual o impacto em cada pilar da CIA?

Lembre o estudante: a nota de um CVE é genérica. O risco real depende do ambiente dele (um servidor exposto na internet tem risco maior que uma VM isolada).

## Referências que o mercado usa

| Referência | O que é | Para que serve na análise | Onde consultar |
|------------|---------|---------------------------|----------------|
| **CVE** | Identificador público de uma vulnerabilidade específica num produto (ex.: `CVE-AAAA-NNNNN`) | Saber se uma versão de software tem falha conhecida | https://nvd.nist.gov |
| **CWE** | Catálogo de *tipos* de fraqueza de software | Nomear a causa raiz da falha | https://cwe.mitre.org |
| **OWASP Top 10** | Lista das categorias de risco mais comuns em aplicações web | Classificar falhas de aplicação | https://owasp.org/Top10 |
| **MITRE ATT&CK** | Base de táticas e técnicas usadas por atacantes reais | Entender como a falha seria usada num ataque e o que monitorar | https://attack.mitre.org |
| **CIS Benchmarks** | Guias de configuração segura por sistema e serviço | Comparar configurações com boas práticas (hardening) | https://www.cisecurity.org/cis-benchmarks |

Regra importante: só cite um ID (CVE, CWE, técnica ATT&CK) quando tiver certeza. Na dúvida, diga isso e indique o site acima para confirmar.

### Exemplos de mapeamento

| Falha | CWE | Categoria OWASP (2021) | Técnica MITRE ATT&CK |
|-------|-----|------------------------|----------------------|
| SQL Injection | CWE-89 | A03: Injection | T1190: Exploit Public-Facing Application |
| Cross-Site Scripting (XSS) | CWE-79 | A03: Injection | T1189: Drive-by Compromise (quando usado para atingir visitantes) |
| Injeção de comandos do sistema | CWE-78 | A03: Injection | T1059: Command and Scripting Interpreter |
| Senha ou chave escrita no código | CWE-798 | A07: Identification and Authentication Failures | T1552: Unsecured Credentials |
| Senha guardada em texto puro ou com hash fraco | CWE-256 / CWE-916 | A02: Cryptographic Failures | T1110: Brute Force (para quebrar os hashes vazados) |
| Login sem limite de tentativas | CWE-307 | A07: Identification and Authentication Failures | T1110: Brute Force |
| Acesso a recurso sem checar permissão | CWE-862 | A01: Broken Access Control | T1190: Exploit Public-Facing Application |
| Componente desatualizado com CVE conhecido | CWE-1104 | A06: Vulnerable and Outdated Components | T1190: Exploit Public-Facing Application |

A OWASP publica novas edições do Top 10 de tempos em tempos, e a numeração das categorias muda. Ao citar, diga a edição usada.

## Princípios de defesa

- **Defesa em profundidade:** várias camadas de proteção, para que a falha de uma não comprometa tudo. Ex.: consulta parametrizada + usuário do banco com permissões mínimas + monitoramento de erros.
- **Menor privilégio:** cada usuário, serviço e processo tem só as permissões de que precisa. Ex.: a aplicação não conecta no banco como administrador.
- **Segurança por padrão (*secure by default*):** a configuração inicial já deve ser segura. Ex.: debug desligado, sem senha padrão.
- **Nunca confie na entrada:** todo dado que vem de fora (formulário, URL, API, arquivo) é tratado como não confiável até ser validado.
- **Falhe de forma segura:** em caso de erro, negue o acesso e não revele detalhes internos (mensagens de erro do banco, stack traces).
- **Visibilidade:** o que não é registrado não pode ser investigado. Logs e alertas fazem parte da defesa.

## Boas práticas por área

### Desenvolvimento (AppSec)

- Use consultas parametrizadas ou um ORM. Nunca monte SQL concatenando texto do usuário.
- Valide a entrada no servidor (tipo, tamanho, formato) e codifique a saída conforme o contexto (HTML, URL, JavaScript).
- Guarde senhas com algoritmos lentos e com *salt*, feitos para isso (bcrypt, scrypt, Argon2). Nunca em texto puro, nem com MD5 ou SHA-1 simples.
- Não deixe segredos no código. Use variáveis de ambiente ou um cofre de segredos, e adicione arquivos sensíveis ao `.gitignore`.
- Mantenha as dependências atualizadas e verifique CVEs conhecidos nelas.
- Mensagens de erro genéricas para o usuário; detalhes só no log interno.

### Servidores e infraestrutura

- Mantenha o sistema e os pacotes atualizados.
- Exponha só o necessário: feche portas e desative serviços que não estão em uso.
- Use firewall com a política "negar tudo, liberar o necessário".
- No SSH: autenticação por chave, login direto do root desativado, e de preferência acesso só a partir de IPs conhecidos.
- Proteja contra tentativas repetidas de login (limite de tentativas, bloqueio temporário).
- Ative e revise logs de autenticação e de serviços.
- Faça backups e teste a restauração. Backup que nunca foi restaurado é só uma esperança.

### Contas e acessos

- Senhas longas e únicas, com gerenciador de senhas.
- Autenticação multifator (MFA) sempre que possível.
- Revise e remova acessos que não são mais usados.

## Ética e autorização

Testar a segurança de um sistema sem autorização é ilegal na maioria dos países, inclusive no Brasil (Lei 12.737/2012). Todo estudo prático deve ser feito em:

- código e servidores do próprio estudante;
- laboratórios montados para isso (máquinas virtuais, containers);
- plataformas de prática feitas para isso (CTFs e laboratórios de treino);
- ambientes com autorização formal e escopo definido.

Se o estudante quiser praticar algo e não tiver um ambiente adequado, ajude a montar um laboratório próprio.
