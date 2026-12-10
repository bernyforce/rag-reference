#!/usr/bin/env python3
"""Fabrique un petit corpus de démonstration inventé (aucun document du cours) : 2 textes Markdown, 1 Word,
1 scan PNG et 1 PDF scanné sans couche texte (passe par la vision). Usage : python fabriquer.py <dossier_sortie>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

GUIDE = """# Guide du jardin partagé des Érables

Le jardin partagé des Érables compte 24 parcelles de 6 mètres carrés.
L'arrosage est permis le matin avant 9 heures et le soir après 19 heures.
La cotisation annuelle est de 15 dollars par parcelle.
Le compost se dépose dans le bac vert, jamais dans le bac gris.
"""
OUTILS = """# Prêt d'outils

Les outils se prêtent le samedi de 10 heures à midi.
Un outil emprunté se rend au plus tard le samedi suivant.
La brouette rouge est réservée aux bénévoles du compost.
"""
SCAN = ["RÈGLEMENT DE LA SERRE", "La serre ouvre le 15 avril.", "Les semis se font en pots numérotés.",
        "La clé de la serre est chez Mme Tremblay."]
PDF_SCAN = ["CALENDRIER DES CORVÉES", "Corvée de printemps : 3 mai.", "Corvée d'automne : 18 octobre.",
            "Chaque membre donne 4 heures par saison."]


def police(taille):
    for p in ("/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, taille)
    return ImageFont.load_default(size=taille)


def scan(lignes):
    """Image façon scan : fond légèrement gris, texte noir, léger flou et rotation."""
    img = Image.new("L", (1700, 1100), 238)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lignes):
        d.text((120, 120 + i * 150), l, fill=20, font=police(64))
    return img.rotate(0.6, fillcolor=238).filter(ImageFilter.GaussianBlur(0.7))


def main(sortie):
    s = Path(sortie)
    s.mkdir(parents=True, exist_ok=True)
    (s / "guide-jardin.md").write_text(GUIDE, encoding="utf-8")
    (s / "pret-outils.md").write_text(OUTILS, encoding="utf-8")
    try:
        import docx
        doc = docx.Document()
        doc.add_heading("Assemblée générale", 1)
        doc.add_paragraph("L'assemblée générale du jardin a lieu le premier mardi de mars, à 19 heures, au centre communautaire.")
        doc.save(s / "assemblee.docx")
    except ImportError:
        pass
    scan(SCAN).save(s / "reglement-serre-scan.png")
    scan(PDF_SCAN).convert("RGB").save(s / "calendrier-scan.pdf", resolution=150)
    print(f"corpus de démonstration : {len(list(s.iterdir()))} fichiers dans {s}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "demo-corpus")
