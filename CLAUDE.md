# CLAUDE.md

Ce fichier guide Claude Code lorsqu'il travaille dans ce dépôt.

## Contexte du projet

Dépôt de travail d'un ingénieur en construction (BTP) : notes techniques,
calculs, documents de chantier, scripts d'automatisation et modèles de documents.

## Langue et conventions

- Répondre et rédiger en **français**.
- Unités SI (m, kN, MPa, kN/m²…), séparateur décimal virgule dans les documents
  livrés, point dans le code.
- Citer les références normatives quand elles s'appliquent (Eurocodes, DTU,
  NF, CCAG Travaux) et signaler toute hypothèse de calcul.
- Ne jamais inventer une référence normative ou une valeur de résistance :
  indiquer clairement ce qui reste à vérifier.

## Organisation suggérée

- `docs/`     : notes, CR de chantier, courriers, mémoires techniques
- `calculs/`  : notes de calcul et feuilles de dimensionnement
- `scripts/`  : outils d'automatisation (Python de préférence)
- `modeles/`  : gabarits de documents réutilisables

## Git

- Messages de commit courts et en français.
- Ne pas committer de données personnelles de clients ni de fichiers secrets.
