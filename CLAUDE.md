# CLAUDE.md

Ce fichier guide Claude Code lorsqu'il travaille dans ce dépôt.

## Contexte

Dépôt de travail d'un ingénieur en **maîtrise d'œuvre** (MOE, missions loi MOP :
DET, OPC, AOR et, selon les opérations, VISA et EXE). Il contient
les documents de suivi de chantier, des modèles et des scripts qui les produisent.

## Langue et style

- Rédiger en **français**, ton professionnel, factuel et neutre.
- Les écrits contractuels (OS, courriers, PV) doivent être précis : dates,
  références de marché, lots, entreprises, délais et montants HT/TTC.
- Unités SI ; séparateur décimal virgule dans les documents, point dans le code.
- Montants : `12 345,67 € HT`. Dates : `JJ/MM/AAAA`.

## Cadre de référence

- CCAG Travaux 2021 (marchés publics) ou NF P 03-001 (marchés privés) :
  toujours vérifier lequel s'applique avant de citer un article.
- Pièces du marché : CCAP, CCTP, DPGF/BPU, planning contractuel.
- DTU et normes NF applicables au lot concerné.
- **Ne jamais inventer** un article, une référence normative, un délai
  contractuel ou un montant. Signaler explicitement ce qui reste à vérifier
  (`[À VÉRIFIER]`).

## Documents types

| Document | Points clés |
|---|---|
| Compte rendu de chantier | présents/absents/diffusion, avancement par lot, observations numérotées et reconduites, décisions, actions (qui / quoi / quand), prochaine réunion |
| Ordre de service | objet, fondement contractuel, incidence délai et prix, date d'effet, signatures |
| Situation de travaux | cumul précédent, avancement par poste, révision, retenue de garantie, avances, pénalités, TVA |
| PV de réception / réserves | date, réserves par lot et localisation, délai de levée, suivi des levées |
| DOE | liste des pièces par lot, complétude, relances |
| Courriers / mises en demeure | référence, rappel des faits, fondement, délai imparti, conséquences |

## Organisation des fichiers

- `chantiers/<operation>/` : un dossier par opération
  (`cr/`, `os/`, `situations/`, `reserves/`, `doe/`, `courriers/`)
- `modeles/` : gabarits réutilisables (Word, Excel)
- `scripts/` : outils Python (génération docx/xlsx/pdf, calculs de situations)

## Outils Python

Bibliothèques installées automatiquement en session cloud (voir
`requirements.txt` et `.claude/hooks/session-start.sh`) :
`pandas`, `numpy`, `matplotlib` (graphiques), `openpyxl` (Excel), `python-docx` (Word), `reportlab` (PDF).

## Confidentialité et Git

- Ne pas committer de données personnelles (acquéreurs, coordonnées privées),
  de RIB ni de secrets.
- Messages de commit courts, en français.

## Skills du projet

- `find-skills` : rechercher et installer des skills publics (skills.sh).
- `thermique-batiment-fr` : U de paroi, Glaser, ponts thermiques, contrôle
  RE2020 / RT existant, VISA et suivi de chantier thermique.
- `stop-slop` (hardikpandya/stop-slop, MIT) : supprimer les tics d'écriture
  IA (formules creuses, contrastes artificiels, remplissage). Les règles de
  ce fichier priment : dans les écrits contractuels (OS, PV, mises en
  demeure), conserver les formulations juridiques et la voix passive
  d'usage lorsqu'elles sont requises.
- `skill-creator` (anthropics/skills, Apache 2.0) : créer, modifier et
  évaluer des skills (tests, benchmark, optimisation de la description).
- Skills marketing (coreyhaines31/marketingskills, MIT ; licence dans
  `.claude/skills/_licences/`), sélection de 9 skills : `product-marketing`
  (positionnement, à lancer en premier), `marketing-plan`, `content-strategy`,
  `copywriting`, `copy-editing`, `seo-audit`, `ai-seo`, `social`,
  `public-relations`.
