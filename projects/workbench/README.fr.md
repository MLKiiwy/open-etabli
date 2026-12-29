<!-- Translation of README.md (sha256:f32204712acd). English is the source: edit it first, then update this file and run `mise run translations --stamp projects/workbench/README.fr.md`. -->
# Établi (EN: workbench · NL: werkbank)

[English](README.md) · **Français**

Un établi mobile sur roulettes pivotantes à frein (EN: locking casters · NL: zwenkwielen met rem)
pour un espace de travail extérieur couvert, construit en bois et en contreplaqué (EN: plywood · NL:
multiplex) de magasin néerlandais, avec une scie circulaire (EN: circular saw · NL: cirkelzaag), une
scie sauteuse (EN: jigsaw · NL: decoupeerzaag), une ponceuse (EN: sander · NL: schuurmachine) et une
perceuse-visseuse (EN: drill · NL: accuboormachine). C'est le premier projet de ce dépôt, et l'établi
sur lequel les projets suivants seront construits.

**Statut : modélisé, en revue de conception.** Le cahier des charges est approuvé et un premier
dossier de plans est généré. Le propriétaire n'a pas encore revu la conception ; rien ne doit être
acheté avant.

| Fichier | Rôle |
|---|---|
| [spec.fr.md](spec.fr.md) | Ce que l'établi doit faire, et les décisions prises |
| [model/design.py](model/design.py) | La conception : toutes les cotes sont ici et nulle part ailleurs |
| [plans/README.fr.md](plans/README.fr.md) | Le dossier de plans généré : rendus, vues, fiche de débit, liste d'achats, fiches de pièces |

![L'établi avec ses deux rallonges en place](plans/hero.png)

## La conception en bref

- **Ossature.** Une seule section de bois partout, de l'épicéa raboté 44×94 (EN: planed spruce · NL:
  vuren geschaafd).
  Chaque pied est un L formé de deux planches. Les traverses recouvrent les planches de pied face
  contre face, collées et vissées, à deux hauteurs sur les quatre côtés. Les pieds reposent sur un
  patin à chaque extrémité, les roulettes étant fixées sous les patins.
- **Plateau.** Deux couches de contreplaqué pin de construction de 18 mm (EN: pine construction
  plywood · NL: elliotis pine constructieplaat) collées ensemble, sous un revêtement en isorel
  (EN: hardboard · NL: hardboard) de 3 mm, vissé et remplacé quand il est usé. Il déborde de
  l'ossature sur tout le pourtour pour les serre-joints (EN: clamps · NL: lijmklemmen).
- **Rallonges.** Deux rallonges amovibles identiques. Chacune a deux bras qui se glissent sous le
  plateau : un bras repose sur un pied, est maintenu par le plateau, et est verrouillé par un boulon
  poêlier (EN: carriage bolt · NL: slotbout) enfoncé par l'avant, qui sert de goupille.
- **Presse.** Un mécanisme de presse d'établi (EN: front vise hardware · NL: voortang) avec un mors
  en bois fait de chutes, en façade, à gauche du centre.
- **Ouverture pour défonceuse.** Découpée dans la travée de droite pour la plaque d'insertion
  (EN: insert plate · NL: inlegplaat) de 298 × 235 mm, et fermée par ses propres chutes jusqu'à
  l'achat d'une défonceuse (EN: router · NL: bovenfrees).
- **Trous de butée** (EN: dog holes · NL: bankhaakgaten). Ø20 mm sur une trame de 96 mm dans la
  travée centrale, à travers toute l'épaisseur du plateau.

Les cotes, la fiche de débit et la liste d'achats sont dans le [dossier de plans](plans/README.fr.md).

## Ce qui a été tranché pendant la modélisation

Le cahier des charges laissait cinq points à l'approvisionnement et à la modélisation. Ils sont
tranchés comme suit, à confirmer par le propriétaire :

| Point | Résultat | Pourquoi |
|---|---|---|
| S1 Plaque d'insertion pour défonceuse | L'ouverture reçoit une plaque de 298 × 235 × 9 mm ; aucune n'est encore achetée | La plaque se choisit avec la défonceuse. Un magasin vend dans ce format une plaque en aluminium à vis de réglage et une plaque en plastique ([quincaillerie](../../docs/materials/hardware.fr.md)) |
| S2 Qualité du contreplaqué | Contreplaqué pin de construction pour tous les panneaux | Sous un revêtement et sous un toit, une qualité plus chère apporte peu ; l'okoumé coûte environ cinq fois plus cher par panneau |
| S3 Rallonges | Deux bras par rallonge sous le plateau, un boulon comme goupille, rangées hors de l'établi | Pas de charnière, pas de pied au sol, rien que des pièces rectangulaires |
| S4 Zone des trous de butée | Pleine épaisseur | Les butées d'établi (EN: bench dogs · NL: bankhaken) y fonctionnent ; les serre-joints se passent par le dessous |
| S5 Place pour un aspirateur d'atelier (EN: shop vacuum · NL: bouwstofzuiger) | Toute l'étagère est libre ; la hauteur libre au-dessus figure sur la vue de face | Vérifier l'aspirateur par rapport à cette hauteur au moment de l'achat |

