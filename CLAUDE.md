# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A distributable Claude Code and Codex skill for ongoing career consulting. The repository is **public**; user data lives in each user's Google Drive, accessed through the Claude connector or a locally synchronized folder. All user-facing content is in Brazilian Portuguese.

## Commands

```bash
python3 -B -m unittest discover -s tests          # all tests
python3 -B -m unittest tests.test_cache           # one module
bash -n install.sh                                # syntax check
HOME="$(mktemp -d)" bash install.sh               # try the installer safely

# behavior evals against a mocked Drive (paid model runs; add --case '04*' for one)
claude plugin eval . --runs 3 --ablation none --no-publish --trust-plugin \
  --allow-tools Bash ToolSearch Write Edit --model sonnet --judge-model sonnet
```

Evals run in an isolated `HOME` with an agent-played Drive mock per case (`evals/<case>/mocks/`); they never touch a real Drive or cache. All mock data must stay fictitious. `.claude-plugin/plugin.json` exists so the repository can be evaluated as a plugin.

`install.sh` copies `skill/career-consultant` into `~/.claude/skills` or, with `--codex`, `~/.codex/skills`. Apply edits with `bash install.sh --update` or `bash install.sh --codex --update`, respectively.

## Architecture

- `skill/career-consultant/SKILL.md` is the entry point and routes to `references/`: `storage.md` (Drive protocol), `onboarding.md`, `persistence.md`, `workflows.md`.
- `templates/` seeds a new user's base; its relative paths are the base layout.
- `scripts/cache.py` manages `~/.cache/career-consultant`. It never uses the network: only the agent can call the connector, so the agent reports Drive ids and modification times to the script.

## Constraints

- The Claude Drive connector cannot change an existing file's content. Follow `references/storage.md` for connector writes and for the separate local-folder workflow.
- Never commit personal data: no names, employers, salaries, interview content, CVs, Drive ids or anything copied from a user's base. Templates stay blank. Review the diff for this before every commit.
- The base folder name `Career-Consultant-App` appears in `storage.md`, `SKILL.md` and `README.md`; change them together.
