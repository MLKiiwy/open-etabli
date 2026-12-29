<!-- Translation of README.md (sha256:0c737ac754fe). English is the source: edit it first, then update this file and run `mise run translations --stamp README.fr.md`. -->
# open-etabli

[English](README.md) · **Français**

Des plans ouverts et paramétriques pour des projets de menuiserie à faire soi-même, à commencer par un
établi mobile (EN: mobile workbench · NL: werkbank).

Chaque projet est conçu pour être :

- **construit avec ce qui se vend en magasin** : des sections de résineux raboté (EN: planed softwood
  · NL: geschaafd naaldhout) et des panneaux (EN: sheet goods · NL: plaatmateriaal) vendus par les
  magasins de bricolage et les négoces de bois ordinaires (le catalogue vise la région du grand
  Amsterdam, mais ces sections sont courantes dans toute l'Europe) ;
- **assemblé avec des vis** (EN: screws · NL: schroeven) et le petit jeu d'outils qu'un débutant
  possède probablement ;
- **défini par du code** : un fichier Python décrit les pièces ; la fiche de débit, la liste d'achats,
  les dessins cotés et les rendus 3D en sont générés, et ne peuvent donc pas diverger.

## Projets

| Projet | État | Description |
|---|---|---|
| [workbench](projects/workbench/) | Modélisé, en revue de conception | Établi mobile sur roulettes à frein (EN: locking casters · NL: wielen met rem) pour un espace de travail extérieur couvert |

## Fonctionnement

```
projects/<name>/spec.md            ce que l'objet doit faire (convenu en premier)
projects/<name>/model/design.py    les pièces, sous forme de simples données
        │  mise run build <name>
        ▼
projects/<name>/plans/
    README.md                      page d'index ; chaque .md existe aussi en français, en .fr.md
    cutlist.md / cutlist.csv       chaque pièce : numéro, longueur, largeur, épaisseur, matériau
    bom.md                         quoi acheter : planches par longueur, panneaux, quincaillerie, coût
    views/*.svg                    vues de face, de côté et de dessus, cotées
    parts/*.svg                    un dessin coté par pièce, avec la position des trous
    model.scad                     modèle 3D pour OpenSCAD
    hero.png / exploded.png        rendus
    report.json                    vérifications automatiques (collisions, encombrement, matériau)
```

Le modèle est volontairement simple : en menuiserie les pièces sont presque toutes rectangulaires, une
pièce est donc une boîte avec une référence de matériau, une position et, au besoin, des trous et des
entailles. [OpenSCAD](https://openscad.org) ne sert qu'à produire les images 3D. Les raisons de ce
choix d'outils, face aux autres possibilités, sont exposées dans
[docs/references/cad-options.fr.md](docs/references/cad-options.fr.md).

## Démarrage rapide

```sh
# après avoir cloné ce dépôt :
scripts/install.sh           # installe les outils avec mise + Homebrew, peut être relancé sans risque
mise run build _template     # construit le châssis d'exemple dans projects/_template/plans/
```

Prérequis : macOS ou Linux, [mise](https://mise.jdx.dev). Sur macOS le script passe par Homebrew pour
OpenSCAD et poppler ; sur Linux il indique les paquets à installer.

## Documentation

| Sujet | Où |
|---|---|
| Outils : ce qui est possédé, à quoi sert chaque outil, ce dont un débutant a vraiment besoin | [docs/workshop/](docs/workshop/) |
| Bois, panneaux, quincaillerie, fournisseurs | [docs/materials/](docs/materials/) |
| Glossaire anglais / français / néerlandais | [docs/glossary.fr.md](docs/glossary.fr.md) |
| Unités, axes, numérotation des pièces, format du dossier de plans, langues | [docs/conventions.fr.md](docs/conventions.fr.md) |
| Recherches : sources de plans, options de CAO, outils d'IA | [docs/references/](docs/references/) |

## Langues

L'anglais est la langue principale. Chaque document a sa traduction française à côté de lui, sous le
même nom avec `.fr.md`, et les deux sont tenus à jour ensemble ; les dossiers de plans sont générés
dans les deux langues. Les outils, les matériaux et la quincaillerie sont nommés avec leurs termes
anglais et néerlandais à côté du terme français, parce que les magasins étiquettent leurs rayons en
néerlandais. La règle se trouve dans [docs/conventions.fr.md](docs/conventions.fr.md#langues) ;
`mise run translations` la vérifie.

## Travailler avec des agents d'IA

Le dépôt est préparé pour les agents de programmation : [AGENTS.md](AGENTS.md) contient les règles, et
[.agents/skills/](.agents/skills/) les compétences propres à chaque tâche (entretien de cahier des
charges, modélisation, dossier de plans, approvisionnement, revue de conception). Claude Code les
charge par `CLAUDE.md` et `.claude/skills/`. Ces fichiers d'instructions n'existent qu'en anglais.

## Sécurité

Ce sont des plans d'amateur, partagés tels quels, sans aucune garantie. Les outils électriques
blessent. Lire la notice de chaque outil utilisé, laisser les protections en place, porter des
protections pour les yeux, les oreilles et contre la poussière, et ne pas utiliser un outil d'une
manière que son fabricant interdit. Si une étape paraît dangereuse, s'arrêter et chercher une autre
façon de faire.

## Licence

- Code : [MIT](LICENSE)
- Plans, dessins et documentation : [CC BY-SA 4.0](LICENSE-PLANS)

Les plans de tiers cités dans la documentation restent la propriété de leurs auteurs ; ils sont
référencés par un lien, jamais copiés.
