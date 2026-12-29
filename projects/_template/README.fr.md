<!-- Translation of README.md (sha256:31591eca04c4). English is the source: edit it first, then update this file and run `mise run translations --stamp projects/_template/README.fr.md`. -->
# Projet modèle — cadre d'exemple

[English](README.md) · **Français**

Le point de départ d'un nouveau projet, et le test de bon fonctionnement de la chaîne d'outils. C'est
une petite table : quatre pieds, des traverses, une tablette basse entaillée et un plateau débordant.
Elle montre comment une conception s'écrit ; ce n'est pas un meuble fini.

| Fichier | Rôle |
|---|---|
| [spec.fr.md](spec.fr.md) | Cahier des charges vide, à remplir avec le skill `project-spec` |
| [model/design.py](model/design.py) | La conception d'exemple : paramètres, pièces, placement |
| [plans/](plans/README.fr.md) | Le dossier de plans généré pour l'exemple |

Pour essayer :

```sh
mise run build _template     # regenerate plans/
mise run preview _template   # PNG previews in build/_template/
```

Modifier ensuite `WIDTH` ou `HEIGHT` en haut de `model/design.py` et relancer la génération : la fiche
de débit, la liste d'achats et tous les dessins suivent.

Pour démarrer un vrai projet, utiliser le skill `new-project` ou copier ce dossier (sans `plans/`).
