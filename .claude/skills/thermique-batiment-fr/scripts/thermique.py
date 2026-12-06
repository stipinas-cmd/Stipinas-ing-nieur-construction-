#!/usr/bin/env python3
"""Calcul du U d'une paroi (NF EN ISO 6946) et contrôle de condensation
simplifié par la méthode de Glaser (NF EN ISO 13788, régime permanent).

Usage : python3 thermique.py paroi.json [--png profil.png]

Les couches sont données de l'intérieur vers l'extérieur.
Limites : une seule condition climatique (pas de bilan mensuel), parois
homogènes, ni ponts thermiques intégrés ni transferts capillaires.
"""
import argparse
import json
import math
import sys

# Résistances superficielles conventionnelles NF EN ISO 6946 (m².K/W)
RSI = {"horizontal": 0.13, "ascendant": 0.10, "descendant": 0.17}
RSE = 0.04


def p_sat(theta):
    """Pression de vapeur saturante (Pa), formules NF EN ISO 13788."""
    if theta >= 0:
        return 610.5 * math.exp(17.269 * theta / (237.3 + theta))
    return 610.5 * math.exp(21.875 * theta / (265.5 + theta))


def charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def calculer(paroi):
    flux = paroi.get("flux", "horizontal")
    if flux not in RSI:
        sys.exit(f"flux inconnu : {flux} (horizontal | ascendant | descendant)")
    rsi = paroi.get("Rsi", RSI[flux])
    rse = paroi.get("Rse", RSE)

    couches = []
    for c in paroi["couches"]:
        if "R" in c:
            r = float(c["R"])
        elif "e" in c and "lambda" in c:
            r = c["e"] / c["lambda"]
        else:
            sys.exit(f"Couche « {c.get('nom')} » : fournir R, ou e et lambda")
        if "sd" in c:
            sd = float(c["sd"])
        elif "mu" in c and "e" in c:
            sd = c["mu"] * c["e"]
        else:
            sd = None
        couches.append({"nom": c.get("nom", "?"), "e": c.get("e"), "R": r, "sd": sd})

    r_tot = rsi + sum(c["R"] for c in couches) + rse
    u = 1 / r_tot
    res = {"nom": paroi.get("nom", ""), "flux": flux, "Rsi": rsi, "Rse": rse,
           "couches": couches, "R_T": r_tot, "U": u}

    cond = paroi.get("conditions")
    if not cond:
        return res
    ti, te = cond["theta_i"], cond["theta_e"]
    phi_i, phi_e = cond["phi_i"], cond["phi_e"]

    # Températures aux interfaces : air int., surface int., ..., surface ext., air ext.
    q = (ti - te) / r_tot
    temps = [ti, ti - q * rsi]
    for c in couches:
        temps.append(temps[-1] - q * c["R"])
    temps.append(te)
    res["theta_si"] = temps[1]
    res["f_Rsi"] = (temps[1] - te) / (ti - te) if ti != te else None

    if any(c["sd"] is None for c in couches):
        res["glaser"] = "non calculé : mu ou sd manquant pour au moins une couche"
        return res

    # Pression de vapeur linéaire en sd (on néglige la résistance des couches d'air)
    pi, pe = phi_i * p_sat(ti), phi_e * p_sat(te)
    sd_tot = sum(c["sd"] for c in couches)
    interfaces = []
    sd_cum = 0.0
    noms = ["surface intérieure"] + [f"après {c['nom']}" for c in couches]
    for k, nom in enumerate(noms):
        if k > 0:
            sd_cum += couches[k - 1]["sd"]
        p = pi - (pi - pe) * (sd_cum / sd_tot if sd_tot else 0)
        th = temps[k + 1]
        ps = p_sat(th)
        interfaces.append({"position": nom, "sd_cumule": sd_cum, "theta": th,
                           "p": p, "p_sat": ps, "condensation": p > ps})
    res["glaser"] = {"p_i": pi, "p_e": pe, "sd_total": sd_tot,
                     "interfaces": interfaces,
                     "risque": any(i["condensation"] for i in interfaces)}
    res["temperatures"] = temps
    return res


