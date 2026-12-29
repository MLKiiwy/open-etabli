<!-- Translation of lumber-and-sheets.md (sha256:a98920965b0c). English is the source: edit it first, then update this file and run `mise run translations --stamp docs/materials/lumber-and-sheets.fr.md`. -->
# Bois d'œuvre et panneaux

[English](lumber-and-sheets.md) · **Français**

Ce que les magasins de bricolage et les négociants en bois néerlandais ont réellement en stock, et ce qui
convient à un projet qui vit dehors sous un abri. La version lisible par machine, avec les prix, est
[catalog/stock.yaml](../../catalog/stock.yaml) ; cette page l'explique. Prix et stocks ont été relevés le
2026-12-27 et le 2026-12-29 ; les articles marqués *non vérifié* viennent de résultats de recherche, la page de la
boutique n'ayant pas pu être ouverte.

## Résineux raboté

Le bois de structure courant est l'épicéa raboté (EN: planed spruce · NL: vuren geschaafd). Les
dimensions sur l'étiquette sont les dimensions réelles, finies, en millimètres.

| Section (mm) | Usage courant | Longueurs vues (mm) | Prix vu |
|---|---|---|---|
| 18×44, 18×69, 18×94 | Tasseaux, habillage, lattes | 2100 | 1,85 € / 2,48 € / 4,16 € |
| 18×119, 18×144, 18×196 | Planches, étagères, bardage | 2100 | 5,99 € / 6,93 € / 12,49 € |
| 27×44 | Tasseaux légers | 2700 | 3,29 € |
| 44×44 | Cadres légers, tasseaux de support | 2100, 2400, 2700, 3600 | 4,00 € (2700) |
| **44×69** | Cadres, traverses | 2100, 2400, 2700, 3000, 3600 | 4,85 € (2700), 5,40 € (3000) |
| **44×94** | Pieds, traverses, entretoises | 2100, 2400, 2700, 3000, 3600, 4500 | 7,20 € (2700) ; 2,67 € le mètre à toutes les longueurs |
| **44×144** | Poutres, traverses hautes | 3000, 3600, 4200 | 12,49 € (3000) |
| **38×89** (CLS / SLS) | Section d'ossature la moins chère, arêtes arrondies | 2700, 4200 | 6,05 € (2700) |
| 59×156, 69×94, 69×169 | Poteaux et poutres de forte section | 2700–3000 | 17–26 € |

Les prix ci-dessus sont ceux de Hornbach, lus sur ses pages produit. Le même 44×94 en 2700 mm coûte
20,40 € chez Praxis (page produit lue) et 19,99 € chez GAMMA, ou 10,19 € avec la carte de fidélité
gratuite de GAMMA (résultats de recherche seulement, non vérifié). Praxis n'a le 44×94 qu'en 2100 et
2700 mm. Hornbach range ses sections de 44 mm avec les poutres (NL: balken), pas avec le bois raboté.

Notes de conception :

- **Concevoir autour de 44×69, 44×94, 44×144 et 38×89.** Ces sections sont en stock partout, à des prix
  raisonnables. Certaines sections intermédiaires (44×119, 33×69) étaient affichées à des prix sans
  commune mesure.
- **Les poteaux carrés** (EN: posts · NL: palen ; 69×69, 70×70, 90×90) et **le douglas / le mélèze** (EN:
  Douglas fir / larch · NL: douglas / lariks) se vendent dans la gamme bois de jardin, pas avec
  l'épicéa raboté. Voir [Épicéa ou douglas ?](#épicéa-ou-douglas-) plus bas.
- **Les longueurs** suivent une série : 2100, 2400, 2700, 3000, 3600 mm dans une enseigne ; 2100, 2400,
  2700, 3000, 3300, 3900 mm dans une autre. La tolérance de longueur est d'environ −10 / +5 mm, et les
  bouts ne sont pas d'équerre : prévoir une coupe d'équerrage par planche.
- **Les plans nord-américains en 2×4** utilisent une section de 38×89 mm : ils se transposent donc
  directement en CLS 38×89. Ils doivent être redimensionnés pour du bois de 44 mm.
- Le résineux de magasin est souvent encore humide. Le laisser reposer à plat quelques jours là où il
  sera utilisé, et choisir en magasin des planches droites en visant le long de chacune.

## Épicéa ou douglas ?

Les ossatures de ce dépôt sont en épicéa raboté. Le douglas cultivé en Europe est la proposition
habituelle pour l'extérieur, et le mélèze le troisième candidat. Comparaison pour une ossature qui vit
dehors sous un toit (chiffres tirés des sources en fin de page ; rien ici n'est une mesure du bois en
rayon) :