- Skills Firecrawl (firecrawl/cli, ISC ; licence dans `.claude/skills/_licences/`) :
  recherche et lecture web via la CLI `firecrawl` (installée par le hook de
  session). Point d'entrée `firecrawl`, puis `firecrawl-search`, `-scrape`,
  `-map`, `-crawl`, `-agent`, `-interact`, `-download`, `-monitor`, `-parse`
  (PDF/DOCX/XLSX locaux), `-alexandria`, `-research-index`, `-developer-index`.
  Sans compte : recherche, scrape et interact seulement (palier gratuit
  limité) ; le reste demande `firecrawl login --browser`. Résultats dans
  `.firecrawl/` (non versionné). Usage MOE : textes officiels (Légifrance,
  CCAG), fiches produits, avis techniques, DTU publics ; toute source citée
  dans un écrit contractuel reste à vérifier (`[À VÉRIFIER]`).

## Serveurs MCP du projet

- `context7` (déclaré dans `.mcp.json`, serveur distant `https://mcp.context7.com/mcp`,
  sans clé) : documentation à jour des bibliothèques (pandas, openpyxl,
  python-docx, reportlab…) pour le travail sur `scripts/`. Utilisé aussi par
  le sous-agent `docs-lookup` (outils `mcp__context7__*`). Une clé API
  facultative relève les quotas (en-tête `CONTEXT7_API_KEY`) : ne jamais la
  committer.
- `playwright` (déclaré dans `.mcp.json`, lancé par
  `.claude/mcp/playwright-mcp.sh`, `@playwright/mcp` 0.0.87) : pilotage d'un
  navigateur sans interface (consultation de portails, captures d'écran,
  formulaires). En session cloud, réutilise le Chromium préinstallé
  (`/opt/pw-browsers`). Fichiers produits dans `.playwright-mcp/` (non versionné).
- `everything` (déclaré dans `.mcp.json`,
  `@modelcontextprotocol/server-everything` 2.4.1) : serveur de démonstration
  officiel du protocole MCP (outils de test : `echo`, `get-sum`,
  `get-tiny-image`, ressources, prompts, journaux). Sert à tester des clients
  ou des serveurs MCP, sans usage pour le chantier. Attention : son outil
  `get-env` affiche les variables d'environnement de la session ; ne pas
  l'appeler si des secrets y figurent.
- `sequential-thinking` (déclaré dans `.mcp.json`,
  `@modelcontextprotocol/server-sequential-thinking` 2.2.1) : outil
  `sequentialthinking` pour dérouler un raisonnement par étapes numérotées,
  révisables et ramifiables (analyse d'un litige, d'un retard, d'un
  enchaînement de lots). Aucun accès réseau ni fichier ; les étapes ne sont
  pas conservées d'une session à l'autre.
- `memory` (déclaré dans `.mcp.json`, `@modelcontextprotocol/server-memory`
  2.2.3) : mémoire durable sous forme de graphe (entités, relations,
  observations), stockée dans `chantiers/memoire.jsonl`, **versionné**. Pour
  la conserver d'une session cloud à l'autre, committer ce fichier après
  chaque session où il a changé. Règles :
  - **aucune donnée personnelle** : ni acquéreurs, ni coordonnées privées,
    ni RIB, ni secrets. Désigner les personnes par leur rôle (« conducteur
    de travaux lot 03 ») et les sociétés par leur raison sociale ;
  - n'y consigner que des faits sourcés (n° de CR, d'OS, date) ; la mémoire
    ne remplace pas les pièces du marché ni les documents de `chantiers/`,
    qui font foi ;
  - vérifier le contenu (`git diff chantiers/memoire.jsonl`) avant chaque
    commit.
- `rea` (déclaré dans `.mcp.json`, `rea-agents` 7.1.0, projet
  morluto/rea, MIT) : REA, « Reverse Engineer Anything ». 285 outils
  d'analyse d'exécutables natifs (PE, ELF, Mach-O), d'applications
  JavaScript/Electron, .NET et Android, de firmwares, de sites web et de
  captures réseau. Usages MOE envisageables : comprendre le format d'export
  d'un logiciel métier, inspecter un fichier de données inconnu, étudier le
  fonctionnement d'un portail web. Règles :
  - n'analyser que des logiciels ou fichiers dont on détient les droits ou
    l'autorisation ; la décompilation est encadrée par le Code de la
    propriété intellectuelle (interopérabilité) [À VÉRIFIER : article
    L122-6-1 CPI] et par les licences des éditeurs ;
  - jamais de contournement de licence, de protection ou d'authentification
    (exclu aussi par le projet REA, voir son `DISCLAIMER.md`) ;
  - certains outils exécutent du code (débogueurs gdb/rizin, Frida, adb
    install) : relire chaque action avant de l'accepter ;
  - l'analyse approfondie d'exécutables natifs demande Hopper, Ghidra ou IDA,
    non installés en session cloud. Paquet d'environ 230 Mo téléchargé au
    premier lancement de chaque session cloud.