Trois choses diffèrent du cahier des charges approuvé et y sont consignées comme décisions en attente
de confirmation :

1. **La presse n'est pas à l'angle.** Les bras des rallonges occupent les angles sous le plateau ; la
   presse est donc placée plus loin le long de la façade.
2. **Le plateau déborde aussi à l'arrière.** Les deux rallonges sont ainsi identiques, et l'arrière
   offre un chant de serrage quand l'établi est sorti.
3. **La presse est un mécanisme avec un mors en bois fabriqué**, et non un étau à mors métalliques :
   aucun étau à mors métalliques aux dimensions vérifiées n'a été trouvé dans le budget.

## Revue de conception (2026-12-27)

Une revue de niveau amateur, faite en lisant le modèle et en suivant la
[liste de contrôle design-review](../../.agents/skills/design-review/SKILL.md). Les contrôles
automatiques ne portent que sur la géométrie ; ils ne signalent ni collision ni problème de stock.
Les poids sont estimés à partir des volumes du modèle avec des densités supposées (épicéa 450,
contreplaqué pin 550, isorel 900 kg/m³), les roulettes étant comptées à 1,5 kg chacune. Rien ici
n'est un calcul d'ingénieur, et rien n'a fait l'objet d'un montage d'essai.

| Gravité | Point examiné | Valeur tirée du modèle | Comparée à | Action suggérée |
|---|---|---|---|---|
| à corriger | Basculement avec une rallonge en place | Environ 68 kg sur le bord extérieur d'une rallonge font basculer l'établi vide ; environ 119 kg au milieu d'une rallonge | Une personne qui s'y appuie ou s'y assied | Les rallonges portent des pièces, pas des personnes. C'est dans les notes du plan. Une étagère chargée relève ce chiffre |
| à corriger | Vis en extérieur | Les vis (EN: screws · NL: houtschroeven) listées sont zinguées ; la page du magasin n'indique aucune classe d'usage extérieur | Règle du dépôt : vis revêtues ou inox | À décider avant l'achat : accepter le zingué sous le toit, ou chiffrer de l'inox A2 dans le même magasin |
| à corriger | Position de la presse | À 460 mm de l'extrémité gauche de l'ossature | La fonction F5 du cahier des charges demandait un angle avant | Confirmer, ou réduire la portée des bras de rallonge et la déplacer vers la gauche |
| à corriger | Géométrie de la presse | La hauteur des tiges et de la vis sous le chariot ne figure pas sur le dessin du magasin | Les trous à travers la traverse doivent y correspondre | Les trous ne sont pas dessinés. Acheter d'abord la presse et les tracer d'après elle |
| note | Déformation en parallélogramme | Traverses à deux hauteurs sur quatre côtés, recouvrements de 94 × 94 mm collés et vissés avec quatre vis, étagère vissée. Pas de panneau de fond ni de côté | La liste de contrôle demande l'un de ces éléments : panneau, traverses à deux hauteurs, recouvrements collés | Non calculé. Si l'établi se déforme à l'usage, visser à l'arrière un panneau pris dans les chutes de contreplaqué |
| note | Descente des charges | Le plateau porte sur les planches de pied pleine hauteur, les pieds sur les patins, les patins sur les roulettes placées dessous. Les vis en bois de bout ne font que positionner les pièces | Préférer l'appui direct et les recouvrements face contre face | Aucune |
| note | Rigidité du plateau | 18 mm doublé ; appuis espacés de 400, 512 et 400 mm sur la longueur, 562 mm entre les traverses longues | Traverses espacées d'environ 600 mm (règle empirique) | Aucune |
| note | Traverse longue haute | 100 kg au milieu de la portée d'une traverse : environ 4,6 N/mm² et 1,3 mm de flèche (poutre simple, rigidité supposée) | Estimation seulement | Aucune. Les trous de la presse l'affaiblissent localement ; la cale de presse avant est collée sur la même longueur |
| note | Étagère | 562 mm entre les traverses longues, une entretoise sous le milieu | Environ 800 mm (règle empirique) | Aucune |
| note | Charge par roulette | Établi et rallonges environ 101 kg, une personne à 150 kg, 60 kg sur l'étagère : 311 kg, soit 104 kg chacune sur trois roulettes | Charge nominale du catalogue : 150 kg | Aucune |
| note | Basculement vers l'avant | Environ 320 kg sur le bord avant de l'établi vide | Charge de calcul d'une personne sur le plateau | Aucune. C'est pour cela que les patins courent sur toute la profondeur du plateau |
| note | Stationnement | Quatre roulettes qui bloquent la roue et le pivot, comme décidé | Les sources divergent sur la question de savoir si c'est assez stable pour raboter à la main | Les patins laissent la place pour un mécanisme de levage plus tard |
| note | Hauteur de travail | 900 mm : roulette, patin, pied et plateau | Cahier des charges | Dépend de la hauteur réelle des roulettes achetées : voir les notes du plan |
| note | Serrage | Débord de 50 mm sur tout le pourtour, dégagé de toute traverse sauf le long de la presse | 40–60 mm | Aucune |
| note | Extérieur | Contreplaqué à collage extérieur, pas de MDF ; le revêtement en isorel est la pièce qui tolère le moins l'humidité | Liste de contrôle | Étancher les chants et le bois de bout, appliquer une finition sur toutes les faces, prévoir de renouveler le revêtement |
| note | Coupes | Uniquement des coupes transversales de 44×94 ; panneaux rectangulaires ; quatre encoches d'angle et trois ouvertures à la scie sauteuse | Outils possédés | Faire couper les panneaux par le magasin |
| note | Trous de butée | 21 trous de Ø20 mm à travers 39 mm | Doivent être d'équerre avec le plateau | Le travail le plus difficile du chantier avec une perceuse à main : utiliser un guide de perçage (EN: drill guide · NL: boorgeleider) et s'exercer sur une chute |
| note | Collage du plateau | Une face de 1500 × 750 mm | La colle à bois (EN: wood glue · NL: houtlijm) listée a un temps ouvert de 10 minutes au plus | Faire un essai à blanc, étaler au rouleau, avoir les vis déjà amorcées |
| note | Ordre de montage | L'étagère est aussi longue que l'ossature, elle se pose donc avant toute traverse haute ; les planches de pied sont assemblées avant que les traverses ne recouvrent leurs vis ; les patins sont vissés pendant que les cadres d'extrémité sont à plat | Chaque étape laisse la place pour la perceuse | Déduit du modèle, sans montage d'essai |
| note | Arêtes | Les extrémités des patins arrivent au bord du plateau, à hauteur de cheville ; les têtes des goupilles dépassent sous le débord avant | Aucun angle vif là où passe le corps | Arrondir les extrémités des patins et tous les angles du plateau et des rallonges |
| note | Défonceuse | L'ouverture est fermée jusqu'à l'achat d'une défonceuse | Un outil monté sur l'établi a besoin d'un interrupteur accessible sans passer la main sous le plateau | Concevoir l'interrupteur et la protection avec la défonceuse ; hors de cette version |
| non vérifié | Pédales de frein | — | Accessibles du pied sous le débord | Nécessite d'avoir les roulettes en main |
| non vérifié | Bloc multiprise, housse de protection, planche pour étau de mécanicien, finition | Non conçus et absents de la liste d'achats | Cahier des charges F5, F13, F16, F3 | Prochaine passe |

