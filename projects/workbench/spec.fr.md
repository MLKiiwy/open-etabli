<!-- Translation of spec.md (sha256:71ed6e1479fe). English is the source: edit it first, then update this file and run `mise run translations --stamp projects/workbench/spec.fr.md`. -->
# Cahier des charges — établi mobile (EN: workbench · NL: werkbank)

[English](spec.md) · **Français**

**Status:** approved (2026-12-27).
À partir d'ici, tout changement est une modification délibérée, accompagnée d'une nouvelle ligne de
décision dans la section 8.

## 1. Objet

Un établi sur lequel construire les autres projets de ce dépôt : mettre à dimension du bois d'œuvre
(EN: construction timber · NL: bouwhout) et des panneaux (EN: sheet goods · NL: plaatmateriaal),
assembler des cadres avec des vis, poncer et finir. Il vit dehors sous un toit et doit sortir de son
emplacement pour travailler, puis y rentrer ensuite. C'est aussi le premier projet : il doit donc
pouvoir être construit avant qu'aucun établi n'existe.

Usages principaux, du plus fréquent au moins fréquent :

1. Assembler et visser sur une surface plane et solide.
2. Tronçonner des planches à longueur.
3. Maintenir une pièce immobile pour poncer, percer, scier et défoncer.
4. Couper des panneaux et faire de longues coupes en long à la scie circulaire (EN: circular saw ·
   NL: cirkelzaag).
5. Ranger les serre-joints (EN: clamps · NL: lijmklemmen), les gabarits (EN: jigs · NL: mallen) et
   les consommables.

## 2. Contraintes

| Contrainte | Valeur | Source |
|---|---|---|
| Emplacement où il se range | 2700 mm de large × 1000 mm de profondeur, au maximum | mesuré par le propriétaire |
| Largeur visée de l'établi | environ 1500 mm | propriétaire |
| Profondeur de l'établi | plateau de 750 mm (l'emplacement permet 1000 mm) | décidé le 2026-12-27 |
| Hauteur | 900 mm, du sol au dessus de la surface de travail | décidé le 2026-12-27 |
| Lieu | dehors, sous un toit | propriétaire |
| Mobilité | sur roulettes (EN: casters · NL: wielen) | propriétaire |
| Sol | lisse et plan ; ni joints marqués, ni pente, ni seuil | propriétaire |
| Charge | une personne sur le plateau, en plus des pièces et des outils : environ 150 kg sur le plateau | décidé le 2026-12-27 |
| Matériaux | bois et panneaux vendus localement (le grand Amsterdam) ; chaque pièce vient de `catalog/stock.yaml` | règle du dépôt |
| Assemblage | principalement des vis (EN: screws · NL: houtschroeven) | propriétaire |
| Outils pour le construire | scie circulaire, scie sauteuse (EN: jigsaw · NL: decoupeerzaag), ponceuse (EN: sander · NL: schuurmachine), perceuse-visseuse (EN: drill/driver · NL: accuboormachine), serre-joints, tréteaux (EN: sawhorses · NL: zaagbokken) (tous possédés) ; service de découpe du magasin pour les panneaux | `docs/workshop/tools.md` |
| Construit sans établi | sur des tréteaux ou au sol | découle du fait que c'est le premier projet |
| Budget | 600 € ou plus pour l'établi, outils non compris | propriétaire |

## 3. Fonctions

Priorité : indispensable / souhaitable / possible / exclu. Statut : décidé / proposé / ouvert.