| | Épicéa raboté | Douglas européen | Mélèze |
|---|---|---|---|
| Durabilité du bois de cœur (EN 350 : 1 la meilleure, 5 la moins bonne) | 4 | 3–4 | 3–4 |
| Aubier | Compté comme le bois de cœur | Non durable ; le bois du commerce en contient | Non durable |
| Masse volumique à environ 12 % d'humidité | Environ 460 kg/m³ | 510–530 kg/m³ | 590–600 kg/m³ |
| Classe de résistance une fois classé | C18 ou C24 | C18 ou C22 | C18 ou C24 |
| Dureté de la face (Janka) | 1570 N | 2940 N | Non trouvée |
| Vissage | Bon | Bon, mais il fend : pré-percer | Moyen ; fend |
| Finition | Bonne | Moyenne : dégraisser d'abord, la résine peut ressortir plus tard | Bonne ; la résine décolle la peinture par temps chaud |
| Comment il se vend | Séché en séchoir, raboté quatre faces, sections réelles (44×69, 44×94 …), dans toutes les enseignes | En bois de jardin, souvent frais ou séché à l'air, surtout brut de sciage fin. Raboté en 45×70 et 45×120 dans les enseignes ; pas de 45×95 raboté trouvé | Non recherché |
| Après l'achat | Peu de mouvement | Continue de sécher : fentes en bout, retrait, vrillage possible. Un 45×90 nominal mesurait 43×85 chez un marchand | Risque de déformation |
| Vis | Zinguées ou revêtues suffisent dans un bois sec | Bois plus acide ; les marchands conseillent l'inox, qui évite aussi les taches noires | Inox conseillé |
| Prix près de 44×94 | 2,67 € le mètre | 45×70 : 3,54 € le mètre ; 45×120 : 7,65 € le mètre ; 45×90 nominal, séché à l'air : 6,23 € le mètre chez un marchand en ligne de bois de jardin | Non recherché |

Ce que cela veut dire pour un projet ici :

- **Sous un toit, l'épicéa est assez durable.** À l'abri de la pluie et hors du sol, c'est la classe
  d'emploi 2, où toutes les classes de durabilité sont admises. La meilleure classe du douglas ne
  compte que là où la pluie ou les éclaboussures atteignent le bois.
- **L'épicéa est la section autour de laquelle les plans sont dessinés.** Il se vend sec, raboté et à
  la cote dans toutes les enseignes : une pièce peut s'acheter partout. Le douglas raboté le plus
  proche est plus mince et plus étroit que son étiquette, et il bouge encore une fois vissé ; il
  faudrait redessiner le projet autour de la section mesurée.
- **Le douglas est plus dur et 10–15 % plus dense,** ce qui convient à un établi, mais sa résistance
  classée est à peu près la même, il coûte environ le double, il fend au vissage sans avant-trou, et
  il demande des vis inox.
- **Ce que l'épicéa demande en échange :** une finition sur toutes les faces, le bois de bout
  étanché, et ne pas rester sur un sol mouillé.
- **Le douglas est le meilleur choix** pour une pièce qui reste sous la pluie, ou quand on veut sa
  couleur.

## Panneaux

Panneaux (EN: sheet goods · NL: plaatmateriaal) : le format courant est 2440×1220 mm ; certains produits
existent en 2500×1250 ou 2500×1220, et de petits panneaux « handy » en 1220×610.

| Matériau (EN) | FR | NL | Format et prix vus | Dehors sous abri |
|---|---|---|---|---|
| Pine construction plywood | contreplaqué pin | elliotis pine constructieplaat | 2440×1220 : 9 mm 18,38 €, 18 mm 31,45 €. Le panneau de 18 mm a une rainure et une languette sur ses deux longs côtés | Bon rapport qualité-prix ; la page indique un usage extérieur mais aucune classe de collage. Sceller les chants, finir toutes les faces |
| Underlayment (tongue and groove) | panneau de sous-couche (rainure et languette) | underlayment | 2440×1220, 18 mm 52,74 € | Bonne âme cachée pour un plateau contrecollé |
| Film-faced plywood | contreplaqué filmé | betonplex | 2500×1250, 12 mm 57,49 € | Meilleure résistance aux intempéries ; faces dures et glissantes |
| Okoumé plywood, primed | contreplaqué okoumé apprêté | okoumé multiplex gegrond | 2500×1220, 18 mm 159,00 € | Fait pour la menuiserie extérieure ; cher |
| Birch plywood | contreplaqué bouleau | berken multiplex | portions de panneau chez les négociants en bois ; pas de prix trouvé en 18 mm | Bon plateau s'il est à collage extérieur ; sceller les chants |
| OSB-3 | OSB 3 | OSB-3 | 2440×1220 : 11 mm 18,55 €, 18 mm 24,95 € | Étagères et panneaux cachés seulement ; les chants gonflent |
| MDF | MDF | MDF | 2440×1220, 18 mm 29,49 € | Non. Ne résiste pas à l'humidité |
| MDF, moisture-resistant | MDF hydrofuge | MDF vochtwerend | 2440×1220, 12 mm 53,10 € | Pour les intérieurs humides, pas pour l'extérieur |
| Chipboard | aggloméré | spaanplaat | 2500×1250, 10 mm 16,98 € | Non |
| Hardboard | isorel | hardboard | 2440×1220, 3 mm 8,48 € | Seulement comme peau de plateau remplaçable |
| Laminated spruce panel | panneau lamellé-collé d'épicéa | timmerpaneel vuren | 18 mm, 2000×400 environ 34 € (non vérifié) | Pas comme plateau sans finition |
| Solid beech worktop | plan de travail hêtre | massief beuken werkblad | 2400×600×30, 139,00 € | Vendu pour un usage intérieur |

