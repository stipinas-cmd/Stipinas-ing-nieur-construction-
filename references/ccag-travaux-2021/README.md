# CCAG Travaux 2021

Cahier des clauses administratives générales des marchés publics de travaux,
annexé à l'**arrêté du 30 mars 2021** portant approbation du cahier des
clauses administratives générales des marchés publics de travaux
(NOR : ECOM2106871A, JORF n° 0078 du 01/04/2021).

- Texte consolidé sur Légifrance : https://www.legifrance.gouv.fr/loda/id/LEGITEXT000043315621
- Texte initial au JORF : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043310421
- Source des fichiers : DILA, base LEGI, archive `Freemium_legi_global_20261108-140000.tar.gz`
  du 08/11/2026 (Licence Ouverte / Open Licence v2.0, Etalab-2.0), lue le 15/12/2026.
- Dernière modification du texte connue dans cette archive : 01/07/2024.

Seule la version publiée sur Légifrance fait foi. Ces fichiers servent à
retrouver et citer le texte exact ; avant de l'opposer à une entreprise,
vérifier la version sur Légifrance.

## Quelle version pour quel marché

Ces fichiers reproduisent la **version consolidée en vigueur au 08/11/2026**.
Ce n'est pas forcément la version applicable à un marché donné.

1. **Le CCAG ne s'applique qu'aux marchés qui s'y réfèrent** (arrêté, art. 1 ;
   CCAG, art. 1.1). Vérifier le renvoi dans le CCAP.
2. **Date de la consultation.** L'article 3 de l'arrêté fixe le régime
   transitoire (texte exact dans [`arrete/art-3.md`](arrete/art-3.md)) :
   - consultation engagée ou avis envoyé à la publication **avant le
     01/04/2021** : CCAG Travaux dans sa rédaction antérieure (2009) ;
   - **du 01/04/2021 au 30/09/2021** : réputés faire référence à la
     rédaction antérieure, **sauf** référence expresse à l'arrêté de 2021 ;
   - **à compter du 01/10/2021** : CCAG Travaux 2021.
3. **Articles modifiés depuis 2021.** Les articles marqués ⚠ dans le sommaire
   ont une version en vigueur postérieure au 01/04/2021 (2, 3, 5, 10, 12, 18,
   20, 50). Pour un marché dont la consultation est antérieure à la date de
   cette version, la rédaction applicable peut être l'ancienne : la lire dans
   l'historique de l'article sur Légifrance (« Versions »). Les arrêtés
   modificatifs et leurs dispositions transitoires ne sont pas repris ici
   [À VÉRIFIER sur Légifrance].
4. **Dérogations.** Le CCAP doit préciser les articles du CCAG auxquels il
   déroge, et son dernier article en donne la liste récapitulative
   (CCAG, art. 1.2, [`art-01.md`](art-01.md)).

## Contenu du dossier

- `preambule.md` : préambule de l'annexe (champ du CCAG, choix du CCAG,
  marchés globaux).
- `art-01.md` à `art-55.md` : un fichier par article du CCAG.
- `arrete/` : articles en vigueur de l'arrêté d'approbation (1, 3, 4, 5).
  L'article 2 ne figure pas dans la base consolidée en vigueur
  [À VÉRIFIER : son objet et son statut sur Légifrance].

Chaque fichier porte en en-tête : article, titre, date d'entrée en vigueur
de la version, identifiant LEGI, lien Légifrance, ELI, archive DILA et date
de consultation. Le texte, y compris les encadrés « Commentaires », est
recopié sans retouche ; la numérotation interne (19.2.3, etc.) est celle du
CCAG.

Citation : `CCAG Travaux 2021 (arrêté du 30/03/2021), art. 19.2.3`
(voir le skill `marches-travaux-fr`).

## Mise à jour

1. Récupérer les articles en vigueur avec l'outil Alexandria
   `firecrawl-france-legislation` / `articles/list`,
   `textId: JORFTEXT000043310421`, `maxChars: 200000`, toutes les pages
   (61 enregistrements au 08/11/2026).
2. Régénérer :
   `python scripts/import_legi.py page1.json page2.json page3.json --dest references/ccag-travaux-2021 --texte "CCAG Travaux 2021"`
3. Relire `git diff references/` : tout changement de texte signale une
   modification du CCAG ; mettre à jour ce README (dates, articles ⚠).

## Sommaire

**Chapitre 1ER : Généralités**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [1](art-01.md) | Champ d'application | 01/04/2021 |
| [2](art-02.md) | Définitions | 01/01/2023 ⚠ |
| [3](art-03.md) | Obligations générales des parties | 08/10/2021 ⚠ |
| [4](art-04.md) | Pièces contractuelles | 01/04/2021 |
| [5](art-05.md) | Confidentialité-Protection des données personnelles-Mesures de sécurité | 08/10/2021 ⚠ |
| [6](art-06.md) | Protection de la main-d'œuvre et conditions de travail | 01/04/2021 |
| [7](art-07.md) | Protection de l'environnement, sécurité et santé | 01/04/2021 |
| [8](art-08.md) | Assurances | 01/04/2021 |

