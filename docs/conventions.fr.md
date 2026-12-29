<!-- Translation of conventions.md (sha256:fc1c5790ed15). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/conventions.fr.md`. -->
# Conventions

[English](conventions.md) · **Français**

Comment s'écrivent les modèles et ce que contient un dossier de plans.

## Unités et axes

- Des millimètres partout. Ni pouces ni centimètres, dans le code comme dans le texte.
- **X** = largeur, de gauche à droite quand on fait face à l'avant. **Y** = profondeur, de l'avant vers
  l'arrière. **Z** = hauteur, du sol vers le haut. L'origine est le coin avant gauche bas du châssis.

## Pièces

Une pièce est une boîte alignée sur les axes, débitée dans un seul article du catalogue.

- `length` suit `axis`, `width` suit `wide`, et l'épaisseur suit l'axe restant.
- `at` est le coin minimal de la boîte (plus petits x, y, z), quelle que soit l'orientation.
- `Board(name, stock, length)` est une planche (EN: board · NL: plank). Sa largeur et son épaisseur
  viennent de la section du catalogue. Par défaut elle est couchée le long de X, sur chant
  (`wide="z"`) ; une planche verticale (`axis="z"`) prend par défaut `wide="y"`.
- `Panel(name, stock, (length, width))` est un panneau (EN: panel, sheet · NL: plaat) débité dans une
  plaque. Son épaisseur vient de la plaque et il est posé à plat par défaut.
- Un signe moins en tête (`axis="-x"`, `wide="-y"`) retourne la pièce : son origine locale est du côté
  haut de l'axe. Il sert à placer une copie en miroir d'une pièce percée, pour que les deux copies
  restent une seule ligne de la fiche de débit.
- `Hole(x, y, d)` : `x` le long de la longueur depuis l'origine (négatif = depuis l'autre bout), `y` en
  travers depuis le chant de référence (omis = centré). `face="edge"` perce à travers la largeur au
  lieu de l'épaisseur. `depth` en fait un trou borgne.
- `Notch(x, length, depth, side)` : une entaille rectangulaire prise dans un chant long,
  `side="near"` (largeur 0) ou `"far"`.
- `Cutout(x, y, length, width)` : une ouverture rectangulaire à l'intérieur d'une pièce, sur toute son
  épaisseur ; `x`, `y` est son coin le plus proche de l'origine de la pièce.

Deux choses dans un modèle ne sont pas des pièces :

- `Design.ground` est le Z du sol. Le définir quand le bois commence au-dessus du sol, sur des
  roulettes (EN: casters · NL: wielen) ou des pieds : la hauteur dans le rapport et sur les vues de
  face et de côté est alors mesurée depuis le sol.
- `Fixture(name, at, size)` est un article acheté, montré comme une simple boîte grise dans les vues et
  les rendus, pour qu'une roulette ou un étau (EN: vise · NL: bankschroef) se voie en place. Il n'est
  pas débité, pas compté dans les listes et pas vérifié pour les collisions ; ce qui est acheté figure
  dans `Design.hardware`.

`Hardware(key, qty)` compte des unités du catalogue : les vis (EN: screws · NL: schroeven) se vendent à
la boîte, une boîte vaut donc `qty=1` et le nombre de vis utilisées va dans la note.

`Text("leg", fr="pied")` est un texte avec sa version française. L'utiliser pour tout ce que le dossier
de plans imprime : le titre du modèle, les noms de pièces, les notes de pièces, les notes de
quincaillerie et `Design.notes`. Il se comporte comme la chaîne anglaise, les pièces se regroupent
donc toujours par nom.

Limites du modèle actuel, à garder en tête :

- Les pièces sont rectangulaires. Écharpes en biais, courbes et chanfreins ne peuvent pas encore être
  modélisés.
- Une entaille traverse toujours toute l'épaisseur. Les mi-bois ne sont pas modélisés.
- Les vues d'ensemble montrent chaque pièce comme un simple rectangle ; trous, entailles et ouvertures
  apparaissent sur les feuilles de pièces.
- Le nombre de panneaux de la liste d'achats vient d'un calepinage simple, sans garantie de minimum.

## Matériaux

Le `stock` de chaque pièce est une clé de `catalog/stock.yaml`. Les clés se lisent
`matériau-épaisseur×largeur` pour les planches (`vuren-44x94`) et `matériau-épaisseur` pour les
panneaux (`plywood-pine-18`). Ajouter l'article au catalogue, avec une offre datée, avant de l'utiliser
dans un modèle.

## Numéros de la fiche de débit

Les pièces qui sont le même morceau de bois (même nom, même matériau, mêmes dimensions, mêmes trous et
entailles) partagent un numéro. Les numéros suivent l'ordre de première apparition des pièces dans
`design.py` : y mettre les pièces de structure en premier.

## Surcotes

- **Trait de scie** (EN: kerf · NL: zaagsnede) : 3 mm par coupe (`Design.kerf`).
- **Recoupe d'extrémité :** 10 mm par planche achetée, pour remettre d'équerre un bout brut
  (`Design.end_trim`).
- Les longueurs de planches de la liste d'achats comprennent les deux. Les dimensions des pièces sont
  toujours des cotes finies.

## Acheter le bois

- **Un seul fournisseur pour le bois.** Toutes les planches et tous les panneaux d'un projet
  s'achètent chez un seul fournisseur : le bois fait une seule commande ou un seul trajet. La liste
  d'achats les chiffre chez `Design.wood_supplier` ou, s'il n'est pas renseigné, chez le fournisseur
  du catalogue le moins cher qui les vend tous, et elle compare la même liste chez chaque
  fournisseur. La quincaillerie peut venir d'ailleurs.
- **Le prix affiché décide.** Un prix avec la carte de fidélité gratuite d'un magasin (`card_price`
  dans le catalogue) figure à côté du prix affiché ; il ne choisit pas le fournisseur, car ces prix
  sont souvent temporaires.
- **À coût égal, on achète la planche la plus courte :** elle est plus facile à rapporter.

## Dossier de plans

`mise run build <project>` écrit `projects/<project>/plans/` :

| Fichier | Contenu |
|---|---|
| `README.md`, `README.fr.md` | Page d'index avec rendus, vues et liens, en anglais et en français |
| `hero.png`, `exploded.png` | Rendus 3D, assemblé et éclaté |
| `views/front.svg`, `side.svg`, `top.svg` | Vues d'ensemble avec les cotes hors tout et les cotes choisies |
| `parts/NN-name.svg` | Une feuille par numéro de la fiche de débit : contour, trous, entailles, cotes en chaîne |
| `cutlist.md`, `cutlist.fr.md` | Numéro, nom, quantité, longueur, largeur, épaisseur, matériau |
| `cutlist.csv` | La même liste sous forme de données, en anglais |
| `bom.md`, `bom.fr.md` | Planches par longueur avec un ordre de débit, panneaux, le bois chiffré chez chaque fournisseur, quincaillerie, prix avec source et date ; chaque article nommé en anglais, en français et en néerlandais |
| `model.scad` | Modèle 3D ; l'ouvrir dans OpenSCAD et utiliser le Customizer pour l'éclater ou suivre le montage pas à pas |
| `report.json` | Vérifications automatiques et état de la construction |

Encore à venir : des repères de numéros de pièces sur les vues, des pages de montage pas à pas, un plan
de débit des panneaux et un PDF unique à imprimer.

Le format visé reprend la structure des dossiers de plans du commerce : image → vues cotées → vue
éclatée → fiche de débit → un dessin par pièce → étapes de montage
([notes](references/example-plans.fr.md)).

## Vérifications

La construction s'arrête, en n'écrivant que `report.json`, si une vérification signale une erreur :

| Code | Signification |
|---|---|
| `collision` | Deux pièces occupent le même espace (se toucher est admis ; une entaille qui fait la place est admise) |
| `envelope` | Le modèle dépasse `Design.envelope` |
| `too-long` | Une planche est plus longue que la plus grande longueur vendue |
| `too-big-for-sheet` | Un panneau ne tient pas dans sa plaque |
| `hole-outside`, `hole-too-deep`, `notch-outside`, `cutout-outside` | Un usinage sort de sa pièce |
| `ripped-board` (avertissement) | La largeur d'une planche diffère de celle du catalogue : il faut la déligner |
| `untranslated` (avertissement) | Un titre, un nom de pièce ou une note n'a pas de texte français ; les fichiers français l'affichent en anglais |

Ce que les vérifications ne couvrent **pas** encore : la résistance, la rigidité, le basculement, et la
possibilité réelle de monter un assemblage. Ces points sont revus à la main avec la compétence
`design-review`.

## Langues

L'anglais est la langue principale. Le français en est une traduction, tenue à jour avec lui.

- **Un fichier français par document.** `name.md` a `name.fr.md` à côté de lui : `README.md` →
  `README.fr.md`, `spec.md` → `spec.fr.md`. Cela vaut pour tous les documents Markdown du dépôt, sauf
  les instructions pour agents (`AGENTS.md`, `CLAUDE.md`, `.agents/skills/`), que les outils chargent
  par leur nom, et les textes de licence.
- **L'anglais d'abord, le français dans la même modification.** Modifier le fichier anglais, puis
  amener le fichier français au même contenu : mêmes sections dans le même ordre, mêmes tableaux,
  mêmes nombres, mêmes liens. Rien n'est ajouté au fichier français ni omis. Une modification qui ne
  touche qu'un des deux n'est pas terminée.
- **Changement de langue.** La ligne sous le titre relie les deux fichiers : `**English** ·
  [Français](name.fr.md)` dans le fichier anglais, `[English](name.md) · **Français**` dans le
  fichier français.
- **Liens.** Un fichier français pointe vers le fichier français de sa cible (`glossary.fr.md`). Les
  liens vers des dossiers, du code, des dessins et des pages externes sont les mêmes dans les deux.
- **Non traduit.** Le code, les commandes, les chemins de fichiers, les clés du catalogue, les valeurs
  d'état et tout ce qui est entre accents graves restent tels quels, pour qu'une valeur lue par une
  règle ou un script (`approved`, `owned`) ne s'écrive que d'une seule façon.
- **Nombres.** Les valeurs sont les mêmes dans les deux fichiers. Le fichier français les écrit à la
  française : virgule décimale et signe euro après le montant (`€18.15` devient `18,15 €`).
- **Termes en trois langues.** Là où un outil, un matériau ou un élément de quincaillerie est nommé,
  ses termes anglais et néerlandais tirés du [glossaire](glossary.fr.md) suivent immédiatement le
  nom : `scie circulaire (EN: circular saw · NL: cirkelzaag)`. Dans le fichier anglais c'est le terme
  anglais qui vient en premier, suivi des deux autres :
  `circular saw (FR: scie circulaire · NL: cirkelzaag)`. Le faire à la première mention dans chaque
  document et dans tout tableau ou liste qui cite l'article comme entrée ; un tableau avec une colonne
  par langue remplit le même rôle. Ajouter un terme manquant au glossaire avant de l'utiliser. Le
  néerlandais est là parce que les magasins étiquettent leurs rayons en néerlandais.
- **Fichiers générés.** Les fichiers Markdown du dossier de plans sont écrits dans les deux langues
  par la construction. Les textes français des mots propres à un modèle (titre, noms de pièces, notes)
  sont donnés à côté de l'anglais dans `design.py` avec `Text("leg", fr="pied")` ; le catalogue donne à
  chaque article un nom en `en`, `fr` et `nl`. Un texte sans version française est signalé par un
  avertissement `untranslated`. Les dessins, la fiche de débit CSV, le modèle 3D et le rapport de
  vérification portent des nombres et des numéros de pièces et n'existent qu'une fois, en anglais.

`mise run translations` vérifie que chaque document a son fichier français, que le fichier français a
été mis à jour depuis la dernière modification du fichier anglais, et que les deux ont les mêmes
titres, tableaux et blocs de code. Il ne peut pas juger la formulation. Après avoir mis un fichier
français à jour, l'enregistrer avec `mise run translations --stamp <file.fr.md>` : cela inscrit une
empreinte du fichier anglais sur la première ligne du fichier français. Ne jamais tamponner un fichier
qui n'a pas réellement été mis à jour.

## Rédaction

- Des mots simples. Les langues et les termes à ajouter sont traités dans la section ci-dessus.
- Dire d'où vient un nombre quand il n'est pas généré : une page de magasin avec une date, une source
  citée, ou « estimation ».
- Ne jamais copier de dessins, de photos ou de textes de plans de tiers ; mettre un lien.
