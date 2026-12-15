"""Convertit un export DILA LEGI (Firecrawl Alexandria, articles/list) en fichiers
Markdown pour references/.

Usage :
    python scripts/import_legi.py <export.json> [<export2.json> ...] \
        --dest references/ccag-travaux-2021 --texte "CCAG Travaux 2021" \
        --consulte-le 15/12/2026

Chaque export est la réponse JSON brute de l'outil Alexandria
`firecrawl-france-legislation` / `articles/list` (une page par fichier).
Les articles de l'annexe vont dans <dest>/art-NN.md, ceux du texte
d'approbation dans <dest>/arrete/art-N.md, le préambule dans <dest>/preambule.md.
Le texte est recopié tel quel, sans retouche.
"""

import argparse
import json
from datetime import date
from pathlib import Path

LICENCE = (
    "Source : DILA, base LEGI (Légifrance), Licence Ouverte / Open Licence "
    "v2.0 (Etalab-2.0). Seule la version publiée sur legifrance.gouv.fr fait foi."
)


def fr_date(iso: str | None) -> str:
    if not iso:
        return "[À VÉRIFIER]"
    y, m, d = iso.split("-")
    return f"{d}/{m}/{y}"


def charger(fichiers: list[Path]) -> list[dict]:
    records: dict[str, dict] = {}
    for f in fichiers:
        data = json.loads(f.read_text(encoding="utf-8"))
        for bloc in data["data"]["alexandria"]:
            for rec in bloc["data"]["records"]:
                records[rec["id"]] = rec
    return list(records.values())


def corps(rec: dict) -> str:
    md = rec.get("markdown", "")
    if "## Text\n\n" not in md:
        raise ValueError(f"Pas de section texte pour {rec['id']}")
    if rec.get("text", {}).get("truncated"):
        raise ValueError(f"Texte tronqué pour {rec['id']} : relancer avec maxChars plus grand")
    return md.split("## Text\n\n", 1)[1].strip() + "\n"


def entete(texte: str, rec: dict, article: str, titre: str, consulte_le: str) -> str:
    f = rec["fields"]
    titre_yaml = titre.replace('"', '\\"')
    return (
        "---\n"
        f"texte: {texte}\n"
        f'article: "{article}"\n'
        f'titre: "{titre_yaml}"\n'
        f"version: consolidée, en vigueur depuis le {fr_date(f.get('effective_start'))}\n"
        f"en_vigueur_depuis: {fr_date(f.get('effective_start'))}\n"
        f"legi_id: {f['legi_id']}\n"
        f"source: {rec['sourceUrl']}\n"
        f"eli: {f.get('eli') or ''}\n"
        f"archive_dila: {f.get('source_archive')} ({fr_date(f.get('source_archive_date'))})\n"
        f"consulte_le: {consulte_le}\n"
        "licence: Etalab-2.0\n"
        "---\n\n"
    )


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("exports", nargs="+", type=Path)
    p.add_argument("--dest", required=True, type=Path)
    p.add_argument("--texte", required=True)
    p.add_argument("--consulte-le", default=date.today().strftime("%d/%m/%Y"))
    a = p.parse_args()

    recs = charger(a.exports)
    (a.dest / "arrete").mkdir(parents=True, exist_ok=True)
    ecrits = 0
    for rec in recs:
        f = rec["fields"]
        if f.get("record_kind") != "article":
            continue  # en-tête du texte : repris à la main dans le README
        num = f.get("article_num")
        annexe = bool(f.get("section_path"))
        texte = corps(rec)
        if num is None:
            chemin = a.dest / "preambule.md"
            titre, article = "Préambule", "préambule"
        elif annexe:
            titre = texte.splitlines()[0].strip()
            chemin = a.dest / f"art-{int(num):02d}.md"
            article = num
        else:
            titre = f"Article {num} de l'arrêté d'approbation"
            chemin = a.dest / "arrete" / f"art-{num}.md"
            article = f"arrêté, art. {num}"
        chapitre = " > ".join(f.get("section_path") or ["Arrêté d'approbation"])
        contenu = (
            entete(a.texte, rec, article, titre, a.consulte_le)
            + f"# {a.texte}, {'art. ' + num if num and annexe else titre}\n\n"
            + f"_{chapitre}_\n\n"
            + texte
            + f"\n---\n_{LICENCE}_\n"
        )
        chemin.write_text(contenu, encoding="utf-8")
        ecrits += 1
    print(f"{ecrits} fichiers écrits dans {a.dest}")


if __name__ == "__main__":
    main()
