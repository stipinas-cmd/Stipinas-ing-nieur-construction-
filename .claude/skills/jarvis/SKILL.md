---
name: jarvis
description: |
  Routeur de demandes pour ce dépôt de maîtrise d'œuvre. Prend une demande en
  langage courant (« /jarvis fais le CR de la réunion du 12/12 ») et la confie
  au skill le plus adapté parmi ceux de la session et du dépôt : compte rendu de
  chantier, OS, situation de travaux, réserves, DOE, courrier, DTU, thermique,
  recherche web, scripts Python, rédaction. Une ligne annonce le choix, puis le
  skill est exécuté. À utiliser quand l'utilisateur tape « /jarvis ... » ou
  demande quelque chose sans préciser quel outil employer.
argument-hint: "<ce que vous voulez faire>"
allowed-tools:
  - Skill
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
  - Agent
  - AskUserQuestion
---

# Jarvis : routeur de skills du dépôt

Adapté de claude-jarvis (UpayanGhosh/claude-jarvis, commit `b67203f`, MIT ;
note de licence dans `.claude/skills/_licences/claude-jarvis-LICENSE`).
Différences avec l'original : aucune installation de logiciel, aucune mise à
jour automatique, aucun fichier de configuration ; recherche des skills dans
la session et dans `.claude/skills/` du dépôt ; ton neutre, sans moquerie.

La demande de l'utilisateur est dans `$ARGUMENTS`. Déroulé :

1. Lire le contexte (étape 1).
2. Chercher une correspondance dans la table rapide (étape 2).
3. Sinon, chercher parmi tous les skills disponibles (étape 3).
4. Annoncer le choix en une ligne (étape 4).
5. Exécuter le skill (étape 5).

Règles permanentes :
- Ne jamais installer de paquet, de plugin ni de skill. Si le skill adapté
  n'existe pas, le dire et proposer `find-skills`, sans l'exécuter d'office.
- Ne jamais se rappeler soi-même (`jarvis`).
- Les règles de `CLAUDE.md` s'appliquent au résultat : français, CCAG 2021 ou
  NF P 03-001 selon le marché, montants `12 345,67 € HT`, dates `JJ/MM/AAAA`,
  `[À VÉRIFIER]` pour toute référence non vérifiée, rien d'inventé.
- Si `$ARGUMENTS` est vide, demander en une phrase ce qu'il faut faire.

---

## Étape 1 : contexte

```bash
git branch --show-current 2>/dev/null || echo "pas de git"
ls chantiers 2>/dev/null || echo "pas de dossier chantiers/"
```

Si la demande vise une opération, repérer son dossier
`chantiers/<operation>/` (`cr/`, `os/`, `situations/`, `reserves/`, `doe/`,
`courriers/`) et les derniers documents utiles (par exemple le dernier CR pour
reconduire les observations). Si plusieurs opérations sont possibles et que la
demande ne permet pas de trancher, poser une seule question.

---

## Étape 2 : table rapide

Choisir la première ligne qui correspond. Un skill n'est utilisable que s'il
figure dans la liste des skills de la session (rappels système) ou s'il existe
dans `.claude/skills/<nom>/SKILL.md`. Les skills marqués (plugin) viennent des
plugins de l'utilisateur et peuvent manquer : dans ce cas, passer à la ligne
suivante ou à l'étape 3.

### Niveau 1 : documents de chantier (prioritaires)

| Signaux dans la demande | Skill | Repli si absent |
|---|---|---|
| « compte rendu », « CR », « réunion de chantier », notes de visite | `promotech-cr-chantier` (plugin), puis `3dmanager-cr-chantier` (plugin) | rédiger selon le tableau « Documents types » de `CLAUDE.md` |
| observations à reconduire, suivi des observations | `promotech-suivi-observations` (plugin) | idem |
| « ordre de service », « OS » | `promotech-ordre-de-service` (plugin) | idem |
| « situation de travaux », acompte, décompte mensuel | `situation-travaux` (plugin) | idem, avec `scripts/` si un calcul existe |
| « réception », « PV », « réserves » | `promotech-pv-reserves` (plugin) | idem |
| levée de réserves, suivi des levées | `moex-suivi-levees-reserves` (plugin) | idem |
| « DOE », pièces à fournir, relances DOE | `moex-doe-livraison` (plugin) | idem |
| « courrier », « mise en demeure », lettre à une entreprise | `promotech-courrier-moe` (plugin) | idem |
| sous-traitance, « DC4 », agrément de sous-traitant | `moex-dc4-sous-traitance` (plugin) | idem |
| « DIUO », dossier d'intervention ultérieure | `dossier-intervention` (plugin) | idem |

### Niveau 2 : technique et VISA

| Signaux | Skill |
|---|---|
| « DTU », conformité d'une mise en œuvre, VISA technique | `verification-dtu-bework` (plugin) |
| thermique, « U de paroi », « Glaser », pont thermique, « RE2020 », RT existant | `thermique-batiment-fr` |
| essais béton, éprouvettes, résistance | `bework-essais-beton` (plugin) |
| réservations, réseaux, synthèse | `bework-reservations-reseaux` (plugin) |
| structure, descente de charges, dimensionnement | `ingenieur-structure-construction` (plugin), sinon sous-agent `Civil Engineer` |
| maquette IFC | `ifc` (plugin) |