| # | Fonction | Priorité | Comment elle serait remplie | Statut |
|---|---|---|---|---|
| F1 | Surface de travail et d'assemblage plane et rigide | indispensable | Deux couches de contreplaqué (EN: plywood · NL: multiplex) à collage extérieur de 18 mm sur une ossature de traverses | décidé |
| F2 | Sort de l'emplacement et y rentre en roulant, ne bouge pas à l'usage | indispensable | Quatre roulettes pivotantes à frein (EN: swivel casters with brake · NL: zwenkwielen met rem) de Ø100 mm qui bloquent la roue et le pivot ; pieds conçus pour qu'un mécanisme de levage puisse être ajouté plus tard | décidé |
| F3 | Résiste dehors sous un toit | indispensable | Panneaux à collage extérieur, chants étanchés, finition sur toutes les faces, vis revêtues | décidé |
| F4 | Maintient une pièce : serrage | indispensable | Le plateau déborde de l'ossature de 50 mm sur les quatre côtés | décidé |
| F5 | Maintient une pièce : presse | indispensable | Petite presse d'établi (EN: front vise · NL: voortang) à chariot en fonte et mors en bois, en façade, à gauche du centre ; un étau (EN: engineer's vise · NL: bankschroef) sur une planche amovible pour le métal et les petites pièces | décidé |
| F6 | Maintient une pièce : trous de butée (EN: dog holes · NL: bankhaakgaten) | souhaitable | Trous de Ø20 mm sur une trame de 96 mm sur une partie du plateau, avec des butées d'établi (EN: bench dogs · NL: bankhaken) et des serre-joints traversants | décidé |
| F7 | Surface de travail remplaçable | souhaitable | Revêtement en isorel (EN: hardboard · NL: hardboard) de 3 mm, vissé, remplacé quand il est usé | décidé |
| F8 | Tronçonner des planches | indispensable | Scie circulaire avec une équerre (EN: square · NL: winkelhaak) ou un gabarit de tronçonnage, sur le plateau | décidé |
| F9 | Place de la scie à onglet (EN: miter saw · NL: afkortzaag) | possible | Aucune scie à onglet n'est possédée. Quand il y en aura une, elle se posera à une extrémité du plateau au besoin et sera rangée ailleurs ; rien n'est construit pour elle | décidé |
| F10 | Panneaux et longues coupes en long | indispensable | Scie par-dessus, avec une règle de guidage, sur un support martyr ; voir la section 5 | décidé |
| F11 | Table de défonceuse (EN: router table · NL: freestafel) | souhaitable | Une ouverture encadrée pour une plaque d'insertion (EN: insert plate · NL: inlegplaat), construite maintenant et fermée par un panneau de remplissage affleurant jusqu'à l'achat d'une défonceuse (EN: router · NL: bovenfrees) | décidé |
| F12 | Rangement | souhaitable | Une étagère basse sur toute la largeur ; un râtelier à serre-joints à une extrémité | décidé |
| F13 | Électricité | souhaitable | Bloc multiprise (EN: socket strip · NL: stekkerdoos) à interrupteur, prévu pour l'extérieur, fixé sous le débord, crochet pour le câble | décidé |
| F14 | Poussière | souhaitable | Place gardée sur l'étagère basse pour un aspirateur d'atelier (EN: shop vacuum · NL: bouwstofzuiger) (achat prévu), dimensionnée quand le modèle sera connu | décidé |
| F15 | Appui pour les pièces longues | souhaitable | Deux rallonges amovibles qui s'accrochent aux extrémités et se rangent hors de l'établi | décidé |
| F16 | Protection contre les intempéries | possible | Housse ajustée sur le plateau quand l'établi est rangé | décidé |
| F17 | Scie sur table (EN: table saw · NL: tafelzaag) intégrée | exclu | Non construite. Voir la section 5 | décidé |
| F18 | Rangement des outils sur l'établi | exclu | Les outils électroportatifs sont rangés à l'intérieur : sous un toit, la condensation les fait rouiller | décidé |

## 4. Les outils et l'établi

Comment chaque outil se rapporte à l'établi, et à quel point il servirait vraiment pour ce genre de
travail. Détails et sources : [guide des outils](../../docs/workshop/tool-guide.fr.md).

