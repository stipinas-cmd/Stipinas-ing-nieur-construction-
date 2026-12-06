---
name: thermique-batiment-fr
description: Thermique et hygrothermie des bâtiments selon le cadre français. À utiliser pour calculer ou vérifier un coefficient U de paroi (règles Th-U, NF EN ISO 6946), analyser un pont thermique, évaluer un risque de condensation (méthode de Glaser, NF EN ISO 13788), contrôler une étude ou une attestation RE2020 (Bbio, Cep, Cep,nr, Ic, DH) ou RT existant, relire un plan de détail d'enveloppe en mission VISA, ou préparer les points de contrôle thermique et perméabilité à l'air sur chantier (DTU 45.x, 20.1, 31.2, 41.2…). Déclencheurs : « thermique », « isolation », « U de paroi », « pont thermique », « point de rosée », « condensation », « pare-vapeur », « RE2020 », « RT existant », « étanchéité à l'air », « test d'infiltrométrie ».
---

# Thermique des bâtiments (France)

Skill destiné à un ingénieur de **maîtrise d'œuvre**. Il aide à vérifier, expliquer
et documenter — il **ne remplace pas** l'étude thermique réglementaire faite par un
bureau d'études fluides/thermique avec un logiciel sous avis technique.

## Règles absolues

1. **Ne jamais inventer** une valeur de λ, de μ/sd, de seuil réglementaire, de Ψ
   ou un article de texte. Toute donnée non fournie ou non vérifiée est notée
   `[À VÉRIFIER]` avec la source attendue (fiche fabricant / ACERMI, règles Th-U,
   arrêté, Avis Technique).
2. Séparer visiblement : **données d'entrée vérifiées**, **hypothèses**,
   **résultats**, **points à vérifier**.
3. Indiquer pour chaque résultat la **méthode** et ses **limites**
   (ex. Glaser = régime permanent, sans transfert capillaire ni stockage).
4. Ne jamais attester de la conformité réglementaire : formuler « au vu des
   éléments fournis, … » et renvoyer au BET thermique / au contrôleur.
5. Les seuils RE2020 dépendent de la typologie, de la zone climatique, de
   l'altitude, de la surface et de l'échéance (2022 / 2025 / 2028 / 2031) :
   **ne jamais donner un seuil chiffré sans l'avoir lu dans l'arrêté**
   (voir `references/reglementation.md`).

## Choisir la démarche

| Demande | Démarche |
|---|---|
| U d'une paroi, épaisseur d'isolant | `references/calcul-paroi.md` + script `scripts/thermique.py` |
| Point de rosée, pare-vapeur, condensation | `references/calcul-paroi.md` (§ Glaser) + script |
| Pont thermique, liaisons | `references/calcul-paroi.md` (§ Ponts thermiques) |
| Contrôle d'une étude / attestation RE2020 ou RT existant | `references/reglementation.md` |
| VISA de plans de détail, suivi de chantier, réception | `references/controle-moe.md` |

## Script de calcul

```bash
python3 .claude/skills/thermique-batiment-fr/scripts/thermique.py paroi.json [--png profil.png]
```

Entrée JSON (exemple complet : `exemples/mur-ite.json`) :

```json
{
  "nom": "Mur béton + ITE PSE",
  "flux": "horizontal",
  "conditions": {"theta_i": 20, "phi_i": 0.5, "theta_e": -5, "phi_e": 0.9},
  "couches": [
    {"nom": "Enduit plâtre", "e": 0.013, "lambda": 0.25, "mu": 10},
    {"nom": "Béton", "e": 0.18, "lambda": 2.0, "mu": 80}
  ]
}
```

Les couches sont listées **de l'intérieur vers l'extérieur**. Une couche peut
donner `"sd"` (m) au lieu de `"mu"` (membranes). Pour une lame d'air ou un
composant déjà caractérisé, donner `"R"` (m²·K/W) au lieu de `e`/`lambda`.

Le script fournit : résistances par couche, R total, **U = 1/R_T**, profil de
température, pression de vapeur et pression de saturation à chaque interface,
diagnostic de condensation (Glaser, régime permanent) et, en option, le
diagramme PNG. Il **ne calcule pas** les ponts thermiques intégrés (fixations,
ossature) : les signaler et appliquer les corrections Th-U si nécessaire.

## Format de restitution

1. Objet et paroi étudiée (référence plan / détail)
2. Données d'entrée (tableau couches : e, λ, μ ou sd, **source**)
3. Hypothèses (conditions intérieures/extérieures, Rsi/Rse)
4. Résultats (R, U, Glaser) — avec diagramme si pertinent
5. Analyse et recommandations
6. Points `[À VÉRIFIER]` et limites de la méthode
