<!-- Translation of cad-options.md (sha256:847849199c99). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/references/cad-options.fr.md`. -->
# Options de CAO, et pourquoi cette pile logicielle

[English](cad-options.md) · **Français**

Recherche du 2026-12-27 sur la façon de produire des plans de menuiserie à partir de code. L'exigence :
un agent ou une personne modifie un fichier texte, et des scripts génèrent — sans interface graphique —
une image 3D, des vues cotées, une vue éclatée, une fiche de débit, un dessin par pièce et une liste
d'achats, le tout sous forme de fichiers dont les différences se lisent bien dans git.

## Décision

**Un modèle fondé sur les données, en Python, où OpenSCAD ne sert qu'au rendu 3D.**

Les pièces sont déclarées comme de simples données (stock, longueur, position, trous, entailles). La
bibliothèque propre au dépôt, `woodkit`, génère la fiche de débit, la liste d'achats et les dessins
SVG cotés directement à partir de ces données, et écrit un fichier `.scad` qu'OpenSCAD transforme en
images.

Raisons :

- Les pièces de menuiserie sont ici presque toutes rectangulaires ; un noyau de CAO n'est donc pas
  nécessaire pour les sorties qui comptent le plus (fiche de débit, dessins).
- La source reste lisible pour quelqu'un qui n'utilise pas la CAO : une liste de planches
  (EN: board · NL: plank) avec des nombres.
- OpenSCAD rend un PNG en ligne de commande en quelques secondes, et son application offre des
  curseurs pour éclater le modèle.
- Chaque exemple réel trouvé associe un modeleur à sa propre couche de scripts pour les fiches de
  débit et les dessins ; aucun ne repose sur un seul outil.

Coût : le dépôt doit entretenir son générateur de dessins, et les pièces non rectangulaires demandent
une prise en charge explicite. Un export vers un noyau de CAO (pour des fichiers STEP ou des pièces en
biais) pourra être ajouté plus tard par-dessus les mêmes données.

## Constats qui ont conduit à ce choix

| Constat | Source |
|---|---|
| OpenSCAD n'a pas d'annotations de cotes, et `projection()` aplatit un modèle en un seul contour fusionné ; il ne peut donc pas produire de vues vectorielles cotées. Confirmé par un essai local | [notes de DraftSCAD](https://github.com/CameronBrooks11/DraftSCAD/blob/main/docs/getting-started.md) |
| La version stable d'OpenSCAD est toujours la 2021.01 ; le travail en cours est publié sous forme de snapshots. Sur macOS, le cask Homebrew ordinaire est désactivé ; `openscad@snapshot` est celui qui fonctionne | [versions](https://github.com/openscad/openscad/releases), [cask](https://formulae.brew.sh/cask/openscad@snapshot) |
| OpenSCAD exporte en PNG, SVG, DXF, PDF, STL et 3MF depuis la ligne de commande, avec caméra, remplacement de paramètres et animation ; ni STEP ni glTF | [manuel de la ligne de commande](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Using_OpenSCAD_in_a_command_line_environment) |
| build123d dispose d'une vraie filière de dessin (vues à arêtes cachées, lignes de cote, SVG/DXF, STEP), mais son API a beaucoup changé avec la version 0.15, et il n'a pas de sortie matricielle intégrée | [notes de version](https://github.com/build123d/build123d/releases), [tutoriel de dessin](https://github.com/build123d/build123d/blob/main/docs/tutorials/bracket_drawing.rst) |
| FreeCAD ne sait toujours pas exporter proprement des pages TechDraw sans l'interface graphique | [ticket 5710](https://github.com/FreeCAD/FreeCAD/issues/5710) |
| Dans un banc d'essai, les modèles de langage ont écrit de l'OpenSCAD valide de façon plus fiable que du CadQuery ; build123d n'a pas été testé | [P3D-Bench](https://arxiv.org/html/2606.11152v2) |
| mise n'a de paquet ni pour OpenSCAD ni pour FreeCAD ; il en a pour python, uv, resvg et typst | [registre de mise](https://github.com/jdx/mise/tree/main/registry) |

## Les options comparées

Les notes, de 1 (faible) à 5 (bon), sont le jugement de l'auteur de la recherche à partir des
éléments réunis, pas des mesures.

| Option | Écrite de façon fiable par un agent | 2D coté | Vue éclatée | Fiche de débit | Image sans interface graphique | Lisible pour un débutant | Échange de fichiers (STEP…) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Modèle fondé sur les données + rendu OpenSCAD** | 5 | 4 | 4 | 5 | 4 | 5 | 3 | **Retenue** |
| OpenSCAD seul (+ BOSL2) | 5 | 2 | 3 | 3 | 5 | 5 | 2 | Simple, mais les dessins ne sont que matriciels |
| build123d (Python, noyau de CAO) | 3 | 4 | 4 | 4 | 3 | 3 | 5 | Second choix ; le meilleur pour les pièces en biais et le STEP |
| CadQuery | 4 | 2 | 3 | 4 | 4 | 3 | 5 | Stable, mais pas d'API de cotation dans le cœur |
| FreeCAD scripté + atelier Woodworking | 3 | 3 | 3 | 4 | 2 | 2 | 5 | Bon comme outil graphique, médiocre pour les scripts |
| SketchUp + OpenCutList | 1 | 4 | 3 | 5 | 1 | 4 | 3 | Le standard des amateurs, mais ce n'est pas du code et il ne tourne pas sans interface ; les extensions exigent l'offre payante Pro |
| Blender (comme moteur de rendu) | 4 | 1 | 4 | 2 | 5 | 2 | 3 | Utile seulement pour de beaux rendus |
| JSCAD / Replicad | 3 | 1 | 3 | 3 | 2 | 3 | 3 | Aucun avantage ici |

Écartés : Zoo KCL (API hébergée), Onshape (cloud, pas git), Maker.js (2D seulement) et plusieurs
projets abandonnés (Fornjot, CADmium, CadHub).

## Exemples à étudier

| Dépôt | Ce qu'il montre |
|---|---|
| [dompm/woodworking](https://github.com/dompm/woodworking) | Modèles OpenSCAD → PNG orthographiques et éclatés, fiches de débit, guides. Pas de licence |
| [fxdave/woodworkers-lib](https://github.com/fxdave/woodworkers-lib) | Panneaux (EN: panel · NL: plaatmateriaal) OpenSCAD qui impriment leur propre fiche de débit |
| [CameronBrooks11/tiny-house-scad](https://github.com/CameronBrooks11/tiny-house-scad) | Fiche de débit et liste d'achats à partir des `echo` d'OpenSCAD |
| [jtgcyber/home-diy-skills](https://github.com/jtgcyber/home-diy-skills) | build123d « à partir de boîtes », avec son propre kit de dessin SVG sans dépendance |
| [PhilipMathieu/wood](https://github.com/PhilipMathieu/wood) | L'architecture la plus proche : pièces avec métadonnées de débit, fichier de stock avec prix datés, optimiseurs 1D et 2D, contrôles. Pas de licence |
| [slippylabs/woodworking.slippylabs.com](https://github.com/slippylabs/woodworking.slippylabs.com) | Plans paramétriques en JavaScript avec vues SVG et calepinage des planches. Pas de licence |
| [Sunwood-ai-labs/cad-agent-sandbox](https://github.com/Sunwood-ai-labs/cad-agent-sandbox) | Le même placard construit par un agent dans quatre outils de CAO, avec notation |
| Hacker News, « CAD for woodworking with LLM support? » | [Discussion](https://news.ycombinator.com/item?id=50067325) : pas de consensus sur un outil ; les dessins d'atelier comptent plus que les rendus |

Les dépôts sans licence ne sont étudiés que pour leur structure ; aucun code n'en est copié.

## Si le choix doit être réexaminé

Signes que le modèle fondé sur les données ne suffit plus : beaucoup de pièces en biais ou courbes, des
assemblages qui demandent des contrôles d'interférence exacts, ou le besoin d'échanger des fichiers
STEP. L'étape suivante serait alors un export build123d alimenté par les mêmes données de pièces, pas
une réécriture.
