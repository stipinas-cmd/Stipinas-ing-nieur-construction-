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
Le même hook installe les CLI `firecrawl` et `freelm` (voir plus bas).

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
  ex-claude-flow, MIT) : orchestration d'agents en essaims, mémoire
  vectorielle (AgentDB), routage multi-fournisseurs, outils de tests, de
  documentation et de sécurité (400 outils exposés, testé le 15/12/2026).
  Installé en **serveur MCP seul** : ne pas
  lancer `npx ruflo init`, qui écrirait agents et hooks dans `.claude/` et
  entrerait en conflit avec les hooks ECC. Utile surtout pour `scripts/`.
  Règles :
  - sa mémoire vectorielle obéit aux mêmes règles que `memory` : aucune
    donnée personnelle, faits sourcés seulement ; `memoire.jsonl` reste la
    mémoire de référence ;
  - **ne pas utiliser la fédération** (`federation_*`) ni l'envoi de tâches
    à des machines tierces : aucune pièce de marché ne doit sortir ;
  - n'activer d'autres fournisseurs LLM (GPT, Gemini…) que sur demande
    explicite ; aucune clé API dans le dépôt ;
  - performances annoncées par l'éditeur non vérifiées. Paquet téléchargé au
    premier lancement de chaque session cloud.
- `free-llm-api` (déclaré dans `.mcp.json`, `free-llm-api-hub-mcp` 0.2.1,
  projet pacocartones/free-llm-api-hub, MIT) : catalogue vérifié des offres
  gratuites d'API LLM (fournisseurs, quotas, date de vérification,
  configuration d'un client compatible OpenAI). 6 outils en lecture seule
  (`search_providers`, `get_provider`, `is_free`, `get_provider_status`,
  `openai_client_config`, `dataset_info`) ; seul accès réseau : lecture du
  catalogue public sur `freellmapihub.com`, aucune clé requise. Règles :
  - il **consulte** un catalogue mais n'appelle aucun LLM ; les offres
    gratuites qu'il recense réutilisent souvent les données envoyées : ne
    jamais y faire transiter de pièce de marché, de donnée personnelle ou de
    document de `chantiers/` ;
  - quotas et conditions évoluent : vérifier sur le site du fournisseur
    avant tout usage (`[À VÉRIFIER]`) ; aucune clé API dans le dépôt.

CLI `freelm` 0.7.2 (shihabshahrier/freelm, MIT ; installée par le hook de
session, version figée) : client et point d'accès local compatible OpenAI
qui appelle réellement des LLM gratuits (Gemini, Groq, OpenRouter,
Cloudflare…) avec bascule automatique. Commandes : `freelm chat "…"`,
`freelm doctor` (contrôle des clés), `freelm models`, `freelm serve`
(`http://127.0.0.1:4000/v1`). Sans clé, il passe par des points d'accès
publics (Kilo Gateway, OVHcloud) qui **peuvent enregistrer les prompts**.
Règles :
- **aucune pièce de marché, donnée personnelle ou document de `chantiers/`**
  ne doit lui être envoyé : réservé aux essais et au développement de
  `scripts/` sur des textes anodins ;
- clés (`GEMINI_API_KEY`, `GROQ_API_KEY`…) uniquement en variables
  d'environnement de la session, jamais dans le dépôt ni dans `.mcp.json` ;
- ne pas lancer `freelm claude` ni `freelm codex`, qui font tourner Claude
  Code ou Codex sur ces modèles gratuits ;
- ne pas exposer `freelm serve` hors de `127.0.0.1` ; `--persist` écrit
  dans `~/.cache/freelm/` (hors dépôt).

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
