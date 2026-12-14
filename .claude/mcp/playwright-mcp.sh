#!/bin/bash
# Lance le serveur MCP Playwright (navigateur sans interface, profil en mémoire).
# En session cloud, réutilise le Chromium préinstallé (/opt/pw-browsers) ;
# ailleurs, laisse @playwright/mcp utiliser son propre navigateur.
set -euo pipefail
args=(--headless --isolated --output-dir .playwright-mcp)
if [ -x /opt/pw-browsers/chromium ]; then
  args+=(--executable-path /opt/pw-browsers/chromium --no-sandbox)
fi
exec npx -y @playwright/mcp@0.0.87 "${args[@]}" "$@"