## Limites connues de ce dossier de plans

- Pas de pages de montage pas à pas, pas de numéros de pièce sur les vues, pas de plan de découpe des
  panneaux, pas de PDF.
- Les vis des platines de roulette et les trous de la presse sont tracés d'après les pièces en main,
  non dessinés.
- Les roulettes et la presse apparaissent comme des boîtes grises.
- Les frais de port ne sont pas dans les prix. Quatre lignes viennent de magasins en Allemagne.

## À vérifier avant de couper

- La hauteur de montage des roulettes achetées (la longueur des pieds en découle).
- La section réelle du bois et l'épaisseur réelle du contreplaqué.
- La presse : chaque dimension, avec la pièce sur la table.
- La plaque d'insertion, si l'on en achète une maintenant.

## À ajouter à la main à la liste d'achats

Pas encore connus du générateur : la finition extérieure et le produit d'étanchéité des chants, du
papier de verre (EN: sandpaper · NL: schuurpapier), un rouleau à peinture (EN: paint roller · NL:
verfroller) pour la colle, des rondelles (EN: washers · NL: ringen) pour les vis des roulettes si
nécessaire, quatre boulons ou tire-fonds (EN: coach screws · NL: houtdraadbouten) pour le chariot de
la presse, et des forets (EN: drill bits · NL: boren) — Ø4 et Ø5 avec une fraise à chanfreiner
(EN: countersink · NL: verzinkboor), un foret de Ø10 assez long pour traverser trois planches pour
les goupilles des rallonges, une mèche de Ø20 avec un guide de perçage (EN: drill guide · NL:
boorgeleider) pour les trous de butée, et des mèches plates (EN: spade bits · NL: speedboren) pour
les tiges et la vis de la presse.

Pour aller plus loin :

- [Guide des outils](../../docs/workshop/tool-guide.fr.md) — quels outils valent la peine d'être
  possédés, et l'évaluation de sécurité du montage d'une scie circulaire sous un établi
- [Sources de plans](../../docs/references/plan-sources.fr.md) — des conceptions d'établi comparables
- [Notes sur les dossiers de plans d'exemple](../../docs/references/example-plans.fr.md)
