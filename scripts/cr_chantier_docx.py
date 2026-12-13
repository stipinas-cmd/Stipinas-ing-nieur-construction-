"""Génère un compte rendu de réunion de chantier au format Word (.docx).

Le contenu du CR est lu dans un fichier JSON (voir l'exemple
``scripts/exemples/cr_exemple.json``). Toute rubrique absente ou vide est
remplacée par la mention ``[À VÉRIFIER]``, affichée en rouge et en gras.

Usage :
    python scripts/cr_chantier_docx.py donnees.json
    python scripts/cr_chantier_docx.py donnees.json -o chantiers/op/cr/CR03.docx

Dépendance : python-docx (voir requirements.txt).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AV = "[À VÉRIFIER]"
ROUGE = RGBColor(0xB0, 0x00, 0x00)
BLEU = RGBColor(0x1F, 0x3A, 0x5F)
POLICE = "Arial"
DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")

LARGEURS_OBS = [1.6, 7.0, 3.0, 3.4, 2.0]
ENTETES_OBS = ["N°", "Observation", "Entreprise", "Échéance", "Statut"]


# --------------------------------------------------------------------------
# Outils de mise en forme
# --------------------------------------------------------------------------
def val(donnee) -> str:
    """Retourne la valeur en texte, ou [À VÉRIFIER] si elle est vide."""
    if donnee is None:
        return AV
    texte = str(donnee).strip()
    return texte if texte else AV


def ombrer(cellule, couleur: str = "D9E2F3") -> None:
    tcpr = cellule._tc.get_or_add_tcPr()  # pylint: disable=protected-access
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), couleur)
    tcpr.append(shd)


def ecrire(paragraphe, texte: str, gras: bool = False, italique: bool = False,
           taille: float | None = None) -> None:
    """Écrit le texte en passant chaque mention [À VÉRIFIER] en rouge gras."""
    morceaux = texte.split(AV)
    for i, morceau in enumerate(morceaux):
        runs = []
        if morceau:
            runs.append(paragraphe.add_run(morceau))
            runs[-1].bold = gras
        if i < len(morceaux) - 1:
            runs.append(paragraphe.add_run(AV))
            runs[-1].bold = True
            runs[-1].font.color.rgb = ROUGE
        for run in runs:
            run.italic = italique
            if taille:
                run.font.size = Pt(taille)


def tableau(doc, entetes: list[str], lignes: list[list[str]],
            largeurs: list[float]) -> None:
    table = doc.add_table(rows=1, cols=len(entetes))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for cellule, entete in zip(table.rows[0].cells, entetes):
        cellule.text = ""
        ecrire(cellule.paragraphs[0], entete, gras=True)
        ombrer(cellule)
    for ligne in lignes:
        for cellule, valeur in zip(table.add_row().cells, ligne):
            cellule.text = ""
            ecrire(cellule.paragraphs[0], valeur)
    for colonne, largeur in zip(table.columns, largeurs):
        colonne.width = Cm(largeur)
    for rangee in table.rows:
        for cellule, largeur in zip(rangee.cells, largeurs):
            cellule.width = Cm(largeur)
    doc.add_paragraph()


def titre(doc, texte: str, niveau: int = 1) -> None:
    entete = doc.add_heading(texte, level=niveau)
    for run in entete.runs:
        run.font.color.rgb = BLEU


def puces(doc, elements: list[str], vide: str) -> None:
    if not elements:
        ecrire(doc.add_paragraph(), vide)
        return
    for element in elements:
        ecrire(doc.add_paragraph(style="List Bullet"), val(element))


def preparer_document(entete_texte: str, mention: str | None):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2)
    section.top_margin = section.bottom_margin = Cm(1.8)

    normal = doc.styles["Normal"]
    normal.font.name = POLICE
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), POLICE)
    normal.font.size = Pt(10)
    for nom in ("Heading 1", "Heading 2"):
        style = doc.styles[nom]
        style.font.name = POLICE
        for attribut in ("w:asciiTheme", "w:hAnsiTheme"):
            style.element.rPr.rFonts.attrib.pop(qn(attribut), None)

    haut = section.header.paragraphs[0]
    haut.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    ecrire(haut, entete_texte, taille=8)

    bas = section.footer.paragraphs[0]
    bas.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if mention:
        run = bas.add_run(mention)
        run.font.size = Pt(8)
        run.font.color.rgb = ROUGE
    return doc


# --------------------------------------------------------------------------
# Rubriques du CR
# --------------------------------------------------------------------------
def lignes_observations(observations: list[dict]) -> list[list[str]]:
    return [[val(o.get("numero")), val(o.get("texte")), val(o.get("entreprise")),
             val(o.get("echeance")), val(o.get("statut"))] for o in observations]


def par_lot(observations: list[dict]) -> dict[str, list[dict]]:
    """Regroupe les observations par lot, triés par libellé (« 01 – ... »
    avant « 02 – ... ») ; les observations sans lot viennent en dernier."""
    groupes: dict[str, list[dict]] = {}
    for obs in observations:
        groupes.setdefault(val(obs.get("lot")), []).append(obs)
    return dict(sorted(groupes.items(), key=lambda kv: (kv[0] == AV, kv[0])))


def generer(donnees: dict, sortie: Path) -> Path:
    numero = val(donnees.get("numero"))
    if numero != AV and numero.isdigit():
        numero = numero.zfill(2)
    date = val(donnees.get("date"))
    operation = val(donnees.get("operation"))
    mention = donnees.get("mention_test")

    doc = preparer_document(
        f"{operation} – CR de chantier n° {numero} du {date}", mention)

    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run(f"COMPTE RENDU DE RÉUNION DE CHANTIER N° {numero}")
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = BLEU
    if mention:
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run(mention)
        run.bold = True
        run.font.color.rgb = ROUGE

    tableau(doc, ["Rubrique", "Valeur"], [
        ["Opération", operation],
        ["Marché / références", val(donnees.get("references_marche"))],
        ["CR n°", numero],
        ["Date de la réunion", date],
        ["Rédacteur", val(donnees.get("redacteur"))],
        ["Météo", val(donnees.get("meteo"))],
    ], [5, 12])

    titre(doc, "1. Présents, absents, diffusion")
    participants = donnees.get("participants") or []
    if participants:
        tableau(doc, ["Lot / rôle", "Entreprise / organisme", "Présence", "Diffusion"],
                [[val(p.get("role")), val(p.get("entreprise")), val(p.get("presence")),
                  val(p.get("diffusion"))] for p in participants], [4.5, 4.5, 4, 4])
    else:
        ecrire(doc.add_paragraph(), f"Liste des participants : {AV}")

    titre(doc, "2. Avancement général")
    puces(doc, donnees.get("avancement") or [], f"Avancement : {AV}")

    titre(doc, "3. Observations par corps d'état")
    observations = donnees.get("observations") or []
    if observations:
        doc.add_paragraph("Numérotation continue : CR.observation "
                          "(01.02 = CR n° 01, observation n° 2).")
        for lot, groupe in par_lot(observations).items():
            titre(doc, f"Lot {lot}" if lot != AV else f"Lot {AV}", 2)
            tableau(doc, ENTETES_OBS, lignes_observations(groupe), LARGEURS_OBS)
    else:
        doc.add_paragraph("Aucune observation nouvelle.")

    titre(doc, "4. Points en attente (CR précédents)")
    en_attente = donnees.get("points_en_attente") or []
    if en_attente:
        tableau(doc, ENTETES_OBS, lignes_observations(en_attente), LARGEURS_OBS)
    elif numero in ("01", "1"):
        doc.add_paragraph("Sans objet : premier compte rendu.")
    else:
        doc.add_paragraph("Aucun point en attente.")

    titre(doc, "5. Décisions et demandes")
    puces(doc, donnees.get("decisions") or [], "Aucune décision.")

    titre(doc, "6. Actions")
    actions = donnees.get("actions") or []
    if actions:
        tableau(doc, ["Qui", "Quoi", "Quand"],
                [[val(a.get("qui")), val(a.get("quoi")), val(a.get("quand"))]
                 for a in actions], [4, 9, 4])
    else:
        doc.add_paragraph("Aucune action.")

    titre(doc, "7. Prochaine réunion")
    prochaine = donnees.get("prochaine_reunion") or {}
    para = doc.add_paragraph()
    ecrire(para, val(prochaine.get("date")), gras=True)
    ecrire(para, f", heure : {val(prochaine.get('heure'))}, "
                 f"lieu : {val(prochaine.get('lieu'))}.")
    if prochaine.get("ordre_du_jour"):
        ecrire(doc.add_paragraph(), f"Ordre du jour pressenti : {prochaine['ordre_du_jour']}")

    if donnees.get("mention_finale"):
        ecrire(doc.add_paragraph(), donnees["mention_finale"], italique=True, taille=9)

    sortie.parent.mkdir(parents=True, exist_ok=True)
    doc.save(sortie)
    return sortie


def controler_dates(donnees: dict) -> list[str]:
    """Signale les dates qui ne sont pas au format JJ/MM/AAAA."""
    alertes = []
    candidates = [("date", donnees.get("date")),
                  ("prochaine_reunion.date",
                   (donnees.get("prochaine_reunion") or {}).get("date"))]
    for cle, valeur in candidates:
        if valeur and not DATE_RE.match(str(valeur)):
            alertes.append(f"{cle} = {valeur!r} n'est pas au format JJ/MM/AAAA")
    return alertes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Génère un CR de chantier Word à partir d'un fichier JSON.")
    parser.add_argument("donnees", type=Path, help="fichier JSON du CR")
    parser.add_argument("-o", "--sortie", type=Path,
                        help="fichier .docx produit (par défaut : même nom que le JSON)")
    args = parser.parse_args(argv)

    try:
        donnees = json.loads(args.donnees.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erreur:
        print(f"Erreur de lecture de {args.donnees} : {erreur}", file=sys.stderr)
        return 1

    for alerte in controler_dates(donnees):
        print(f"Attention : {alerte}", file=sys.stderr)

    sortie = args.sortie or args.donnees.with_suffix(".docx")
    print(generer(donnees, sortie))
    return 0


if __name__ == "__main__":
    sys.exit(main())
