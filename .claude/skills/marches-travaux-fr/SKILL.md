---
name: marches-travaux-fr
description: Méthode de recherche et de citation juridique pour les marchés de travaux en France (maîtrise d'œuvre, missions DET, OPC, AOR, VISA). À utiliser AVANT de citer un article du CCAG Travaux, de la norme NF P 03-001, du Code de la commande publique, du Code civil ou une décision de justice, et pour toute question contractuelle de chantier : ordre de service, travaux supplémentaires ou modificatifs, délais et prolongation, pénalités de retard, intempéries, réception et réserves, garantie de parfait achèvement, retenue de garantie, situations et décompte, résiliation, mise en demeure, réclamation, sous-traitance. Déclencheurs : « CCAG », « NF P 03-001 », « CCAP », « article », « fondement contractuel », « pénalités », « réception », « réserves », « mise en demeure », « décompte », « réclamation », « jurisprudence ».
---

# Marchés de travaux (France) : méthode juridique

Skill destiné à un ingénieur de **maîtrise d'œuvre**. Il fixe l'ordre dans
lequel les sources sont consultées et la forme des citations. Il ne remplace
pas l'avis d'un juriste ou d'un avocat : pour un contentieux, une résiliation
ou une réclamation à fort enjeu, le signaler.

## Règles absolues

1. **Ne jamais citer de mémoire.** Un article, un délai, un taux de pénalité,
   un montant ou une décision n'est cité que s'il a été lu dans une source de
   l'étape correspondante ci-dessous. Sinon : `[À VÉRIFIER : <source attendue>]`.
2. **Suivre les quatre étapes dans l'ordre.** Ne pas sauter à la jurisprudence
   ou au CCAG avant d'avoir établi le cadre applicable et lu le CCAP.
3. **Le contrat prime le modèle.** Le CCAG et la NF P 03-001 ne s'appliquent
   que si le marché y renvoie, et seulement dans la mesure où le CCAP (ou le
   cahier des clauses particulières) n'y déroge pas.
4. **Dater chaque source** : version du texte, date de la décision, date de
   consultation pour une source en ligne.
5. **Séparer visiblement** : faits établis (avec la pièce qui les prouve),
   textes applicables, analyse, points à vérifier.

## Étape 1 : établir le cadre applicable

Répondre aux questions suivantes, en citant la pièce qui donne la réponse
(acte d'engagement, CCAP, contrat, lettre de commande) :

| Question | Où chercher | Conséquence |
|---|---|---|
| Le maître d'ouvrage est-il un acheteur public (État, collectivité, établissement public, bailleur social soumis au Code de la commande publique…) ? | Acte d'engagement, avis de marché, en-tête du CCAP | Oui : marché public, Code de la commande publique ; juge administratif en cas de litige [À VÉRIFIER selon la nature du contrat] |
| Le marché renvoie-t-il au CCAG Travaux ? Lequel ? | Article « pièces constitutives » du CCAP | Noter l'édition exacte. Le CCAG applicable dépend de la date de lancement de la consultation (arrêté du 30/03/2021, art. 3 : voir `references/ccag-travaux-2021/README.md`) |
| Marché privé : le contrat renvoie-t-il à la NF P 03-001 ? Quelle version ? | Contrat, CCAP / CCP du marché privé | Sans renvoi, la norme ne s'applique pas ; le Code civil et le contrat seuls s'appliquent |
| Le maître d'ouvrage privé est-il un particulier ? | Contrat | Règles protectrices du consommateur et contrats spéciaux possibles (CCMI, VEFA…) : signaler et ne pas traiter sans vérification |
| Quel est l'ordre de priorité des pièces ? | Article dédié du CCAP ou de l'acte d'engagement | À appliquer en cas de contradiction entre pièces |

Résultat attendu, en tête de toute analyse :

```
Cadre applicable
- Nature du marché : public / privé
- Document général de référence : CCAG Travaux <édition> / NF P 03-001 <version> / aucun
- Fondement : <pièce>, <article> (ex. CCAP art. 2 « Pièces contractuelles »)
- Ordre de priorité des pièces : <reprise de l'article>
```

Si le marché n'est pas disponible dans `chantiers/<operation>/`, **s'arrêter
et le demander**. Ne pas présumer le cadre.

## Étape 2 : lire le CCAP (ou le cahier des clauses particulières)

1. Chercher la **liste des dérogations** au document général. En marché
   public, le CCAG Travaux 2021 impose que les dérogations figurent au CCAP,
   en précisant les articles auxquels elles dérogent, et que le dernier
   article du CCAP en donne la liste récapitulative (CCAG Travaux 2021,
   art. 1.2). Une dérogation non récapitulée peut être contestée : le
   signaler, sans trancher.
2. Lire la clause du CCAP qui traite le sujet (pénalités, délais, intempéries,
   réception, retenue de garantie, avance, révision des prix…). Les valeurs
   chiffrées (taux, plafonds, délais, seuils d'intempéries) viennent de là en
   priorité.
3. Vérifier les pièces modificatives : avenants, OS notifiés, décisions de
   poursuivre. Ils modifient le contrat à leur date.
4. Noter ce qui est **silencieux** dans le CCAP : c'est là que le document
   général (étape 3) s'applique.

## Étape 3 : lire le texte de référence

Ordre de recherche :

1. `references/` à la racine du dépôt (textes officiels versionnés, un fichier
   par article, avec métadonnées). Voir `references/sources.md` de ce skill
   pour la convention. Disponible : `references/ccag-travaux-2021/`
   (version consolidée ; lire son README pour la version applicable à un
   marché donné et les articles modifiés depuis 2021).
2. Légifrance, pour les textes officiels (CCAG, Code de la commande publique,
   Code civil), en relevant la version en vigueur à la **date pertinente**
   (date de lancement de la consultation pour le CCAG ; date des faits pour la
   loi).
3. NF P 03-001 et DTU : normes AFNOR sous licence. Ne les citer que d'après
   l'exemplaire fourni par l'utilisateur ; ne pas les reproduire au-delà d'une
   courte citation ; ne pas les committer.

Citer le texte **exact** de l'alinéa utilisé, entre guillemets, et ne pas le
paraphraser comme s'il s'agissait du texte.

## Étape 4 : la jurisprudence

À consulter seulement quand le texte et le contrat laissent une question
d'interprétation. Voir `references/sources.md` pour les bases disponibles.

- Litige de **marché public** : juridictions administratives (Conseil d'État,
  cours administratives d'appel, tribunaux administratifs). Le connecteur
  Pourvoi ne les couvre pas : rechercher sur Légifrance (base JADE) ou
  ArianeWeb, ou noter `[À VÉRIFIER : jurisprudence administrative]`.
- Litige de **marché privé** et responsabilité des constructeurs devant le juge
  judiciaire : Cour de cassation et cours d'appel, via le connecteur Pourvoi
  (`rechercher_jurisprudence`, puis `lire_decision`).
- Ne citer qu'une décision **effectivement lue** dans l'outil, avec sa
  référence complète et son lien. Préciser sa portée : arrêt publié ou non,
  arrêt d'espèce, solution constante ou isolée.
- Une décision ne remplace pas le contrat : la présenter comme éclairage.

## Forme des citations

| Source | Forme |
|---|---|
| Pièce du marché | `CCAP du marché n° <réf>, art. <n> « <titre> »` |
| Avenant / OS | `Avenant n° <n> du JJ/MM/AAAA` ; `OS n° <n> du JJ/MM/AAAA, notifié le JJ/MM/AAAA` |
| CCAG | `CCAG Travaux <édition> (arrêté du JJ/MM/AAAA), art. <n>.<n>` |
| Norme | `NF P 03-001 (<mois année>), art. <n>` ; `NF DTU <n> P1-1 (<mois année>), § <n>` |
| Code | `C. comm. publ., art. L. <n>` / `R. <n>` ; `C. civ., art. <n>` |
| Décision administrative | `CE, <formation>, JJ/MM/AAAA, n° <n>` ; `CAA <ville>, JJ/MM/AAAA, n° <n>` |
| Décision judiciaire | `Cass. civ. 3e, JJ/MM/AAAA, n° <pourvoi>` ; `CA <ville>, JJ/MM/AAAA, RG n° <n>` |
| Élément non vérifié | `[À VÉRIFIER : <ce qui manque> – <source attendue>]` |

Règles :

- Toujours le **numéro d'article** et l'**édition / version** ; jamais « selon
  le CCAG » sans article.
- Citation littérale entre guillemets « … », coupure signalée par « […] ».
- En bas d'une note ou d'un courrier : liste des sources consultées, avec date
  de consultation pour les sources en ligne.
- Dans les écrits contractuels (OS, mise en demeure, PV), garder le fondement
  dans le corps du texte : « Conformément à l'article <n> du CCAP du marché
  n° <réf>, … ».

## Gabarit de restitution

```
Objet : <question posée>

1. Cadre applicable          (étape 1, avec pièces)
2. Stipulations du marché    (étape 2 : CCAP, avenants, OS ; dérogations)
3. Texte de référence        (étape 3 : citation exacte, version)
4. Jurisprudence             (étape 4, si utile ; sinon « non recherchée »)
5. Analyse                   (application aux faits établis)
6. Points à vérifier         (liste des [À VÉRIFIER])
7. Sources consultées        (avec dates)
```

## Limites

- Les textes changent : une version lue dans `references/` peut être
  dépassée ; vérifier sa date de mise à jour avant de l'opposer à une
  entreprise.
- Délais de procédure (réclamation, mémoire en réclamation, recours) : leur
  dépassement peut être irrémédiable. Toujours les signaler en tête, avec
  `[À VÉRIFIER]` tant qu'ils ne sont pas lus dans le texte applicable.
