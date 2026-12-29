<!-- Translation of ai-tooling.md (sha256:5b06d675fa83). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/references/ai-tooling.fr.md`. -->
# Outillage IA : skills, serveurs MCP et applications

[English](ai-tooling.md) · **Français**

Un tour d'horizon, daté du 2026-12-27, de l'outillage pour agents qui pourrait servir à un dépôt de
menuiserie : skills d'agent, serveurs MCP et applications qui génèrent des plans. En bref : rien de
prêt à l'emploi ne convient à des projets métriques, assemblés par vis et approvisionnés dans les
magasins néerlandais, mais il y a beaucoup à en apprendre.

## Ce qui est branché dans ce dépôt

`.mcp.json` déclare deux serveurs. Claude Code demande une approbation la première fois qu'il les voit.

| Serveur | Pourquoi | Notes |
|---|---|---|
| [openscad-mcp](https://github.com/RobertCoop/openscad-mcp) (MIT) | Permet à un agent de rendre et d'inspecter des modèles `.scad` de façon interactive | Figé sur la version 0.6.1. Nécessite qu'OpenSCAD soit installé. La génération elle-même n'en dépend pas |
| [mcp-youtube-transcript](https://github.com/jkawamoto/mcp-youtube-transcript) (MIT) | Beaucoup de modèles d'établi (EN: workbench · NL: werkbank) n'existent qu'en vidéo ; ce serveur lit leurs transcriptions pour la recherche | Figé sur le tag v0.8.5. Lecture seule |

## Examiné et non branché

| Serveur | Verdict |
|---|---|
| [build123d-mcp](https://github.com/pzfreo/build123d-mcp) (Apache-2.0, très actif) | Le serveur de CAO le mieux maintenu parmi ceux trouvés, mais pour une autre pile logicielle. Il exécute du Python écrit par l'agent derrière une liste d'imports autorisés ; sa propre documentation le réserve au développement local |
| [NestingCalc](https://nestingcalc.com/) (hébergé, fermé, sans clé) | Optimiseurs de découpe et calculateurs pour le bois d'œuvre (EN: timber · NL: hout). Pourrait recouper notre propre calepinage ; les dimensions des pièces partiraient chez un tiers. Pour l'essayer : `{"type": "http", "url": "https://mcp.nestingcalc.com/mcp"}` |
| [WoodSketch](https://github.com/FMastro/woodsketch) (Apache-2.0, application locale + CLI) | Recettes de meubles paramétriques avec fiches de débit et fiches de fabrication ; valeurs par défaut américaines, remplaçables par des valeurs métriques. Nécessite l'installation de son application |
| CutPlan, SmartCut (hébergés) | Offres gratuites limitées à un seul outil ou très restreintes. À écarter |
| ShopPrentice Studio (hébergé, OAuth) | Les conceptions restent dans leur compte. Source d'inspiration seulement |
| Passerelles FreeCAD, Blender, SketchUp, Fusion 360, Onshape | Chacune exige une application graphique en cours d'exécution ou un compte dans le cloud. À écarter pour un travail centré sur le code |
| Zoo / KittyCAD | Cloud, facturé à l'usage, destiné aux pièces mécaniques. À écarter |
| Extracteurs de sites marchands | Il existe un serveur pour une enseigne de bricolage allemande et des extracteurs payants pour les chaînes néerlandaises ; aucun ne convient. Il n'y a pas de MCP pour Hornbach NL, GAMMA, Praxis ou Bol.com |

Introuvables : des serveurs MCP pour les essences de bois, les assemblages ou la flèche des poutres
selon les normes européennes.

## Skills dont il vaut la peine de s'inspirer

Les skills de ce dépôt, dans `.agents/skills/`, lui sont propres et sont écrits pour son propre modèle.
Les projets ci-dessous les ont façonnés ; les licences sont indiquées parce que seul le contenu sous
MIT ou Apache-2.0 peut être adapté.

| Projet | Licence | Idée reprise |
|---|---|---|
| [bacarndiaye/woodworking-skill](https://github.com/bacarndiaye/woodworking-skill) | MIT | Champs obligatoires du cahier des charges avant de concevoir ; figer la conception avant de produire le dossier d'atelier ; une liste « à vérifier avant de couper » ; une source de vérité unique ; une liste de contrôle avant livraison |
| [RobertCoop/openscad-mcp `openscad-design`](https://github.com/RobertCoop/openscad-mcp) | MIT | « Les chiffres décident, les images confirment » ; indiquer d'abord les unités, l'orientation et l'origine ; un contrôle qui n'a pas tourné n'est pas un contrôle réussi |
| [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | MIT | Un dessin est un script placé à côté du modèle, dont il importe les constantes ; détection des annotations qui se chevauchent |
| [alicanrowe/hardwood-furniture-cad](https://github.com/alicanrowe/hardwood-furniture-cad) | MIT | Un profil d'atelier : dimensionner les assemblages selon les outils possédés ; signaler les dessins qui ne correspondent plus au modèle |
| [joachimpomme-ctrl/Skills `l-etabli`](https://github.com/joachimpomme-ctrl/Skills) (en français) | MIT | Contrôles de flèche avec des valeurs de rigidité normatives et le fluage ; chaque valeur porte sa provenance |
| [aki77/skills `diy-drawing`](https://github.com/aki77/skills) | MIT dans le skill, pas de licence au niveau du dépôt | Ne jamais laisser le modèle produire des coordonnées de dessin brutes ; garder les constantes du stock des magasins dans un seul fichier de référence |
| [ShopPrentice](https://github.com/ShopPrentice/shopprentice) | MIT | Pages de référence par assemblage et par type de meuble |
| [lukapiskorec/craftbot](https://github.com/lukapiskorec/craftbot) | spécifique | Lire le stock du fournisseur avant de dimensionner les pièces |
| [PhilipMathieu/wood](https://github.com/PhilipMathieu/wood) | aucune — idées seulement | Prix avec date et source ; un prix sans date est une erreur ; les contrôles renvoient des constats et ne lèvent jamais d'exception |

Ne rien copier depuis : `flowful-ai/cad-skill` (licence non commerciale), les outils sous GPL ou AGPL
comme OpenCutList, opcut, CADAM et draftwright (appeler un outil GPL en ligne de commande est
acceptable ; intégrer son code ne l'est pas), ni les dépôts sans licence.

## Applications qui génèrent des plans

| Application | Sortie | Usage ici |
|---|---|---|
| [WoodSketch](https://woodsketch.net) | Fiche de débit, plans de découpe, liste d'achats, fiches de fabrication à partir d'une recette JSON | Un second avis possible |
| [nurb](https://github.com/Shpigford/nurb) | Application de bureau qui conçoit pour « les outils que vous possédez » | Inspiration pour le profil d'outils |
| [OpenCutList](https://github.com/lairdubois/lairdubois-opencutlist-sketchup-extension) | Fiches de débit pour SketchUp (GPL) | La disposition des colonnes de son CSV est une bonne cible d'échange |
| Zoo Text-to-CAD, CADAM, TimberLab, CutPlan | Divers | Sans utilité pour ce dépôt |

## Manques que ce dépôt doit combler lui-même

1. Un catalogue du stock néerlandais avec la provenance datée des prix — aucune enseigne n'offre
   d'API, les prix sont donc lus par une personne ou un agent, puis confirmés.
2. Des dessins d'assemblage de meubles : vues à plusieurs pièces, numéros de pièces, vues éclatées,
   une feuille par pièce.
3. Des assemblages vissés en bois de construction : plans de vissage avec les vis à bois
   (EN: wood screw · NL: houtschroef), avant-trous, listes de quincaillerie.
4. Des contrôles propres à l'établi : déformation en parallélogramme, charge sur les roulettes
   (EN: caster · NL: wiel), basculement avec un étau (EN: vise · NL: bankschroef) en porte-à-faux,
   flèche du plateau.
5. Une planification qui tient compte des outils, à partir de l'inventaire, y compris l'ordre des
   coupes à la scie circulaire (EN: circular saw · NL: cirkelzaag).
6. Un optimiseur combiné pour les planches (EN: board · NL: plank) et les panneaux
   (EN: sheet · NL: plaatmateriaal), avec réemploi des chutes.
7. Des étapes de montage reliées au modèle.