| Outil | Possédé ? | Sert avec l'établi à | Usage | Verdict |
|---|---|---|---|---|
| Scie circulaire (EN: circular saw · NL: cirkelzaag) | oui, lame de 160–190 mm | Coupes transversales avec une équerre ; panneaux et coupes en long avec une règle de guidage. Coupe le bois d'ossature de 44 mm en une passe | élevé | essentiel |
| Perceuse-visseuse (EN: drill/driver · NL: accuboormachine) | oui | Chaque assemblage | élevé | essentiel |
| Scie sauteuse (EN: jigsaw · NL: decoupeerzaag) | oui | Encoches, découpes, courbes | moyen | essentiel |
| Ponceuse (EN: sander · NL: schuurmachine) | oui | Préparation des surfaces, adoucissement des arêtes | élevé | essentiel |
| Serre-joints (EN: clamps · NL: lijmklemmen) | oui | Tenir les guides et les pièces sur le débord | élevé | essentiel |
| Étau, presse d'établi (EN: vise · NL: bankschroef, voortang) | non | Tenir des planches sur chant et debout | élevé une fois posé | essentiel, à acheter avec l'établi |
| Butées d'établi Ø20 mm (EN: bench dogs · NL: bankhaken) | non | Tenir les pièces à plat sur le plateau | moyen à élevé | très utile, bon marché |
| Scie à onglet (EN: miter saw · NL: afkortzaag) | non | Coupes transversales répétées du bois d'ossature | moyen ; élevé sur les projets à nombreuses lattes | utile, pas indispensable — lui donner une place, ne pas construire l'établi autour d'elle |
| Défonceuse (EN: router · NL: bovenfrees) | non | Arrondir les arêtes (important dehors), affleurer ; plus tard, des rainures | moyen à main levée ; faible sous table au début | utile tôt à main levée ; l'ouverture pour une plaque de table est construite maintenant |
| Scie plongeante sur rail (EN: plunge saw + rail · NL: invalzaag met geleiderail) | non | Panneaux, longues coupes en long, avec une bien meilleure maîtrise de la poussière | moyen à élevé | première amélioration de coupe à envisager |
| Gabarit de perçage en biais (EN: pocket-hole jig · NL: pocket-hole boormal) | non | Assemblages vissés cachés et rapides | moyen | facultatif |
| Aspirateur d'atelier (EN: shop vacuum · NL: bouwstofzuiger) | non, achat prévu | Poussière de la ponceuse et des scies | élevé | très utile |
| Scie sur table (EN: table saw · NL: tafelzaag) | non | Coupes en long étroites et répétées | faible pour l'instant | plus tard, seulement si les coupes en long deviennent courantes |
| Raboteuse (EN: planer · NL: vandiktebank), dégauchisseuse (EN: jointer · NL: vlakbank), scie à ruban (EN: bandsaw · NL: lintzaag), perceuse à colonne (EN: drill press · NL: kolomboormachine) | non | Bois brut, refente | très faible avec du bois raboté | inutile |

## 5. Couper les panneaux et scier en long : la question de la scie circulaire

L'idée avancée était de fixer la scie circulaire existante à l'établi, lame vers le haut, comme scie
sur table de fortune. Trois manières de répondre au même besoin :

| Option | Ce que c'est | Risque | Coût |
|---|---|---|---|
| **A. Scie par-dessus, guidée** (recommandée) | La scie s'utilise à l'endroit, en suivant une règle de guidage en contreplaqué faite maison ; le panneau repose sur des tasseaux (EN: battens · NL: latten) martyrs ou de la mousse posés sur l'établi. Un rail articulé au-dessus des trous de butée pourra venir plus tard pour les coupes d'équerre répétées. Une scie plongeante sur rail d'entrée de gamme est l'amélioration possible | Aussi sûr que l'usage normal d'une scie circulaire ; le protège-lame et la gâchette fonctionnent comme prévu | environ 10 € pour le guide ; 120–150 € pour une scie plongeante plus tard |
| B. Table de sciage prévue pour cela | Une table du commerce faite pour recevoir une scie portative par-dessous, avec son propre protecteur, un interrupteur de sécurité, et qui exige un couteau diviseur (EN: riving knife · NL: spouwmes). Elle se poserait sur l'établi ou à côté | Acceptable si elle est utilisée comme le dit son manuel, et seulement avec une scie munie d'un couteau diviseur | environ 240–450 € |
| C. Scie retournée faite maison dans l'établi | Scie vissée sous une plaque d'insertion, gâchette attachée en position marche, commandée à la prise | **Élevé.** Pas de protège-lame (EN: blade guard · NL: beschermkap), en général pas de couteau diviseur, gâchette bloquée en marche, aucune protection contre le redémarrage après une coupure de courant, guide improvisé. Le manuel de la scie l'interdit. Le rejet de la pièce sur les coupes en long étroites est la blessure typique | faible |

