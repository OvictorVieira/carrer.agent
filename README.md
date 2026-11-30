# Career Consultant

Skill do Claude Code e Codex para consultoria de carreira contínua: perfil, currículos ATS, análise de vagas, mensagens, entrevistas, estudos e propostas.

Este repositório contém apenas instruções e modelos em branco. Seus dados ficam no **seu** Google Drive, na pasta `Career-Consultant-App`, acessada pelo connector do Claude ou pela pasta do Google Drive para computador.

## Requisitos

- Claude Code ou Codex, macOS ou Linux, Python 3.
- Connector Google Drive do Claude, ou pasta da base acessível pelo Google Drive para computador.

## Instalação

```bash
git clone https://github.com/OvictorVieira/carrer.agent.git
cd carrer.agent
bash install.sh
```

Para Claude, conecte o Google Drive em claude.ai e no Claude Code via `/mcp`; alternativamente, informe o caminho da pasta sincronizada. Abra uma sessão nova e use `/career-consultant`.

Para Codex, execute `bash install.sh --codex`, abra uma sessão nova, use `$career-consultant` e informe o caminho da pasta sincronizada do Google Drive. O caminho pode apontar para `My Drive` ou para a própria pasta `Career-Consultant-App`.

Pelo connector do Claude, o agente cria a base após sua confirmação. Pela pasta sincronizada, use uma base existente. Para atualizar: `git pull && bash install.sh --update` no Claude ou `git pull && bash install.sh --codex --update` no Codex. Em outro computador, repita a instalação e conecte a mesma base.

## Como os dados são guardados

- Com o connector do Claude, `~/.cache/career-consultant` guarda uma cópia local e cada gravação cria uma nova versão no Drive.
- Com pasta sincronizada, a skill lê e grava os arquivos locais; a sincronização com a nuvem depende do Google Drive para computador.
- Use uma sessão gravando por vez.
- O que o agente lê é processado pelo provedor do modelo. Não compartilhe a pasta nem publique seus arquivos.

## Exemplos

- Analise esta vaga e avalie minha aderência.
- Adapte meu CV em inglês para esta oportunidade e salve como nova versão.
- Tenho entrevista amanhã: simule com uma pergunta por vez.
- Registre o feedback que recebi e ajuste meu plano de estudos.

## Desenvolvimento

```bash
python3 -B -m unittest discover -s tests

# comportamento da skill com um Drive simulado (consome seu limite do Claude)
claude plugin eval . --runs 3 --ablation none --no-publish --trust-plugin \
  --allow-tools Bash ToolSearch Write Edit --model sonnet --judge-model sonnet
```
