# DIO Agent: Cybersecurity Mentor

🇺🇸 English | [🇧🇷 Português](README.pt-BR.md)

A specialization of the open-source [DIO Agent](https://github.com/digitalinnovationone/dio-agent) that turns a general study mentor into a **defensive security mentor**. It analyzes vulnerabilities the way a security professional would: it asks for context first, assesses impact, likelihood and severity, guides the fix, and validates that the fix worked.

No model was trained. The agent learns only from Markdown files: one new skill, one knowledge file, and small changes to its persona and `AGENTS.md`.

> Final project of the DIO cybersecurity course. Every test in this repository was run against my own code and my own lab server.

---

## Why this specialization

Ask a generic AI chat "is this code secure?" and it usually labels the bug and pastes a fix, sometimes along with ready-to-use attack payloads. That skips the part that matters most in real security work: **context**. The same flaw is a minor finding on an isolated lab VM and a critical incident on an internet-facing server.

I wanted an agent that behaves like a senior AppSec or infrastructure engineer mentoring a junior:

- **asks before acting:** no command before it understands the environment;
- **thinks in risk:** risk = likelihood × impact, in the user's real context;
- **teaches the root cause**, so the user can repeat the analysis alone;
- **stays defensive and ethical:** only systems the user owns or is authorized to test, no exploit payloads.

---

## Results

### 1. Generic agent vs. specialized agent: SQL Injection

Same vulnerable `app.py`, same request. Before the specialization, the agent explained the flaw well but handed out working payloads and never asked about the environment. After it, the agent explains the exploitation conceptually, cites OWASP, CWE and MITRE ATT&CK, rates severity by context, and validates the fixed version.

| Without the skill | With the skill |
|---|---|
| ![Generic agent analysis](docs/evidence/01-generic-agent-sqli-1.png) | ![Specialized agent analysis](docs/evidence/02-specialized-agent-sqli-1.png) |
| ![Generic agent payloads](docs/evidence/01-generic-agent-sqli-2.png) | ![Specialized agent fix and validation](docs/evidence/02-specialized-agent-sqli-2.png) |

The specialized run also re-scanned the fixed file and reported `app.py` as **Vulnerable (critical)** and `app_corrigido.py` as **mitigated** ([full screenshot](docs/evidence/02-specialized-agent-sqli-3.png)).

### 2. Ubuntu lab server exposed to the internet

I described only "an Ubuntu lab server exposed to the internet". The agent's **first answer was a question, not a command**:

![First context question](docs/evidence/03-ubuntu-01-first-context-question.png)

Over the session it guided a full hardening, always with read-only checks first and one question at a time:

| Step | Evidence |
|---|---|
| Asks what is exposed before suggesting anything | [02](docs/evidence/03-ubuntu-02-asks-what-is-exposed.png) |
| Explains each read-only check and what to look for | [03](docs/evidence/03-ubuntu-03-read-only-checks.png) |
| Flags MySQL open to the internet as critical; suggests a reversible fix first and warns not to lock out SSH | [04](docs/evidence/03-ubuntu-04-critical-exposure.png) |
| Least privilege: a dedicated read-only database user, password never pasted in chat | [05](docs/evidence/03-ubuntu-05-least-privilege-user.png) |
| Validates from outside that port 3306 no longer answers | [06](docs/evidence/03-ubuntu-06-external-validation.png) |
| Finds Redis and MongoDB also listening on all interfaces | [07](docs/evidence/03-ubuntu-07-more-services-found.png) |

It closed with the standard analysis block, including assumptions, CWE references, residual risks and next steps:

![Final analysis block](docs/evidence/03-ubuntu-08-final-analysis-block.png)

---

## What I created and changed

| File | Change | Purpose |
|------|--------|---------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **New** | The script the agent follows: 6 defensive rules, an 8-step process and a fixed output format |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **New** | Explains the skill for people ([Portuguese version](skills/vulnerability-analysis/README.pt-BR.md)) |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **New** | Vulnerability vs. threat vs. risk, CIA triad, severity and CVSS, CVE, CWE, OWASP Top 10, MITRE ATT&CK, defense principles, best practices and ethics |
| [`agent/persona.md`](agent/persona.md) | Changed | New section "Quando o assunto é segurança": how the mentor behaves on security topics |
| [`AGENTS.md`](AGENTS.md) | Changed | Skill added to the skills table, knowledge file listed, and a "security is always defensive" rule |
| [`agent/app.py`](agent/app.py) | **New** | Intentionally vulnerable login (SQL built by string concatenation), for lab use only |
| [`agent/app_corrigido.py`](agent/app_corrigido.py) | **New** | Fixed version: parameterized query, scrypt password hashing, constant-time comparison |
| [`docs/evidence/`](docs/evidence/) | **New** | Screenshots of every test |

The agent's own files (skill, knowledge, persona) are in Portuguese, because the DIO Agent and its users speak Brazilian Portuguese. The documentation for people is in both languages.

### The skill in short

**Defensive rules** (they come before everything else): authorization first, context before commands, defense not attack, extra care in production, no made-up CVEs or IDs, and no secrets in the chat.

**Process:** understand the scenario → pick the analysis type (code, configuration or infrastructure) → explain the vulnerability → assess risk → investigate like a professional → guide the fix → validate the fix → check learning.

For servers and running systems the agent **must stop and ask** before any analysis or command. For code already in the user's project it may start, but it states its assumptions and confirms them at the end.

---

## Improvement chosen: a standard analysis format

From the improvement ideas in the challenge, I chose to **make every analysis end in the same format**, so different cases can be compared side by side, from a code flaw to a server misconfiguration:

```
## Análise de vulnerabilidade

**Alvo:** target and environment
**Hipóteses:** what was assumed without confirmation
**Vulnerabilidade:** name of the flaw
**Referências:** OWASP Top 10 · CWE · MITRE ATT&CK
**Pilar afetado (CIA):** confidentiality, integrity and/or availability
**Impacto:** ...
**Probabilidade:** ...
**Severidade:** Low | Medium | High | Critical, because ...
**Correção recomendada:** root cause first, then extra defenses
**Como validar:** how to confirm the mitigation
**Status:** Vulnerable | Partially mitigated | Mitigated
```

My first SQL Injection test showed the agent drifting from this format. I tightened the skill to make every field mandatory and added the `Hipóteses` field. The Ubuntu test afterwards produced the complete block (screenshot above). Testing, finding a gap and fixing the instructions is the iteration loop I'd use for any agent.

---

## How to run it

1. **Install the Hermes harness** by following the [official documentation](https://hermes-agent.nousresearch.com/docs). Any harness compatible with `AGENTS.md` also works (Claude Code, Codex, OpenCode, Google Antigravity).
2. **Clone this repository** with `git clone`, using the URL from the green **Code** button on this page.
3. **Open a terminal inside the project folder**, the one that contains `AGENTS.md`, and start the agent:

   ```bash
   cd dio-agent-cybersecurity
   hermes
   ```

   Run it from inside the folder. Started anywhere else, the harness doesn't find `AGENTS.md` and the agent won't know about the skill.

4. **Try it:**

   ```
   As an AppSec specialist, review agent/app.py: find the flaw, explain how it
   would be exploited, cite the MITRE ATT&CK technique and guide me to fix it.
   ```

   ```
   I have an Ubuntu lab server exposed to the internet. How do I secure it?
   ```

   In the second prompt, check that the agent asks for context before suggesting any command.

> `agent/app.py` is **intentionally vulnerable**. Run it only locally, for study.

---

## What I learned

- **An agent can be specialized with files alone.** The behavior change between the two SQL Injection runs comes entirely from a few hundred lines of Markdown.
- **Instructions need testing like code does.** The first test exposed an ambiguity (when to ask for context with code vs. servers). Fixing the instruction fixed the behavior.
- **Context changes severity.** The same open port was critical in one framing and acceptable in another, and the agent learned to say why.
- **Harness side effects matter.** During the Ubuntu test, Hermes' self-improvement feature created extra skills (`server-hardening`, `appsec-code-review`) in its own folder, outside this repository. Worth knowing when you audit what an agent actually used.

---

## Roadmap

- [ ] `security-testing` skill: plan security tests for a lab application.
- [ ] `security-study-path` skill: a cybersecurity study track tailored to the student.
- [ ] More scenarios: insecure configuration (e.g. a web server with directory listing), cloud storage permissions.
- [ ] DevSecOps: run the analysis on every pull request before it reaches production.

---

## Repository structure

```
dio-agent-cybersecurity/
├── README.md / README.pt-BR.md      This guide
├── AGENTS.md                        Agent definition (read by the harness)
├── CLAUDE.md                        Shortcut for Claude Code
├── agent/
│   ├── persona.md                   Personality and tone (+ security section)
│   ├── app.py                       Intentionally vulnerable login (lab)
│   ├── app_corrigido.py             Fixed version
│   └── knowledge/
│       ├── security-basics.md       Security knowledge base (new)
│       ├── dio-platform.md
│       └── learning-experiences.md
├── skills/
│   ├── vulnerability-analysis/      The new skill (SKILL.md + READMEs)
│   └── ...                          The original DIO Agent skills
└── docs/
    ├── evidence/                    Test screenshots
    ├── dio-agent-original-README.md The original DIO Agent README
    ├── glossary.md
    └── youcom-mcp.md
```

## Ethics

All tests used my own code and my own lab server. Only use this agent on systems you own or are formally authorized to test. Testing systems without permission is illegal in most countries, including Brazil (Law 12.737/2012).

## Credits

Built on top of the [DIO Agent](https://github.com/digitalinnovationone/dio-agent) by [DIO](https://dio.me), following the cybersecurity project challenge. The original README is preserved in [`docs/dio-agent-original-README.md`](docs/dio-agent-original-README.md).