**Décidé le 2026-12-27 : option A.** Le plateau est conçu pour que rien n'empêche plus tard l'option
B ou une vraie scie de chantier. L'option C est documentée parce que la question a été posée ; elle
n'est pas construite. L'essentiel du besoin de scier en long disparaît quand les pièces sont conçues
autour des largeurs dans lesquelles le bois est vendu.

## 6. Propositions

Chacune est un point de départ, avec sa raison. Les points marqués « décidé » ont été choisis par le
propriétaire ; les autres peuvent changer tant que le cahier des charges n'est pas approuvé.

**Dimensions**

- **Largeur 1500 mm** pour le plateau. Il reste 1200 mm d'emplacement pour les rallonges ou pour se
  tenir debout.
- **Profondeur 750 mm** (décidé). Rangé contre le fond de l'emplacement, l'établi se travaille par
  l'avant ; on atteint confortablement jusqu'à 700–800 mm environ (une estimation, pas un chiffre
  sourcé). Une profondeur complète de 1000 mm remplirait l'emplacement et laisserait la bande du fond
  hors de portée.
- **Hauteur 900 mm** (décidé), du sol au dessus de la surface de travail. Les références publiées
  donnent environ 915 mm comme standard courant, moins (environ 850 mm) pour le rabotage à la main et
  plus pour le travail de détail et à l'outil électroportatif. Une scie à onglet posée sur le plateau
  a sa table au-dessus de la hauteur de l'établi : les pièces longues demandent alors des cales
  d'appui aussi hautes que la table de la scie.

**Plateau**

- Deux couches de contreplaqué à collage extérieur de 18 mm, collées à la colle à bois D4 (EN: wood
  glue · NL: houtlijm) et vissées : 36 mm. Un établi simple publié utilise la même construction.
- Un revêtement en isorel de 3 mm par-dessus, vissé pour pouvoir être remplacé.
- Un débord de 50 mm au-delà de l'ossature sur les quatre côtés, pour les serre-joints.
- Des trous de butée de Ø20 mm sur une trame de 96 mm sur une zone. Dans un plateau de 36 mm, les
  butées fonctionnent, et les serre-joints aussi quand on les passe par le dessous, mais certains
  serre-joints de surface sont trop courts : soit choisir des serre-joints adaptés, soit laisser la
  zone des butées en simple épaisseur. À trancher pendant la modélisation.
- Qualité du contreplaqué : le budget permet mieux que le contreplaqué pin de construction.
  L'épaisseur reste de 18 mm par couche quelle que soit la qualité ; le choix se fait donc à
  l'approvisionnement et ne change pas la conception.
- **Une ouverture encadrée pour une plaque d'insertion de défonceuse** (décidé), fermée par un
  panneau de remplissage affleurant jusqu'à l'achat d'une défonceuse. Une plaque affleurante repose
  normalement dans une feuillure faite à la défonceuse, et aucune n'est possédée. L'ouverture
  traverse donc toute l'épaisseur, découpée à la scie sauteuse, et elle est plus petite dans la
  couche inférieure que dans la couche supérieure : le rebord de la couche inférieure laissé tout
  autour est l'appui sur lequel repose la plaque ou le remplissage. Sa taille suit une plaque
  d'insertion choisie à l'approvisionnement. Elle est à l'écart des traverses, de la presse et de la
  zone des trous de butée. C'est un joint de plus dans le plateau : ses chants sont étanchés comme
  ceux du pourtour.

**Ossature**