def afficher(res):
    print(f"Paroi : {res['nom']}  (flux {res['flux']})")
    print(f"{'Couche':<32}{'e (m)':>8}{'R (m²K/W)':>12}{'sd (m)':>9}")
    print(f"{'Rsi':<32}{'':>8}{res['Rsi']:>12.3f}")
    for c in res["couches"]:
        e = f"{c['e']:.3f}" if c["e"] is not None else "-"
        sd = f"{c['sd']:.2f}" if c["sd"] is not None else "-"
        print(f"{c['nom']:<32}{e:>8}{c['R']:>12.3f}{sd:>9}")
    print(f"{'Rse':<32}{'':>8}{res['Rse']:>12.3f}")
    print(f"\nR_T = {res['R_T']:.2f} m²·K/W    U = {res['U']:.3f} W/(m²·K)")
    if "theta_si" in res:
        print(f"Température de surface intérieure θsi = {res['theta_si']:.1f} °C"
              f"   f_Rsi = {res['f_Rsi']:.3f}")
    g = res.get("glaser")
    if isinstance(g, str):
        print(f"\nGlaser : {g}")
    elif g:
        print(f"\nGlaser (régime permanent) : p_i = {g['p_i']:.0f} Pa, "
              f"p_e = {g['p_e']:.0f} Pa, sd total = {g['sd_total']:.2f} m")
        print(f"{'Interface':<34}{'θ (°C)':>8}{'p (Pa)':>9}{'psat (Pa)':>11}")
        for i in g["interfaces"]:
            flag = "  <-- CONDENSATION" if i["condensation"] else ""
            print(f"{i['position']:<34}{i['theta']:>8.1f}{i['p']:>9.0f}"
                  f"{i['p_sat']:>11.0f}{flag}")
        print("\nRésultat : " + ("RISQUE de condensation dans la paroi."
                                  if g["risque"] else
                                  "pas de condensation pour cette condition."))
        print("Limite : contrôle sur une seule condition ; la NF EN ISO 13788 "
              "exige un bilan mensuel pour conclure.")


def tracer(res, chemin):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    g = res["glaser"]
    x = [i["sd_cumule"] for i in g["interfaces"]]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.5))
    # Profil de température en fonction de l'épaisseur thermique (R cumulée)
    rc = [0, res["Rsi"]]
    for c in res["couches"]:
        rc.append(rc[-1] + c["R"])
    rc.append(res["R_T"])
    a1.plot(rc, res["temperatures"], "o-", color="#c0392b")
    a1.set_xlabel("Résistance cumulée (m²·K/W)")
    a1.set_ylabel("Température (°C)")
    a1.set_title("Profil de température")
    a1.grid(alpha=.3)
    a2.plot(x, [i["p"] for i in g["interfaces"]], "o-", label="p (vapeur)")
    a2.plot(x, [i["p_sat"] for i in g["interfaces"]], "s--", label="p_sat")
    for i in g["interfaces"]:
        if i["condensation"]:
            a2.axvline(i["sd_cumule"], color="red", alpha=.3)
    a2.set_xlabel("sd cumulé depuis l'intérieur (m)")
    a2.set_ylabel("Pression (Pa)")
    a2.set_title("Diagramme de Glaser")
    a2.legend()
    a2.grid(alpha=.3)
    fig.suptitle(f"{res['nom']} — U = {res['U']:.3f} W/(m²·K)")
    fig.tight_layout()
    fig.savefig(chemin, dpi=150)
    print(f"\nDiagramme enregistré : {chemin}")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paroi", help="fichier JSON de description de la paroi")
    ap.add_argument("--png", help="enregistrer le profil et le diagramme de Glaser")
    ap.add_argument("--json", action="store_true", help="sortie JSON brute")
    a = ap.parse_args()
    res = calculer(charger(a.paroi))
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        afficher(res)
    if a.png:
        if isinstance(res.get("glaser"), dict):
            tracer(res, a.png)
        else:
            print("Diagramme non tracé : conditions ou mu/sd manquants.")


if __name__ == "__main__":
    main()
