# Dossier de plans — Établi mobile

[English](README.md) · **Français**

Généré par `mise run build`. Ne pas modifier ces fichiers ; changer `../model/design.py` et reconstruire.

Encombrement (hauteur depuis le sol) : **2600 × 786 × 900 mm** (largeur × profondeur × hauteur).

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
| 1 | planche de pied A | 4 | [parts/01-leg-board-a.svg](parts/01-leg-board-a.svg) |
| 2 | planche de pied B | 4 | [parts/02-leg-board-b.svg](parts/02-leg-board-b.svg) |
| 3 | patin | 2 | [parts/03-skid.svg](parts/03-skid.svg) |
| 4 | traverse d'extrémité | 4 | [parts/04-end-rail.svg](parts/04-end-rail.svg) |
| 5 | traverse longue basse | 2 | [parts/05-lower-long-rail.svg](parts/05-lower-long-rail.svg) |
| 6 | entretoise | 3 | [parts/06-cross-rail.svg](parts/06-cross-rail.svg) |
| 7 | étagère | 1 | [parts/07-shelf.svg](parts/07-shelf.svg) |
| 8 | traverse longue haute | 2 | [parts/08-upper-long-rail.svg](parts/08-upper-long-rail.svg) |
| 9 | plateau, couche inférieure | 1 | [parts/09-top-lower-layer.svg](parts/09-top-lower-layer.svg) |
| 10 | plateau, couche supérieure | 1 | [parts/10-top-upper-layer.svg](parts/10-top-upper-layer.svg) |
| 11 | revêtement du plateau | 1 | [parts/11-top-skin.svg](parts/11-top-skin.svg) |
| 12 | bras de rallonge | 4 | [parts/12-wing-arm.svg](parts/12-wing-arm.svg) |
| 13 | rallonge, couche inférieure | 2 | [parts/13-wing-lower-layer.svg](parts/13-wing-lower-layer.svg) |
| 14 | rallonge, couche supérieure | 2 | [parts/14-wing-upper-layer.svg](parts/14-wing-upper-layer.svg) |
| 15 | revêtement de rallonge | 2 | [parts/15-wing-skin.svg](parts/15-wing-skin.svg) |
| 16 | cale de presse | 2 | [parts/16-vise-block.svg](parts/16-vise-block.svg) |
| 17 | couche de mors de presse | 2 | [parts/17-vise-jaw-layer.svg](parts/17-vise-jaw-layer.svg) |

## Notes

- Coller (D3 au minimum) et visser chaque recouvrement entre une traverse et une planche de pied, ainsi que les deux planches de chaque pied. Avec des vis seules, une ossature sur roulettes se déforme en parallélogramme.
- Le montage suit les numéros d'étape de model.scad : 1 les quatre pieds en L ; 2 les deux cadres d'extrémité, à plat au sol : pieds, traverse d'extrémité basse, patin, roulettes ; 3 les traverses longues basses et leur entretoise ; 4 l'étagère, descendue tant qu'aucune traverse haute ne gêne ; 5 les traverses d'extrémité hautes, les traverses longues hautes et les entretoises ; 6 le plateau ; 7 les rallonges ; 8 la presse.
- La longueur des pieds suppose des roulettes de 128 mm de haut. Mesurer les roulettes achetées ; si elles diffèrent, changer CASTER_H dans design.py et reconstruire avant de couper les pieds.
- Roulettes : visser les platines sous les patins avec quatre vis chacune, en traçant les trous à travers la platine. Les boîtes grises des dessins représentent les roulettes.
- Plateau : visser la couche inférieure aux traverses, coller (D4) et visser la couche supérieure dessus, poser le revêtement, puis percer les trous de butée à travers les trois en une seule fois avec un guide de perçage.
- Ouverture pour la défonceuse : découper chaque couche avant le collage, à la scie sauteuse à partir d'un trou d'amorce dans chaque coin. Le bord de la couche inférieure forme la feuillure d'appui. Tant qu'aucune défonceuse n'est achetée, les chutes de la couche supérieure et du revêtement, vissées sur cet appui, bouchent l'ouverture. Une plaque est plus mince que l'appui n'est profond : elle repose sur des vis plantées dans l'appui et réglées en hauteur.
- Presse : les cales, le mors et les boîtes grises montrent son emplacement. Une fois le mécanisme en main, percer la cale avant et la traverse longue pour les deux tiges et la vis, boulonner le chariot sous sa cale, et visser la platine au mors en bois. Caler la face de la cale avant pour l'amener à fleur du chant du plateau (deux épaisseurs de chute de revêtement).
- Les bras de rallonge sont dessinés à la même hauteur que le logement où ils coulissent. Poncer leur chant supérieur jusqu'à ce qu'ils coulissent ; la rallonge est alors un peu basse à son extrémité extérieure, jamais en saillie au-dessus du plateau.
- Goupilles de rallonge : la rallonge en place, percer à 10 mm à travers la traverse longue haute et la planche de pied A jusque dans le bras, et y glisser un boulon en guise de goupille. Les trous sont dessinés là où ils aboutissent.
- Les rallonges portent des pièces, pas des personnes. Un poids sur le bord extérieur d'une rallonge peut faire basculer l'établi.
- Les traverses d'extrémité hautes sont une largeur de planche sous le plateau : des serre-joints peuvent s'y accrocher.
- En extérieur sous abri : étanchéifier tous les chants de panneaux et tout le bois de bout, et appliquer la finition sur toutes les faces, avant de poser le revêtement. Le revêtement lui-même se remplace quand il est usé.