- Pieds et traverses en épicéa raboté 44×94 (EN: planed spruce · NL: vuren geschaafd), conçus autour
  de cette largeur pour que rien ne soit scié en long.
- Des traverses à deux hauteurs sur chaque côté, et l'étagère basse vissée comme panneau raidisseur,
  pour que l'ossature ne se déforme pas en parallélogramme. Pas d'écharpes en diagonale (le modèle
  actuel ne sait pas les dessiner, et les panneaux font le travail).
- Des assemblages vissés à travers le bois de fil là où ils portent une charge, et pas seulement
  dans le bois de bout.

**Mobilité**

- Quatre roulettes pivotantes à frein, Ø100 mm : le sol est lisse et plan, des roues plus grandes et
  des pieds de mise à niveau sont donc inutiles. Chacune est dimensionnée pour que trois d'entre
  elles portent tout l'établi chargé, une personne sur le plateau comprise.
- La hauteur de montage des roulettes (128 mm pour celle de Ø100 mm du catalogue) fait partie de la
  hauteur de travail.
- L'établi est immobilisé en bloquant les roulettes (décidé). Les pieds laissent la place d'ajouter
  plus tard un mécanisme de levage si les roulettes bloquées se révèlent trop mobiles pour scier à
  la main.

**Maintien des pièces**

- Une petite presse d'établi (environ 70–115 €) : chariot en fonte, platine avant en acier, mors en
  bois fait de chutes. Elle est en façade, à gauche du centre, et se ferme contre le chant avant du
  plateau : les pièces longues se serrent donc le long de ce chant. Demande une cale d'épaisseur sous
  le plateau.
- Quatre butées de Ø20 mm et deux serre-joints traversants.
- Une butée de rabotage vissée.

**Rallonges et rangement**

- Deux rallonges amovibles (décidé), au niveau du plateau quand elles sont accrochées aux extrémités,
  et rangées hors de l'établi. L'établi et les deux rallonges tiennent ensemble dans l'emplacement de
  2700 mm : chacune mesure donc au plus 600 mm de long. La manière de les accrocher et de les
  soutenir est tranchée pendant la modélisation ; le débord de serrage aux extrémités doit rester
  utilisable quand les rallonges sont enlevées.
- L'étagère basse reçoit les serre-joints, les gabarits, les consommables et, une fois acheté,
  l'aspirateur d'atelier. Aucun outil électroportatif ne reste sur l'établi.

**Le construire sans établi**

- Panneaux coupés à dimension par le service de découpe du magasin ; planches tronçonnées à la
  maison sur des tréteaux, à la scie circulaire avec une équerre.
- Cadres assemblés à plat au sol, puis redressés et reliés.
- Le plateau est contrecollé sur l'ossature terminée, qui est alors la surface la plus plane
  disponible.

## 7. Questions ouvertes

Il n'en reste aucune sur ce que l'établi doit faire. Les cinq points laissés à l'approvisionnement
et à la modélisation (S1–S5) sont tranchés dans la section 8 et expliqués dans le
[README](README.fr.md) du projet ; ces points, et la revue de conception qui s'y trouve, attendent la
confirmation du propriétaire avant tout achat.

## 8. Décisions

- 2026-12-27 — Les plans sont générés à partir d'un modèle fondé sur des données, avec des rendus
  OpenSCAD ([pourquoi](../../docs/references/cad-options.fr.md)).
- 2026-12-27 — Les panneaux et les coupes en long se font avec la scie par-dessus, guidée (option A).
  Pas de scie retournée.
- 2026-12-27 — Quatre roulettes pivotantes à frein ; les pieds laissent la place pour un mécanisme de
  levage plus tard.
- 2026-12-27 — Profondeur du plateau : 750 mm.
- 2026-12-27 — Possédés et confirmés : perceuse-visseuse, serre-joints, tréteaux. La défonceuse et la
  scie à onglet ne sont pas possédées.