### Niveau 3 : consultation et marchés

| Signaux | Skill |
|---|---|
| analyser un DCE | `promotech-analyse-dce` (plugin) |
| pièces du DCE à produire | `moex-pieces-dce` (plugin) |
| comparer des offres, rapport d'analyse des offres | `promotech-comparatif-offres` (plugin) |
| conformité d'une offre | `promotech-conformite-offre` (plugin) |
| mémoire technique : rédiger / contrôler | `bework-memoire-technique-ao` / `controle-memoire-technique-btp` (plugins) |
| économie, estimation, métré | `economie-construction` (plugin) |

### Niveau 4 : recherche et lecture

| Signaux | Skill |
|---|---|
| lire un PDF, DOCX ou XLSX local | `firecrawl-parse` |
| lire une page web précise (URL donnée) | `firecrawl-scrape` |
| chercher sur le web (texte officiel, CCAG, avis technique, fiche produit) | `firecrawl-search` |
| recherche approfondie, plusieurs sources | `deep-research` |

Toute source trouvée et citée dans un écrit contractuel reste `[À VÉRIFIER]`.

### Niveau 5 : rédaction

| Signaux | Skill |
|---|---|
| « relis », « allège », « enlève le jargon », style IA | `stop-slop` (garder les formulations juridiques des OS, PV et mises en demeure) |
| corriger un texte existant | `copy-editing` |
| texte commercial, site, plaquette | `product-marketing` en premier, puis `copywriting` |
| référencement du site | `seo-audit` |

### Niveau 6 : scripts Python (`scripts/`)

| Signaux | Skill ou commande |
|---|---|
| écrire ou modifier un script | `python-patterns` |
| tests | `python-testing` ou `tdd-workflow` |
| relire un script | commande `/python-review` (fichier `.claude/commands/python-review.md`) |
| sécurité, secrets | `security-review` |
| vérifier que c'est terminé | `verification-loop` |

### Niveau 7 : outillage

| Signaux | Skill |
|---|---|
| trouver un skill qui n'existe pas encore | `find-skills` (proposer, ne rien installer sans accord) |
| créer ou modifier un skill | `skill-creator` |
| commit, branche, push | `git-workflow` |

Règles de choix :
- Un document de chantier (niveau 1) l'emporte sur la rédaction (niveau 5) :
  « rédige le CR » va au niveau 1.
- Une demande qui combine plusieurs besoins (« lis ce PDF puis fais l'OS ») :
  enchaîner les skills dans l'ordre, en annonçant chacun.

---

## Étape 3 : recherche dans tous les skills (si l'étape 2 ne donne rien)

1. Parcourir la liste des skills de la session (rappels système) et choisir
   celui dont la description correspond le mieux à la demande.
2. Si besoin, lister les skills du dépôt :

```bash
for f in .claude/skills/*/SKILL.md; do
  n=$(basename "$(dirname "$f")")
  d=$(awk '/^---/{c++; next} c==1 && /^description:/{sub(/^description:[ \t]*[|>]?[ \t]*/,""); if(length())print; f=1; next} c==1 && f && /^[ \t]/{print; next} c==1 && f{exit}' "$f" | tr '\n' ' ' | sed 's/  */ /g' | cut -c1-160)
  echo "$n | $d"
done | grep -i -E "<mots-clés de la demande>" | head -40
```

Remplacer `<mots-clés de la demande>` par deux à quatre mots de la demande,
en français et en anglais (la plupart des skills ECC sont décrits en anglais).

3. Si rien ne convient : le dire en une ligne, puis traiter la demande
   directement en appliquant `CLAUDE.md`. Proposer `find-skills` seulement si
   un skill public pourrait vraiment servir.

---

## Étape 4 : annonce

Écrire une seule ligne, puis exécuter sans attendre :

```
→ <skill> : <raison en huit mots au plus>
```

Variantes :
- trouvé à l'étape 3 : `→ <skill> (trouvé) : <raison>`
- aucun skill : `→ traitement direct : aucun skill adapté`
- enchaînement : `→ firecrawl-parse puis promotech-ordre-de-service : <raison>`

---

## Étape 5 : exécution

- Skill de la session : l'appeler avec l'outil `Skill`, en passant la demande
  d'origine (et le dossier d'opération repéré à l'étape 1) en arguments.
- Skill du dépôt absent de la session : lire `.claude/skills/<nom>/SKILL.md`
  en entier et suivre ses instructions comme si l'utilisateur l'avait appelé.
- Commande slash : lire `.claude/commands/<nom>.md` et suivre ses instructions.
- Sous-agent (`Civil Engineer`, etc.) : le lancer avec l'outil `Agent` en lui
  rappelant les règles de `CLAUDE.md`.

Si le skill choisi échoue ou manque au moment de l'appel, essayer la ligne
suivante de la table ou le repli indiqué, et le signaler en une ligne.