- `ruflo` (déclaré dans `.mcp.json`, `ruflo` 3.88.0, projet ruvnet/ruflo,
  ex-Claude Flow, MIT) : orchestration multi-agents (essaims, files de
  tâches, mémoire vectorielle, hooks d'apprentissage). Environ 400 outils
  `mcp__ruflo__*`, orientés développement logiciel ; sans usage direct pour
  les pièces de chantier. Règles :
  - installation complète (`ruflo init --full --all-agents`) : serveur MCP
    nommé `claude-flow` (outils `mcp__claude-flow__*`), 89 agents, 40 skills
    et 21 groupes de commandes ajoutés dans `.claude/`, scripts dans
    `.claude/helpers/`, hooks Ruflo (avant/après outils, session, sous-agents)
    ajoutés à ceux du projet dans `.claude/settings.json`, barre d'état,
    plugins `ruflo-*` (marketplace GitHub ruvnet/ruflo, cloné au premier
    démarrage). Voir l'annexe en fin de fichier ;
  - ne pas relancer `ruflo init --force` : il remplace `CLAUDE.md`,
    `.mcp.json` et `.claude/settings.json` (fusion manuelle à refaire) ;
  - ses données locales (`.claude-flow/`, `.swarm/`, `.hive-mind/`) ne sont
    pas versionnées ; n'y mettre aucune donnée personnelle ;
  - téléchargé par `npx` au premier lancement de chaque session cloud.

Playwright pour Python (`playwright==1.63.0` dans `requirements.txt`,
version alignée sur le Chromium préinstallé du cloud) : captures et PDF de
pages web depuis `scripts/`. En cloud, ne pas lancer `playwright install` ;
en local, lancer une fois `python -m playwright install chromium`.

## Sous-agents du projet

Sélection de 12 sous-agents issus d'Agency Agents (msitarzewski/agency-agents,
MIT ; licence dans `.claude/skills/_licences/agency-agents-LICENSE`), copiés
tels quels dans `.claude/agents/` : `Civil Engineer`, `Project Shepherd`,
`Meeting Notes Specialist`, `Studio Operations`, `Document Generator`,
`Legal Document Review`, `Operations Manager`, `Language Translator`,
`Chief of Staff`, `Supply Chain Strategist`, `ESG & Sustainability Officer`,
`Workflow Architect`. Rédigés en anglais et sans cadre français : leurs
productions restent soumises aux règles de ce fichier (français, CCAG/NF P
03-001, DTU, `[À VÉRIFIER]`).

S'y ajoutent les 72 sous-agents d'ECC, Everything Claude Code
(affaan-m/everything-claude-code, commit `4adeee6`, MIT ; licence dans
`.claude/skills/_licences/ecc-LICENSE`), copiés tels quels dans
`.claude/agents/` (noms en minuscules : `planner`, `code-reviewer`,
`python-reviewer`, `security-reviewer`, `doc-updater`, `docs-lookup`,
`tdd-guide`, `refactor-cleaner`, `silent-failure-hunter`, `chief-of-staff`,
`marketing-agent`, `seo-specialist`, etc.). Orientés développement logiciel :
utiles surtout pour `scripts/`. Mêmes règles de langue et de cadre que
ci-dessus pour toute production destinée au chantier.

Les 99 commandes slash d'ECC (même commit, même licence) sont copiées telles
quelles dans `.claude/commands/` (`/plan`, `/python-review`, `/security-scan`,
`/update-docs`, `/refactor-clean`, etc.). Environ 40 d'entre elles appellent
des scripts ou skills ECC non installés ici (`scripts/*.js`,
`${CLAUDE_PLUGIN_ROOT}`) et échoueront sans le plugin ECC complet
(`/auto-update`, `/instinct-*`, `/sessions`, `/epic-*`, `/skill-health`…).
`/code-review` d'ECC remplace la commande intégrée du même nom.