**Chapitre 2 : Prix et règlement**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [9](art-09.md) | Contenu et caractère des prix | 01/04/2021 |
| [10](art-10.md) | Rémunération du titulaire et des sous-traitants | 01/01/2023 ⚠ |
| [11](art-11.md) | Constatations et constats contradictoires | 01/04/2021 |
| [12](art-12.md) | Modalités de règlement des comptes | 08/10/2021 ⚠ |
| [13](art-13.md) | Modalités de fixation des prix des prestations supplémentaires ou modificatives | 01/04/2021 |
| [14](art-14.md) | Augmentation du montant des travaux | 01/04/2021 |
| [15](art-15.md) | Diminution du montant des travaux | 01/04/2021 |
| [16](art-16.md) | Changement dans l'importance des diverses natures d'ouvrage | 01/04/2021 |
| [17](art-17.md) | Pertes et avaries | 01/04/2021 |

**Chapitre 3 : Délais**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [18](art-18.md) | Fixation et prolongation des délais | 01/01/2023 ⚠ |
| [19](art-19.md) | Pénalités, primes et retenues | 01/04/2021 |

**Chapitre 4 : Réalisation des ouvrages**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [20](art-20.md) | Développement durable | 01/07/2024 ⚠ |
| [21](art-21.md) | Provenance des matériaux et produits | 01/04/2021 |
| [22](art-22.md) | Lieux d'extraction ou d'emprunt des matériaux | 01/04/2021 |
| [23](art-23.md) | Qualité des matériaux et produits. - Application des normes | 01/04/2021 |
| [24](art-24.md) | Vérification qualitative des matériaux et produits - Essais et épreuves | 01/04/2021 |
| [25](art-25.md) | Vérification quantitative des matériaux et produits | 01/04/2021 |
| [26](art-26.md) | Prise en charge, manutention et conservation par le titulaire des matériaux et produits fournis par le maître d'ouvrage dans le cadre du marché | 01/04/2021 |
| [27](art-27.md) | Plan d'implantation des ouvrages et piquetages | 01/04/2021 |
| [28](art-28.md) | Préparation des travaux | 01/04/2021 |
| [29](art-29.md) | Etudes d'exécution | 01/04/2021 |
| [30](art-30.md) | Modifications apportées aux stipulations contractuelles | 01/04/2021 |
| [31](art-31.md) | Installation, organisation, sécurité et hygiène du chantier | 01/04/2021 |
| [32](art-32.md) | Engins explosifs de guerre ou matériaux dangereux | 01/04/2021 |
| [33](art-33.md) | Matériaux, objets et vestiges trouvés sur le chantier | 01/04/2021 |
| [34](art-34.md) | Dégradations causées aux voies publiques | 01/04/2021 |
| [35](art-35.md) | Dommages divers causés par la conduite des travaux ou les modalités de leur exécution | 01/04/2021 |
| [36](art-36.md) | Gestion des déchets de chantier | 01/04/2021 |
| [37](art-37.md) | Enlèvement du matériel et des matériaux sans emploi | 01/04/2021 |
| [38](art-38.md) | Essais et contrôle des ouvrages | 01/04/2021 |
| [39](art-39.md) | Vices de construction | 01/04/2021 |
| [40](art-40.md) | Documents fournis après exécution | 01/04/2021 |

**Chapitre 5 : Réception et garanties**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [41](art-41.md) | Réception | 01/04/2021 |
| [42](art-42.md) | Réceptions partielles | 01/04/2021 |
| [43](art-43.md) | Mise à disposition de certains ouvrages ou parties d'ouvrages | 01/04/2021 |
| [44](art-44.md) | Garanties contractuelles | 01/04/2021 |

**Chapitre 6 : Propriété intellectuelle**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [45](art-45.md) | Définition des résultats | 01/04/2021 |
| [46](art-46.md) | Régime général des connaissances antérieures et des connaissances antérieures standards | 01/04/2021 |
| [47](art-47.md) | Stipulations spécifiques aux connaissances antérieures et connaissances antérieures standards | 01/04/2021 |
| [48](art-48.md) | Régime des résultats | 01/04/2021 |

**Chapitre 7 : Résiliation du marché - Interruption des travaux**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [49](art-49.md) | Principes généraux | 01/04/2021 |
| [50](art-50.md) | Cas de résiliation du marché | 01/01/2023 ⚠ |
| [51](art-51.md) | Opérations de liquidation | 01/04/2021 |
| [52](art-52.md) | Mesures coercitives | 01/04/2021 |
| [53](art-53.md) | Ajournement et interruption des travaux | 01/04/2021 |
| [54](art-54.md) | Clause de réexamen | 01/04/2021 |

**Chapitre 8 : DIFFÉRENDS**

| Art. | Titre | Version en vigueur depuis |
|---|---|---|
| [55](art-55.md) | Règlement des différends entre les parties | 01/04/2021 |
