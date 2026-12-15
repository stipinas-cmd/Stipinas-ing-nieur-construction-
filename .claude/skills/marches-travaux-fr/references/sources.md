# Sources juridiques : où chercher, comment ranger

## Bases disponibles

| Besoin | Source | Accès en session |
|---|---|---|
| Pièces du marché (AE, CCAP, CCTP, DPGF, avenants, OS) | `chantiers/<operation>/marche/` | Fichiers du dépôt (à fournir par l'utilisateur) |
| CCAG Travaux, Code de la commande publique, Code civil | `references/` (racine du dépôt), puis Légifrance | Légifrance : lecture web (Firecrawl, Playwright) ; API PISTE si une clé est configurée |
| NF P 03-001, NF DTU | Exemplaire AFNOR de l'utilisateur | Non versionné (licence AFNOR) |
| Jurisprudence judiciaire (Cass., CA) | Connecteur Pourvoi | `rechercher_jurisprudence`, `lire_decision`, `trouver_decision` |
| Jurisprudence administrative (CE, CAA, TA) | Légifrance (JADE), ArianeWeb | Lecture web seulement ; pas de connecteur dédié |
| Faits du chantier déjà établis | `chantiers/memoire.jsonl` (serveur `memory`) | Ne fait pas foi : renvoyer à la pièce source |

`firecrawl_gov_search` couvre le droit des États-Unis : ne pas l'utiliser
pour le droit français.

## Convention pour `references/` (racine du dépôt)

```
references/
  ccag-travaux-2021/
    README.md          # arrêté d'approbation, date JO, date d'application, URL
    preambule.md
    art-01.md          # un fichier par article, numéro sur deux chiffres
    arrete/art-<n>.md  # articles du texte d'approbation
  code-commande-publique/
    <article>.md
```

En-tête de chaque fichier d'article :

```
---
texte: CCAG Travaux 2021
article: "<n>"
titre: "<titre de l'article>"
version: "<version consolidée / date de modification>"
en_vigueur_depuis: JJ/MM/AAAA
source: <URL Légifrance>
consulte_le: JJ/MM/AAAA
---
<texte exact de l'article>
```

Les fichiers sont générés par `scripts/import_legi.py` à partir de la base
DILA LEGI (outil Alexandria `firecrawl-france-legislation`), sans retouche
du texte ; voir le README de chaque dossier pour la mise à jour.

Ne verser dans `references/` que des textes officiels librement
réutilisables. Les normes AFNOR peuvent faire l'objet de fiches de synthèse
rédigées par l'utilisateur, renvoyant à l'article, sans reproduction.
