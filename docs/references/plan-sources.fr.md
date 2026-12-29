<!-- Translation of plan-sources.md (sha256:ae64a1fcf467). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/references/plan-sources.fr.md`. -->
# Sources de plans

[English](plan-sources.md) · **Français**

Où les plans de menuiserie sont publiés, ce qui peut être réutilisé, et les modèles les plus utiles
pour l'établi (EN: workbench · NL: werkbank). Recensement fait le 2026-12-27 dans des sources en
anglais, français, néerlandais et allemand. « Ouvert » signifie que la page a été lue ; « non ouvert »
signifie que le site a refusé l'accès automatisé ou que seul un résultat de recherche a été vu.

## Principaux constats

- **Aucun plan d'établi mobile sous licence libre, paramétrique et métrique n'a été trouvé** sur les
  hébergeurs de code, les sites communautaires ou les sites des enseignes. Ce dépôt comble ce manque.
- **L'Air du Bois** (français) est la seule grande collection sous licence libre : 143 plans pour
  « établi », avec des fichiers SketchUp ou PDF. Les plans ouverts sont sous CC BY-NC-SA 4.0 — pas
  d'usage commercial, partage dans les mêmes conditions —, ce qui n'est pas compatible avec la licence
  CC BY-SA de ce dépôt ; ils sont donc cités par un lien, pas adaptés.
- **Aucune plateforme n'offre d'API ni de données structurées.** Tout est lu par une personne.
- **Les plans des enseignes sont pauvres en établis.** La plupart des dessins des enseignes concernent
  des meubles de jardin ou en bois d'échafaudage (EN: scaffold wood · NL: steigerhout).
- **Aucun plan publié n'utilise les sections vendues aux Pays-Bas** (44×69, 44×94). Les plans
  nord-américains en 2×4 se transposent directement en montants CLS 38×89 (EN: stud, framing
  timber · NL: regel, SLS / CLS) et doivent être recotés pour du bois de 44 mm.

## Ce qui peut être réutilisé

Les dimensions, les proportions, les mécanismes et les idées de construction ne sont pas protégés. Les
dessins, les photos, les textes et les fichiers de CAO le sont. Il faut redessiner dans le modèle
propre à ce dépôt et citer la source d'inspiration. Ce sont des indications pratiques, pas un avis
juridique.

| Niveau | Sources | Que faire |
|---|---|---|
| Lien seulement | Sites commerciaux et « tous droits réservés » : fabricants d'outils, magazines, vendeurs de plans payants, PDF des enseignes, dossiers de plans achetés (y compris le dossier local `examples/`) | Donner le lien et résumer avec ses propres mots. Ne jamais versionner leurs fichiers |
| Lien seulement (conflit de licence) | Plans de L'Air du Bois (CC BY-NC-SA 4.0 pour ceux qui ont été vérifiés) | Donner le lien. Une adaptation obligerait les fichiers dérivés à rester non commerciaux |
| Vérifier chaque élément d'abord | Instructables, gabarits (EN: jig · NL: mal) de Printables / MakerWorld, Wikifactory, l'établi CadQuery sur Codeberg | Lire la licence de l'élément |
| Pas de licence = tous droits réservés | Plusieurs dépôts de code publics bien structurés | Étudier la chaîne de production ; ne rien copier |
| Librement réutilisable | Aucune confirmée | — |

## Plateformes

### Communautés

| Plateforme | Langue · coût · unités | Ce que contient un plan | Licence et accès | État |
|---|---|---|---|---|
| [L'Air du Bois — plans](https://www.lairdubois.fr/plans/) | FR · gratuit · métrique | Description avec fichier SketchUp ou PDF ; fiches de débit rares | Creative Commons selon le plan ; filtres par format, étiquette, licence ; pas d'API | Ouvert |
| [Instructables](https://www.instructables.com) | EN · gratuit · mixte | Photos des étapes, parfois des fichiers | Creative Commons selon le projet | Non ouvert |
| [Copain des Copeaux](https://www.copaindescopeaux.fr/) | FR · gratuit | Vidéos et articles, pas de rubrique de plans | CC BY-NC-ND pour les vidéos | Ouvert |
| [projets de clients d'opmaatzagen.nl](https://www.opmaatzagen.nl/en-nl/diy/projects/two-mobile-workbenches-for-the-garage-by-jochem) | NL/EN · gratuit · métrique | Réalisations avec dimensions hors tout et photos ; pas de fiche de débit | Aucune indiquée | Ouvert |
| [forum woodworker.de](https://www.woodworker.de/forum/) | DE · gratuit · métrique | Fils de construction | Droit d'auteur du forum | Non ouvert |
| [Wikifactory](https://wikifactory.com/) | EN · gratuit | Projets avec fichiers de CAO | Selon le projet | Page d'accueil seulement |
| SketchUp 3D Warehouse | EN · gratuit | Modèles, sans instructions | Usage permis, pas de redistribution isolée | Non ouvert |
| Printables, MakerWorld, Thingiverse | EN · gratuit · métrique | Gabarits à imprimer, par exemple pour des trous de butée (EN: dog hole · NL: bankhaakgat) de 20 mm | Selon le modèle | Non ouvert |

### Créateurs et éditeurs

| Source | Langue · coût · unités | Contenu | État |
|---|---|---|---|
| [Steve Ramsey — Basic Mobile Workbench](https://theweekendwoodworker.com/tww-bmw-org-ty) | EN · gratuit · impérial, plus un PDF métrique | Plan PDF et vidéo | Ouvert |
| [Projets et plans Kreg](https://learn.kregtool.com/plans/mobile-plywood-workbench-with-storage/) | EN · gratuit · impérial | Fiche de débit, pièces, étapes, PDF | Ouvert |
| [Family Handyman](https://www.familyhandyman.com/project/saturday-morning-workshop-folding-mobile-workbench/) | EN · gratuit · impérial | Fiche de débit, étapes | Ouvert |
| [Blog Simpson Strong-Tie](https://blog.strongtie.com/build-diy-mobile-workbench/) | EN · gratuit · impérial | Fiche de débit et PDF | Ouvert |
| [woodgears.ca](https://woodgears.ca/plans) | EN · gratuit et payant | Plans d'établi, de table de défonceuse (EN: router table · NL: freestafel) et de tréteau (EN: sawhorse · NL: zaagbok, schraag) | Ouvert |
| [TSO Products — plans Paulk et Stanton](https://tsoproducts.com/project-plans/made-by-ron-paulk/paulk-smart-station-plans/) | EN · 10–25 $ · métrique et impérial | Plans PDF | Ouvert |
| [3x3 Custom — MFT portable](https://www.3x3custom.com/tutorials/portable-mft-workbench) | EN · 6 $ · métrique et impérial | Plan d'un plateau à trous de butée | Ouvert |
| [Rex Krueger](https://www.rexkrueger.com/store) | EN · 4,50–10 $ | Établis pour le travail à la main | Ouvert |
| [Bosch DIY — werkbank](https://www.bosch-diy.com/nl/nl/all-about-diy/step-by-step-project/zelf-een-werkbank-maken) | NL, DE · gratuit · métrique | Guide sans fiche de débit ; le projet de table de défonceuse a une liste de pièces complète | Ouvert |
| [Samuel Mamias](https://www.samuelmamias.com/) | FR · inscription par e-mail · métrique | Plans d'établi et de tréteaux | Ouvert |
| [Bordet — établi MicroJig](https://www.bordet.fr/Files/131539/22857226147902.pdf) | FR · gratuit · métrique | PDF de 9 pages avec étapes et dimensions des pièces | Lu en entier |
| [hausjournal.net](https://www.hausjournal.net/handkreissaege-im-tisch-einbauen) | DE · gratuit | Méthode et sécurité pour une scie circulaire (EN: circular saw · NL: cirkelzaag) portative encastrée dans une table | Ouvert |
| Dessins Hornbach, GAMMA, Praxis | NL · gratuit · métrique | Meubles de jardin et en bois d'échafaudage ; aucun établi trouvé | Non ouvert |

Les places de marché payantes (Etsy, Gumroad) vendent des plans PDF pour quelques euros, souvent
générés à partir de la CAO, certains étant déclarés comme générés par IA. Deux gros lots de « milliers
de plans », l'un anglais et l'autre néerlandais, ont mauvaise réputation ou des prix incohérents ;
mieux vaut les éviter.

## Modèles les plus utiles pour l'établi

| # | Modèle | Dimensions et matériaux | Idée à reprendre | État |
|---|---|---|---|---|
| 1 | [Basic Mobile Workbench](https://theweekendwoodworker.com/tww-bmw-org-ty) | Dans le PDF | Référence pour débutant ; une édition métrique existe | Page ouverte |
| 2 | [Établi mobile Simpson à tiroirs](https://blog.strongtie.com/build-diy-mobile-workbench/) | Plateau 1270×1016 mm ; quatre panneaux de contreplaqué (EN: plywood · NL: multiplex) de 19 mm ; roulettes à frein (EN: locking caster · NL: wiel met rem) de 64 mm | L'emprise au sol la plus proche de ce projet | Ouvert |
| 3 | [Établi mobile Kreg en contreplaqué](https://learn.kregtool.com/plans/mobile-plywood-workbench-with-storage/) | Plateau 2134×864 mm ; deux panneaux de contreplaqué de 19 mm | Construction tout en panneaux, vissée | Ouvert |
| 4 | [Établi mobile pliant Family Handyman](https://www.familyhandyman.com/project/saturday-morning-workshop-folding-mobile-workbench/) | 610×1143×762 mm ouvert, 178 mm plié | Cadres à charnières (EN: hinge · NL: scharnier) qui se replient à plat ; roulettes déportées | Ouvert |
| 5 | [Établi en 2×4 de Matthias Wandel](https://woodgears.ca/workbench/index.html) | Structure en 2×4, plateau fait d'une porte pleine | Construit avec seulement une scie circulaire (EN: circular saw · NL: cirkelzaag) et une perceuse (EN: drill · NL: boormachine) | Ouvert |
| 6 | [Paulk Smart Station](https://tsoproducts.com/project-plans/made-by-ron-paulk/paulk-smart-station-plans/) | Un peu moins de 0,9×1,8 m | Support de scie à onglet (EN: miter stand · NL: afkortzaagtafel), table de sortie et établi de serrage en un seul meuble ; module table de défonceuse | Ouvert |
| 7 | [Stanton Bench Mk III](https://tsoproducts.com/project-plans/made-by-dave-stanton/stanton-bench-plans-mark-iii/) | Non indiqué | Dessins cotés de la grille de trous | Ouvert |
| 8 | [MFT portable 3x3 Custom](https://www.3x3custom.com/tutorials/portable-mft-workbench) | Un panneau de contreplaqué de 19 mm | Trous de 20 mm sur une grille de 96 mm ; charnière pour rail de guidage (EN: guide rail · NL: geleiderail) ; guide (EN: fence · NL: aanslag) | Ouvert |
| 9 | [L'Air du Bois — établi multifonction](https://www.lairdubois.fr/plans/1925-etabli-multifonction.html) | Dans le PDF | Mobile ; scie et défonceuse (EN: router · NL: bovenfrees) sous le plateau ; plateau amovible ; trous de butée ; bilan de l'auteur après trois ans | Ouvert |
| 10 | [L'Air du Bois — établi mobile pas cher](https://www.lairdubois.fr/plans/1431-etabli-mobile-pas-cher-et-facile-a-construire.html) | Fichier SketchUp | Trous de 20 mm au pas de 100 mm | Ouvert |
| 11 | [L'Air du Bois — établi pliant](https://www.lairdubois.fr/plans/2975-etabli-pliant-pour-petit-atelier.html) | Fichier SketchUp | Pliant ; roulettes à la place des pieds | Ouvert |
| 12 | [opmaatzagen — deux établis mobiles](https://www.opmaatzagen.nl/en-nl/diy/projects/two-mobile-workbenches-for-the-garage-by-jochem) | 1200×600×960 mm, contreplaqué bouleau (EN: birch plywood · NL: berken multiplex) | Roues montées sur une tablette qu'un cric losange (EN: scissor jack · NL: schaarkrik) pousse vers le bas ; pieds en contreplaqué lamellé | Ouvert |
| 13 | [Établi Bosch DIY](https://www.bosch-diy.com/nl/nl/all-about-diy/step-by-step-project/zelf-een-werkbank-maken) | Au moins 1600×800 mm ; structure en bois ; plateau en contreplaqué filmé (EN: phenolic · NL: betonplex) ou en panneau lamellé-collé (EN: glued panel · NL: timmerpaneel), recouvert d'isorel (EN: hardboard · NL: hardboard) | Hauteur tirée d'une règle poignet-sol ; roulettes escamotables (EN: lifting casters · NL: hefwielen) à pédale | Ouvert |
| 14 | [Table de défonceuse Bosch DIY](https://www.bosch-diy.com/nl/nl/all-about-diy/step-by-step-project/zelf-een-freestafel-maken) | Plateau 1050×610 mm, contreplaqué bouleau de 18 mm | Plaque d'insertion (EN: insert plate · NL: inlegplaat) affleurante, rails en T (EN: T-track · NL: T-profiel, T-rail), dimensions du guide | Ouvert |
| 15 | [Établi MicroJig Bordet](https://www.bordet.fr/Files/131539/22857226147902.pdf) | Plateau 1140×740 mm ; contreplaqué de 19 mm + MDF de 19 mm | Plateau lamellé ; grille de rainures pour serre-joints (EN: clamp · NL: lijmklem) au pas de 100 mm | Lu en entier |
| 16 | [hausjournal — scie circulaire dans une table](https://www.hausjournal.net/handkreissaege-im-tisch-einbauen) | — | Énonce le minimum : couteau diviseur (EN: riving knife · NL: spouwmes), protège-lame (EN: guard · NL: beschermkap), protection contre le redémarrage, différentiel ; qualifie le montage de « déconseillé » | Ouvert |
| 17 | [woodgears — table de défonceuse et de sciage](https://woodgears.ca/uli/index.html) | Panneau de contreplaqué sur des tréteaux démontables | Scie plongeante (EN: plunge saw · NL: invalzaag) maintenue dans un logement par des cales | Ouvert |
| 18 | [Établi à plateau basculant Family Handyman](https://www.familyhandyman.com/project/how-to-build-a-flip-top-workbench/) | Caissons en contreplaqué de 19 mm | La plateforme de l'outil pivote sur une tige filetée (EN: threaded rod · NL: draadeind) | Ouvert |
| 19 | [Chariot à plateau basculant Saws on Skates](https://sawsonskates.com/how-to-2x4-flip-top-workbench-cart-free-diy-plans/) | Structure en 2×4 | Pivot sur boulon poêlier (EN: carriage bolt · NL: slotbout) avec entretoises en nylon | Ouvert |
| 20 | [Fine Woodworking — roulettes escamotables reliées](https://www.finewoodworking.com/2023/07/10/connect-workbench-casters-for-easier-use) | — | Une cornière en acier (EN: steel angle · NL: hoekprofiel) reliant chaque paire de roulettes empêche la structure de se vriller | Ouvert (accès payant) |
| 21 | [Établi CadQuery sur Codeberg](https://codeberg.org/rgarcia-herrera/workbench) | 910 mm de haut | Le seul établi défini par du code qui ait été trouvé | Ouvert |

Pistes pas encore lues : un établi mobile de L'Air du Bois pour une scie sous table, un poste de scie à
onglet avec des établis roulants sur le même site, et des projets Instructables sur les roulettes
escamotables.

## Modèles de structure pour un dépôt comme celui-ci

| Dépôt | À retenir |
|---|---|
| [dompm/woodworking](https://github.com/dompm/woodworking) | Modèles OpenSCAD qui génèrent dessins, fiches de débit et guides, avec des inventaires d'outils et de gabarits et un fichier pour agents. En pouces, pas de licence |
| [estebanba/design-build-lab](https://github.com/estebanba/design-build-lab) | Un dossier par projet, une bibliothèque de meubles avec le catalogue d'une enseigne allemande, des contrôles. Pas de licence |
| [PhilipMathieu/wood](https://github.com/PhilipMathieu/wood) | Fichier de stock où chaque prix a une date et une source ; contrôles qui renvoient des constats |
| [jackxuhong/woodworking](https://github.com/jackxuhong/woodworking) | Un contre-exemple : des dimensions recopiées à la main d'un fichier à l'autre |