Les 328 skills d'ECC (même commit, même licence) sont copiés tels quels dans
`.claude/skills/` (un dossier par skill, avec leurs scripts Python/shell
éventuels, exécutés uniquement à l'appel du skill). Orientés développement
logiciel pour la plupart. 13 portent le même nom qu'une commande ECC
(`ecc-guide`, `plan-canvas`, `security-scan`, `orch-*`, etc.) : ce sont des
paires prévues par ECC. Certains dépendent d'outils ou de services externes
non installés ici. Les skills du projet listés plus haut restent prioritaires
pour le travail de maîtrise d'œuvre.

Hooks ECC : sélection volontairement réduite à 3 contrôles avant chaque
commande Bash, via `.claude/ecc/scripts/hooks/pre-bash-dispatcher.js`
(32 fichiers du moteur ECC, même commit, même licence) déclaré dans
`.claude/settings.json` (`PreToolUse`, matcher `Bash`) :
- `block-no-verify` : bloque `git commit --no-verify` ;
- `git-push-reminder` : rappel de relecture avant `git push` (non bloquant) ;
- `commit-quality` : avant `git commit`, bloque si un secret apparent est
  détecté dans les fichiers indexés (ou si eslint/pylint, s'ils sont
  installés, échouent) ; avertit si le message ne suit pas le format
  Conventional Commits (simple avertissement, messages en français conservés).
Les autres hooks ECC (gateguard, tmux, suivi de session, coûts, etc.) sont
volontairement désactivés. Pour tout désactiver : supprimer l'entrée
`PreToolUse` de `.claude/settings.json`.

## Annexe : configuration Ruflo (générée par `ruflo init --full`)

Texte ci-dessous écrit par `ruflo init` (ruflo 3.88.0), conservé en anglais.
**En cas de conflit, les règles des sections précédentes priment** : langue
française, organisation des fichiers (`chantiers/`, `modeles/`, `scripts/`,
pas de `/src`), messages de commit, cadre CCAG / NF P 03-001, `[À VÉRIFIER]`.

### Rules

- Do what has been asked; nothing more, nothing less
- NEVER create files unless absolutely necessary — prefer editing existing files
- NEVER create documentation files unless explicitly requested
- NEVER save working files or tests to root — use `/src`, `/tests`, `/docs`, `/config`, `/scripts`
- ALWAYS read a file before editing it
- NEVER commit secrets, credentials, or .env files
- NEVER add a `Co-Authored-By` trailer to user commits unless this project's `.claude/settings.json` has `attribution.commit` set (#2078). The Claude Code Bash tool may suggest one in its default commit-message template — ignore it. `Co-Authored-By` is semantic authorship attribution under git/GitHub convention; the tool is the facilitator, not a co-author.
- Keep files under 500 lines
- Validate input at system boundaries

### Ruflo Capability Brain & Implementation Loop

Ruflo is the coordination ledger and policy decision point. Claude Code is the
executor: after a Ruflo coordination call, continue implementing the task.

When it is registered, call
`guidance_brain({ mode: "recommend", task: "..." })` before complex Ruflo
work. Use its live registry instead of guessing tool names. Treat
`registered`, `configured`, `reachable`, `healthy`, and `authorized`
as separate facts. If the brain is unavailable, continue with the compatible
`guidance_recommend` tool, CLI discovery, and repository instructions.

Follow the returned loop:

1. Recall memory and ADR constraints.
2. Inspect source, runtime, dependencies, policy, and health.
3. Route to the smallest capable topology, agents, skills, and tools.
4. Plan acceptance criteria, safety envelope, ownership, and validation.
5. Execute in isolated scopes; the coding agent performs the work.
6. Test focused, regression, and failure paths.
7. Validate types, security, policy, compatibility, and artifacts.
8. Benchmark a source-bound candidate against a source-bound baseline.
9. Optimize measured bottlenecks without weakening safety.
10. Bind claims and evidence to exact source/build receipts.
11. Reconcile concurrent handoffs and disclose limitations.
12. Publish only through a separately authorized release gate.

#### Concurrency and authority

- Never allow two writers in one worktree; give each writing agent an isolated
  worktree and explicit file ownership.
- Read-only research may run concurrently and report findings to the owner.
- Only the integration owner edits shared manifests and lockfiles or reconciles
  overlapping changes.
- A child may drop capabilities but cannot add tools, network, secrets, spend,
  concurrency, namespaces, or delegation depth.
- A lease or claim coordinates ownership; it does not authorize a side effect.
- Darwin, Flywheel, MetaHarness, memory, and neural systems may propose or
  evaluate candidates but cannot self-promote or expand their SafetyEnvelope.
- Bind tests, benchmarks, policy decisions, and release evidence to an exact
  commit or immutable dirty-worktree snapshot.

### Agent Comms (SendMessage-First Coordination)

Named agents coordinate via `SendMessage`, not polling or shared state.

```
Lead (you) ←→ architect ←→ developer ←→ tester ←→ reviewer
              (named agents message each other directly)
```

#### Spawning a Coordinated Team

```javascript
// ALL agents in ONE message, each knows WHO to message next
Agent({ prompt: "Research the codebase. SendMessage findings to 'architect'.",
  subagent_type: "researcher", name: "researcher", run_in_background: true })
Agent({ prompt: "Wait for 'researcher'. Design solution. SendMessage to 'coder'.",
  subagent_type: "system-architect", name: "architect", run_in_background: true })
Agent({ prompt: "Wait for 'architect'. Implement it. SendMessage to 'tester'.",
  subagent_type: "coder", name: "coder", run_in_background: true })
Agent({ prompt: "Wait for 'coder'. Write tests. SendMessage results to 'reviewer'.",
  subagent_type: "tester", name: "tester", run_in_background: true })
Agent({ prompt: "Wait for 'tester'. Review code quality and security.",
  subagent_type: "reviewer", name: "reviewer", run_in_background: true })

// Kick off the pipeline
SendMessage({ to: "researcher", summary: "Start", message: "[task context]" })
```

#### Patterns

| Pattern | Flow | Use When |
|---------|------|----------|
| **Pipeline** | A → B → C → D | Sequential dependencies (feature dev) |
| **Fan-out** | Lead → A, B, C → Lead | Independent parallel work (research) |
| **Supervisor** | Lead ↔ workers | Ongoing coordination (complex refactor) |

#### Rules

- ALWAYS name agents — `name: "role"` makes them addressable
- ALWAYS include comms instructions in prompts — who to message, what to send
- Spawn ALL agents in ONE message with `run_in_background: true`
- After spawning, continue independent local work; wait only when a dependency
  genuinely blocks progress
- Do not poll repeatedly — agents message back or complete automatically
- Give every writing agent an isolated worktree and a non-overlapping file scope

### Swarm & Routing

#### Config
- **Topology**: hierarchical-mesh (anti-drift)
- **Max Agents**: 15
- **Memory**: hybrid
- **HNSW**: Enabled
- **Neural**: Enabled

```bash
npx @claude-flow/cli@3.88.0 swarm init --topology hierarchical --max-agents 8 --strategy specialized
```

#### Agent Routing

| Task | Agents | Topology |
|------|--------|----------|
| Bug Fix | researcher, coder, tester | hierarchical |
| Feature | architect, coder, tester, reviewer | hierarchical |
| Refactor | architect, coder, reviewer | hierarchical |
| Performance | perf-engineer, coder | hierarchical |
| Security | security-architect, auditor | hierarchical |

#### When to Swarm
- **YES**: 3+ files, new features, cross-module refactoring, API changes, security, performance
- **NO**: single file edits, 1-2 line fixes, docs updates, config changes, questions

#### 3-Tier Model Routing

| Tier | Handler | Use Cases |
|------|---------|-----------|
| 1 | Agent Booster (WASM) | Simple transforms — skip LLM, use Edit directly |
| 2 | Haiku | Simple tasks, low complexity |
| 3 | Sonnet/Opus | Architecture, security, complex reasoning |

### Memory & Learning

#### Before Any Task
```bash
npx @claude-flow/cli@3.88.0 memory search --query "[task keywords]" --namespace patterns
npx @claude-flow/cli@3.88.0 hooks route --task "[task description]"
```
Write only the `--task` value in English: `hooks route` and `hooks model-route` match English keywords. This does not change the language you reply in: answer the user in their language.

#### After Success
```bash
npx @claude-flow/cli@3.88.0 memory store --namespace patterns --key "[name]" --value "[what worked]"
npx @claude-flow/cli@3.88.0 hooks post-task --task-id "[id]" --success true --store-results true
```

#### MCP Tools (use `ToolSearch("keyword")` to discover)

| Category | Key Tools |
|----------|-----------|
| **Memory** | `memory_store`, `memory_search`, `memory_search_unified` |
| **Bridge** | `memory_import_claude`, `memory_bridge_status` |
| **Swarm** | `swarm_init`, `swarm_status`, `swarm_health` |
| **Agents** | `agent_spawn`, `agent_list`, `agent_status` |
| **Hooks** | `hooks_route`, `hooks_post-task`, `hooks_worker-dispatch` |
| **Security** | `aidefence_scan`, `aidefence_is_safe`, `aidefence_has_pii` |
| **Hive-Mind** | `hive-mind_init`, `hive-mind_consensus`, `hive-mind_spawn` |

#### Background Workers

| Worker | When |
|--------|------|
| `audit` | After security changes |
| `optimize` | After performance work |
| `testgaps` | After adding features |
| `map` | Every 5+ file changes |
| `document` | After API changes |

```bash
npx @claude-flow/cli@3.88.0 hooks worker dispatch --trigger audit
```

### Agents

**Core**: `coder`, `reviewer`, `tester`, `planner`, `researcher`
**Architecture**: `system-architect`, `backend-dev`, `mobile-dev`
**Security**: `security-architect`, `security-auditor`
**Performance**: `performance-engineer`, `perf-analyzer`
**Coordination**: `hierarchical-coordinator`, `mesh-coordinator`, `adaptive-coordinator`
**GitHub**: `pr-manager`, `code-review-swarm`, `issue-tracker`, `release-manager`

Any string works as a custom agent type.

### Build & Test

- ALWAYS run tests after code changes
- ALWAYS verify build succeeds before committing

```bash
npm run build && npm test
```

### CLI Quick Reference

```bash
npx @claude-flow/cli@3.88.0 init --wizard           # Setup
npx @claude-flow/cli@3.88.0 swarm init --v3-mode     # Start swarm
npx @claude-flow/cli@3.88.0 memory search --query "" # Vector search
npx @claude-flow/cli@3.88.0 hooks route --task ""    # Route to agent
npx @claude-flow/cli@3.88.0 doctor --fix             # Diagnostics
npx @claude-flow/cli@3.88.0 security scan            # Security scan
npx @claude-flow/cli@3.88.0 performance benchmark    # Benchmarks
```

26 commands, 140+ subcommands. Use `--help` on any command for details.

### Phone (RuFlo / Orca app)

The RuFlo phone app and the Orca phone app can pair with this computer over LAN or Tailscale, end-to-end encrypted. It is opt-in: nothing is installed until you run setup.

```bash
npx @claude-flow/cli@3.88.0 phone setup                  # install the phone host (opt-in)
npx @claude-flow/cli@3.88.0 phone daemon start [--full]  # run the host in the background
npx @claude-flow/cli@3.88.0 phone pair [--full]          # pair a phone
npx @claude-flow/cli@3.88.0 phone devices                # list phones; phone revoke <deviceId> removes one
```

- The MCP tools `phone_status`, `phone_setup`, `phone_daemon`, `phone_pair`, `phone_devices` and `phone_revoke` do the same and can pair phones, including with full access when the daemon runs with `--full`.
- Pairing codes, QR codes and pairing links are credentials: never echo, log or paste them. `phone_pair` shows the QR in a window or a file, never in its output.
- Full access means the phone can run any command on this computer as you. Revoke phones you no longer use.

### Setup

```bash
claude mcp add claude-flow -- npx -y ruflo@3.88.0 mcp start
npx ruflo@3.88.0 doctor --fix
```

> The background `daemon` is optional. It runs interval workers that each spawn
> a headless `claude` session, so it consumes tokens continuously. Start it only
> if you want those sweeps: `npx ruflo@3.88.0 daemon start` (self-stops after 12h
> by default; `--ttl 0` to disable, `daemon status --all` to audit running daemons).

**Agent tool** handles execution (agents, files, code, git). **MCP tools** handle coordination (swarm, memory, hooks). **CLI** is the same via Bash.
