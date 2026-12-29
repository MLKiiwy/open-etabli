# Dossier de plans — Châssis d'exemple

[English](README.md) · **Français**

Généré par `mise run build`. Ne pas modifier ces fichiers ; changer `../model/design.py` et reconstruire.

Encombrement (bois seul) : **1280 × 680 × 850 mm** (largeur × profondeur × hauteur).

![Assemblé](hero.png)

![Vue éclatée](exploded.png)

## Vues

![Vue de face](views/front.svg)

![Vue de côté](views/side.svg)

![Vue de dessus](views/top.svg)

## Listes

- [Fiche de débit](cutlist.fr.md) ([CSV](cutlist.csv))
- [Liste d'achats](bom.fr.md)
- [Modèle 3D pour OpenSCAD](model.scad) — l'ouvrir et utiliser le Customizer pour éclater le modèle
- [Rapport de vérification](report.json)

Les dessins, la fiche de débit CSV, le modèle 3D et le rapport de vérification n'existent qu'une fois, en anglais ; les numéros de pièces sont les mêmes dans les deux langues.

## Pièces

| N° | Pièce | Qté | Dessin |
|---:|---|---:|---|
| 1 | pied | 4 | [parts/01-leg.svg](parts/01-leg.svg) |
| 2 | traverse longue | 2 | [parts/02-long-rail.svg](parts/02-long-rail.svg) |
| 3 | traverse courte | 2 | [parts/03-short-rail.svg](parts/03-short-rail.svg) |
| 4 | traverse d'étagère | 2 | [parts/04-shelf-rail.svg](parts/04-shelf-rail.svg) |
| 5 | étagère | 1 | [parts/05-shelf.svg](parts/05-shelf.svg) |
| 6 | plateau | 1 | [parts/06-top.svg](parts/06-top.svg) |

## Notes

- Simple exemple : il montre comment s'écrit un modèle, ce n'est pas un meuble abouti.
- La position des vis du plateau suppose des traverses longues de 44 mm d'épaisseur.
