#!/bin/bash
# Prépare l'environnement Python (calculs + génération Word/Excel/PDF)
set -euo pipefail

# Uniquement dans les sessions cloud de Claude Code
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}"

# Installe seulement si requirements.txt ou ce script ont changé
pyhashes="$(python3 -I -c 'import sysconfig; print(sysconfig.get_path("purelib"))')/.session-start.sha256"
if ! sha256sum --check --status "$pyhashes" 2>/dev/null; then
  rm -f "$pyhashes"
  python3 -m pip install --quiet -r requirements.txt
  sha256sum "$PWD/.claude/hooks/session-start.sh" "$PWD/requirements.txt" > "$pyhashes" || rm -f "$pyhashes"
fi

# CLI Firecrawl (skills .claude/skills/firecrawl*) : recherche et lecture web
if ! command -v firecrawl >/dev/null 2>&1; then
  npm install -g --silent firecrawl-cli@latest || echo "firecrawl-cli : installation impossible" >&2
fi

# CLI freelm (API LLM gratuites, voir CLAUDE.md) : version figée
if ! command -v freelm >/dev/null 2>&1 || [ "$(freelm --version 2>/dev/null)" != "freelm 0.7.2" ]; then
  npm install -g --silent freelm@0.7.2 || echo "freelm : installation impossible" >&2
fi
