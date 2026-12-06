# Calcul de paroi : U, ponts thermiques, condensation

## 1. Coefficient de transmission U (NF EN ISO 6946, règles Th-U)

- Résistance d'une couche homogène : `R = e / λ` (e en m, λ en W/(m·K))
- Résistance totale : `R_T = Rsi + Σ R_couches + Rse`
- `U = 1 / R_T` en W/(m²·K)

Résistances superficielles conventionnelles (NF EN ISO 6946) :

| Sens du flux | Rsi (m²·K/W) | Rse (m²·K/W) |
|---|---|---|
| Horizontal (murs) | 0,13 | 0,04 |
| Ascendant (toitures, plafonds) | 0,10 | 0,04 |
| Descendant (planchers bas) | 0,17 | 0,04 |

Points d'attention :
- **λ** : utiliser la valeur **utile / certifiée** (certificat ACERMI, DoP,
  Avis Technique) ou les valeurs tabulées des règles Th-U (fascicule Matériaux).
  Jamais une valeur « de mémoire ».
- **Lame d'air** : la résistance dépend de son épaisseur, de sa ventilation et du
  sens du flux (NF EN ISO 6946). Une lame **fortement ventilée** est ignorée ainsi
  que tout ce qui est à l'extérieur, avec Rse pris égal à Rsi.
- **Parois hétérogènes** (ossature bois/métal, chevrons) : méthode des limites
  haute/basse de NF EN ISO 6946, ou valeur de l'Avis Technique.
- **Fixations traversantes** (chevilles d'ITE, attaches de bardage) : correction
  ΔU selon Th-U / Avis Technique du système.
- **Paroi en contact avec le sol ou un local non chauffé** : coefficient b
  ou méthode NF EN ISO 13370 — ne pas appliquer Rse directement.
- **Fenêtres** : Uw issu du fabricant (NF EN ISO 10077) ; ne pas recalculer.

## 2. Ponts thermiques

- Linéiques **Ψ** (W/(m·K)) : liaisons plancher/façade, refends, menuiseries,
  acrotères, balcons. Ponctuels **χ** (W/K).
- Sources acceptables : règles Th-U (fascicule Ponts thermiques), catalogues
  validés, Avis Techniques (rupteurs), calcul numérique NF EN ISO 10211.
- Déperdition globale d'une paroi : `H = Σ U·A + Σ Ψ·L + Σ χ`
- En **VISA**, vérifier sur les détails : continuité de l'isolant, rupteurs
  prévus à l'étude thermique réellement dessinés, retours d'isolant en tableaux,
  traitement des acrotères et des balcons.
- Risque de moisissure au droit d'un pont thermique : facteur de température
  `f_Rsi = (θ_si − θ_e) / (θ_i − θ_e)` à comparer à la valeur requise calculée
  selon NF EN ISO 13788 pour les conditions du local.

## 3. Condensation dans la paroi — méthode de Glaser (NF EN ISO 13788)

Principe (régime permanent) :
1. Profil de température à travers la paroi (chute proportionnelle aux R).
2. Pression de saturation `p_sat(θ)` à chaque interface.
3. Pression de vapeur réelle : chute **linéaire en fonction de sd = μ·e**
   entre `p_i = φ_i · p_sat(θ_i)` et `p_e = φ_e · p_sat(θ_e)`.
4. Si la courbe de p dépasse p_sat → **risque de condensation** à cette interface.

Formules de p_sat (Pa) de NF EN ISO 13788 :
- θ ≥ 0 °C : `p_sat = 610,5 · exp(17,269·θ / (237,3 + θ))`
- θ < 0 °C : `p_sat = 610,5 · exp(21,875·θ / (265,5 + θ))`

Le script fait un **contrôle simplifié** sur une condition. La norme demande un
calcul **mensuel** (accumulation / évaporation sur l'année, construction de la
courbe tangente aux zones de condensation). Pour une conclusion engageante :
calcul mensuel complet ou simulation dynamique (NF EN 15026, type WUFI) par le BET.

Limites de Glaser : pas de transfert capillaire, pas d'inertie hygrique, pas de
pluie battante ni de rayonnement — prudence sur parois anciennes perspirantes,
bois, terre crue, enduits chaux, isolation par l'intérieur de murs anciens.

Règle pratique : en climat de chauffage, la couche la plus **fermée à la vapeur**
(sd élevé) doit être **côté chaud** ; la paroi doit être de plus en plus ouverte
vers l'extérieur. Vérifier les règles du DTU ou de l'Avis Technique concerné
(ex. DTU 31.2 ossature bois, DTU 45.10 combles, CPT/AT des systèmes d'ITI).
