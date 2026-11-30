#!/usr/bin/env bash
# Instala a skill no Claude Code. Não usa rede e não toca na base do usuário.
# Uso: bash install.sh [--codex] [--update]
set -euo pipefail
umask 077
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$HERE/skill/career-consultant"
CACHE="$HOME/.cache/career-consultant"
MODE=""
AGENT="claude"
for option in "$@"; do
  case "$option" in
    --update) MODE="--update" ;;
    --codex) AGENT="codex" ;;
    *) echo 'Uso: bash install.sh [--codex] [--update]' >&2; exit 2 ;;
  esac
done
DEST="$HOME/.$AGENT/skills/career-consultant"
if [[ ! -f "$SOURCE/SKILL.md" ]]; then
  echo "Skill não encontrada em $SOURCE" >&2
  exit 1
fi

mkdir -p "$CACHE" "$HOME/.$AGENT/skills"
if [[ -e "$DEST" || -L "$DEST" ]]; then
  if diff -rq -x __pycache__ "$SOURCE" "$DEST" >/dev/null 2>&1; then
    echo "Skill já atualizada: $DEST"
  elif [[ "$MODE" == --update ]]; then
    mkdir -p "$CACHE/backups"
    backup="$(mktemp -d "$CACHE/backups/skill-XXXXXX")"
    mv "$DEST" "$backup/career-consultant"
    cp -R "$SOURCE" "$DEST"
    echo "Skill atualizada: $DEST (anterior em $backup)"
  else
    echo "Já existe uma skill diferente em $DEST. Nada foi alterado; use --update." >&2
    exit 1
  fi
else
  cp -R "$SOURCE" "$DEST"
  echo "Skill instalada: $DEST"
fi

if [[ "$AGENT" == codex ]]; then
  cat <<'NEXT'

Abra uma sessão nova do Codex, use $career-consultant e informe a pasta local do Google Drive se o connector não estiver conectado.
NEXT
else
  cat <<'NEXT'

Próximos passos:
1. Em claude.ai, Settings, Connectors, ative o Google Drive.
2. No Claude Code, rode /mcp e entre na sua conta Google.
3. Abra uma sessão nova e use /career-consultant (veja PROMPT-INICIAL.md).
NEXT
fi