- 2026-12-27 — Les outils électroportatifs ne sont pas rangés sur l'établi (condensation sous un toit).
- 2026-12-27 — Hauteur de travail : 900 mm.
- 2026-12-27 — Le sol est lisse et plan : roulettes de Ø100 mm, pas de pieds de mise à niveau.
- 2026-12-27 — Budget de 600 € ou plus : le plateau peut donc utiliser un meilleur contreplaqué que
  le pin.
- 2026-12-27 — Charge de calcul : une personne sur le plateau, environ 150 kg, en plus des pièces et
  des outils.
- 2026-12-27 — Une scie à onglet, une fois achetée, se pose sur le plateau au besoin. Pas de travée
  surbaissée.
- 2026-12-27 — L'ouverture pour la plaque de défonceuse est encadrée maintenant, contre la
  recommandation de laisser le plateau entier tant qu'aucune défonceuse n'est possédée. Elle est
  construite sans défonceuse : ouverture traversante, plaque sur tasseaux.
- 2026-12-27 — Deux rallonges amovibles font partie de la version 1.
- 2026-12-27 — Aucun aspirateur d'atelier n'est possédé ; son achat est prévu et la place lui est
  gardée.
- 2026-12-27 — Cahier des charges approuvé par le propriétaire, fonctions F1–F18 telles qu'écrites.

Prises pendant la modélisation, en attente de la confirmation du propriétaire à la revue de
conception :

- 2026-12-27 — La presse est en façade, à gauche du centre, et non à un angle (modifie F5) : les
  bras des rallonges occupent les angles sous le plateau.
- 2026-12-27 — La presse est un mécanisme de presse d'établi avec un mors en bois fait de chutes :
  aucun étau à mors métalliques aux dimensions vérifiées n'a été trouvé dans le budget.
- 2026-12-27 — Le plateau déborde de l'ossature de 50 mm sur les quatre côtés, arrière compris : les
  deux rallonges sont alors identiques, et le chant arrière reçoit des serre-joints quand l'établi
  est sorti.
- 2026-12-27 — L'ossature utilise une seule section, 44×94 ; pas de 44×69.
- 2026-12-27 — S1 : l'ouverture pour défonceuse reçoit la plaque d'insertion de 298 × 235 × 9 mm que
  plusieurs fabricants ont en commun. Aucune plaque n'est achetée tant qu'il n'y a pas de défonceuse.
- 2026-12-27 — La plaque ou le remplissage repose sur un appui laissé dans la couche inférieure du
  plateau, et non sur des tasseaux vissés dessous (modifie la façon de réaliser F11) : l'ouverture
  est plus petite dans la couche inférieure, donc aucune pièce supplémentaire n'est nécessaire.
- 2026-12-27 — S2 : contreplaqué pin de construction pour tous les panneaux.
- 2026-12-27 — S3 : rallonges de 550 mm de long, chacune sur deux bras qui se glissent sous le
  plateau, verrouillées par une goupille.
- 2026-12-27 — S4 : la zone des trous de butée garde toute l'épaisseur du plateau.
- 2026-12-27 — S5 : toute l'étagère est laissée libre pour l'aspirateur d'atelier.

## 9. Hors périmètre de la version 1

- Tiroirs et portes.
- Une plateforme d'outil basculante.
- Des conduits d'aspiration des poussières.
- Tout ce qui demande une scie sur table, une raboteuse ou une dégauchisseuse pour être fabriqué.

## Sources

Hauteur, construction du plateau, roulettes et presses : voir les listes de sources dans
[tool-guide.fr.md](../../docs/workshop/tool-guide.fr.md) et
[hardware.fr.md](../../docs/materials/hardware.fr.md), en particulier « Work at the right height » de
Fine Woodworking (https://www.finewoodworking.com/2017/11/01/work-at-the-right-height) et « A basic
bench that's quick to make » (https://www.finewoodworking.com/2013/03/13/a-basic-bench-thats-quick-to-make),
ainsi que la discussion sur les trous de butée dans les plateaux épais
(https://www.festoolownersgroup.com/threads/diy-mft-style-workbench-thickness-concerns-help-needed.75753).