Pour un plateau d'établi qui vit dehors sous un abri (indications générales, qui ne viennent pas d'une
page de revendeur) :

- **Le mieux :** du contreplaqué filmé, ou du contreplaqué de feuillu, d'okoumé ou de bouleau à collage
  extérieur (« watervast verlijmd »), chants scellés.
- **Bonne construction économique :** deux couches de contreplaqué de 18 mm à collage extérieur sous une
  peau d'isorel remplaçable.
- **À éviter :** le MDF standard, l'aggloméré ordinaire, et les panneaux lamellés-collés d'épicéa ou les plans de travail
  en hêtre sans finition comme plateau.

## Colle et finition

- **Colle à bois (EN: wood glue · NL: houtlijm), classes de la norme EN 204 :** la D3 convient à un usage
  extérieur lorsque le joint n'est pas exposé aux intempéries ; la D4 convient à une exposition aux
  intempéries avec une protection de surface. Utiliser de la D3 au minimum, de la D4 pour contrecoller
  un plateau.
- **Visserie :** vis (EN: screws · NL: schroeven) revêtues ou en inox A2.
- **Finition :** lasure (EN: stain · NL: beits), vernis (EN: varnish · NL: lak) ou huile (EN: oil · NL:
  olie) sur toutes les faces, avec des couches supplémentaires sur le bois de bout et les chants des
  panneaux.

## Service de découpe

La plupart des enseignes de bricolage découpent les panneaux et les planches achetés sur place — coupes
droites uniquement — gratuitement ou pour environ 0,50 € la coupe selon l'enseigne et sa carte de
fidélité. Les services en ligne de découpe sur mesure livrent en une à deux semaines. Voir
[suppliers.fr.md](suppliers.fr.md). Faire découper les panneaux en magasin supprime les coupes les plus
difficiles pour qui n'a pas d'établi.

## Sources

- Catalogue Hornbach NL, bois et panneaux (ouvert) : https://www.hornbach.nl/c/bouwstoffen-hout-ramen-deuren/hout-plaatmateriaal/S4472/
- Fiches produit GAMMA (résultats de recherche seulement ; les pages ont refusé l'accès automatisé)
- Pages produit Praxis, bois et panneaux (lues) : https://www.praxis.nl/hout-ramen-trappen-deuren/hout/
- Données par essence (durabilité, masse volumique, classes de résistance, dureté, mise en œuvre) : base de données bois de Centrum Hout — https://www.houtdatabase.nl/
- Classes de durabilité et masse volumique, douglas européen et nord-américain : tableau des essences de Buildwise — https://buildwise.be/media/y3ypmb02/tableau-nl.pdf
- Classes d'emploi et durabilité admise pour chacune : SKH BGS 97-04 — https://www.wijzonol.nl/wp-content/uploads/2020/09/97-04-nl-bgs-houtsoorten-voor-toepassing-in-timmerwerk-eisen-en-bepalingsmethoden-d-d-17-02-2014.pdf
- Acidité des bois et corrosion des fixations : NPL, « Corrosion of metals by wood » — https://iims.org.uk/download/147
- Le douglas tel qu'il se vend (séché à l'air, section réelle, vis inox, pré-perçage) : https://www.gevenhout.nl/producten/douglas-balk-geschaafd-p201-05-s-f-ad-45x90mm/138
- Douglas raboté chez Hornbach : https://www.hornbach.nl/p/lat-regel-douglas-geschaafd-4-5-x-7-x-400-cm/10636351/ et https://www.hornbach.nl/p/outdoor-life-regel-douglas-geschaafd-4-5x12x300-cm/10277465/
- Classes de colle : https://www.soudal.co.uk/diy/faq/what-does-d-stand-wood-adhesives
