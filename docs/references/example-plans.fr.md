<!-- Translation of example-plans.md (sha256:8c53a4d9d9d1). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/references/example-plans.fr.md`. -->
# Notes sur les dossiers de plans d'exemple

[English](example-plans.md) · **Français**

Quatre PDF de plans commerciaux sont conservés localement dans `examples/` (ignorés par git, non
redistribuables). Ces notes consignent leur format et les idées qui valent d'être reprises. Rien de ces
fichiers n'est reproduit ici.

## Le format commun

Tous les quatre suivent le même ordre, qui est la cible pour les dossiers de plans de ce dépôt :

1. **Image principale** — un rendu de la pièce finie, parfois avec des outils en place.
2. **Vues cotées** — face, côté et dessus avec les dimensions hors tout, plus de petites vues
   isométriques.
3. **Vue éclatée** — toutes les pièces écartées les unes des autres et repérées par un numéro cerclé.
4. **Fiche de débit** — un tableau : numéro, longueur, largeur, épaisseur, quantité.
5. **Une page par pièce** — la pièce dessinée à plat, chaque trou et chaque entaille cotés en chaîne
   depuis une extrémité, une petite image 3D de la pièce, et « numéro × quantité ».
6. **Étapes d'assemblage** — une image par étape : les pièces ajoutées à cette étape sont en couleur, les
   précédentes sont dessinées au trait, avec une bulle en gros plan qui montre la fixation.

Ce qui fonctionne bien : aucun texte n'est nécessaire pour les suivre ; la numérotation est cohérente de
la vue éclatée à la fiche de débit, aux pages de pièces et aux étapes d'assemblage ; les cotes en chaîne
facilitent le traçage.

Ce qui leur manque : une liste d'achats liée aux longueurs réellement vendues, toute indication sur où
acheter, les tolérances, la finition, des consignes de sécurité, et le modèle source.

## Les quatre modèles

| Fichier | Pièce | Dimensions hors tout (mm) | Construction |
|---|---|---|---|
| `mobile-etabli-for-woodwork.pdf` (64 pages) | Établi mobile avec une zone pour scie à onglet (EN: miter saw · NL: afkortzaag) et une baie pour scie sur table (EN: table saw · NL: tafelzaag) | 2400 × 900 × 900 | Poteaux et poutres (EN: posts and beams · NL: palen en balken) de 80×80, panneaux (EN: panels · NL: plaatmateriaal) de 18 mm, plateau de 30 mm en trois parties, six roulettes (EN: casters · NL: wielen), 27 numéros de pièce |
| `mobile-small-table.pdf` (20 pages) | Table de travail à lattes sur roulettes | 1500 × 800 × 690 | Pieds de 80×80, traverses de 70×25, lattes de 100×20, 9 numéros de pièce |
| `mobile-small-furniture.pdf` (44 pages) | Desserte de cuisine avec tiroir et porte | 800 × 600 × 830 | Pieds de 60×60, panneaux de 20 mm, 19 numéros de pièce |
| `outside-furniture-along-wall.pdf` (41 pages) | Table de rempotage avec fond en panneau perforé (EN: pegboard · NL: gaatjesboard) | 1240 × 470 × 1300 | Planches de 100×20 et 80×20, panneaux de 18 mm, 18 numéros de pièce |

## Idées à reprendre pour l'établi

De l'exemple d'établi :

- **Une baie en retrait**, pour qu'une machine d'établi ait sa table au niveau du plateau : l'établi
  sert alors de support d'entrée et de sortie.
- **Un plateau en sections**, pour qu'une section puisse être plus basse, amovible ou remplacée.
- **Des rayonnages ouverts sur le grand côté et aux extrémités** pour les coffrets d'outils.
- **Six roulettes** sur un établi long : une paire au milieu en plus des coins.
- **Les panneaux comme structure :** des cloisons verticales et un panneau de fond complet raidissent
  le cadre contre la déformation en parallélogramme, sans écharpes diagonales.

Ce qu'il faut changer pour ce projet :

- Il mesure 2400 mm de long et utilise du bois de 80×80 et un plateau de 30 mm, qui ne sont ni l'un ni
  l'autre courants en magasin aux Pays-Bas. Ce projet vise environ 1500 mm et des sections de 44 mm,
  avec un plateau de 18 mm doublé.
- Il accueille une vraie scie sur table. Ce projet n'en a pas ; voir la section sur la découpe dans le
  cahier des charges de l'établi.
- Beaucoup de pièces ont des coins entaillés qui demandent un travail précis à la scie sauteuse (EN:
  jigsaw · NL: decoupeerzaag) ou à la défonceuse (EN: router · NL: bovenfrees). Moins d'entailles
  conviennent mieux aux outils possédés.
- Son assemblage semble reposer partout sur des vis en biais (EN: pocket screws · NL: pocket-hole
  schroeven) ; un gabarit pour vis en biais (EN: pocket-hole jig · NL: pocket-hole boormal) n'est pas
  encore possédé.
