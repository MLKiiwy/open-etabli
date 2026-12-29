# Liste d'achats — Établi mobile

[English](bom.md) · **Français**

Généré à partir de `model/design.py` et de `catalog/stock.yaml` ; ne pas modifier.
Les longueurs de planches comptent 3 mm par trait de scie et 10 mm par planche pour remettre un bout d'équerre.

## Planches

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| épicéa raboté 44×94 (EN: planed spruce 44×94 · NL: vuren geschaafd 44×94) (`vuren-44x94`) | 8 × 2700 mm | 7,20 € | 57,60 € | 6 % | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-94-x-ca-2700-mm/5185895/), 2026-12-29 |

Débit de chaque planche :

- `vuren-44x94` planche 1 (2700 mm) : 1400 + 1000 + 250
- `vuren-44x94` planche 2 (2700 mm) : 1400 + 1000 + 250
- `vuren-44x94` planche 3 (2700 mm) : 1400 + 1000
- `vuren-44x94` planche 4 (2700 mm) : 1400 + 1000
- `vuren-44x94` planche 5 (2700 mm) : 750 + 750 + 689 + 474
- `vuren-44x94` planche 6 (2700 mm) : 689 + 689 + 689 + 595
- `vuren-44x94` planche 7 (2700 mm) : 595 + 595 + 595 + 562
- `vuren-44x94` planche 8 (2700 mm) : 562 + 562 + 474 + 474 + 474

## Panneaux

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| contreplaqué pin 18 mm (EN: pine construction plywood 18 mm · NL: elliotis pine constructieplaat 18 mm) (`plywood-pine-18`) | 3 × 2440 × 1220 mm (9 pièces) | 31,45 € | 94,35 € | 45 % | [hornbach](https://www.hornbach.nl/p/constructieplaat-elliotis-pine-2-zijdige-tong-groef-2440x1220x18-mm/10000082/), 2026-12-29 |
| isorel 3 mm (EN: hardboard 3 mm · NL: hardboard 3 mm) (`hardboard-3`) | 2 × 2440 × 1220 mm (3 pièces) | 8,48 € | 16,96 € | 67 % | [hornbach](https://www.hornbach.nl/p/hardboardplaat-2440x1220x3-mm/10000091/), 2026-12-29 |

## Tout le bois chez un seul fournisseur

Les planches et les panneaux ci-dessus sont chiffrés chez hornbach : le bois fait une seule commande. La même liste chez chaque fournisseur du catalogue :

| Fournisseur | Planches | Panneaux | Total bois | Avec la carte gratuite du magasin | Remarques |
|---|---|---|---:|---:|---|
| hornbach | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | 168,91 € | — | retenu ci-dessus |
| gamma | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | 290,67 € | 212,27 € | 3 prix non vérifié(s) |
| praxis | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | 302,55 € | — |  |

La livraison et les frais de coupe ne sont pas dans ces totaux. Le fournisseur est choisi sur le prix affiché ; indiquer `wood_supplier` dans `design.py` pour en retenir un autre.

## Quincaillerie

| Article | Qté | Prix unitaire | Coût | Source du prix |
|---|---:|---:|---:|---|
| roulette pivotante Ø100 mm à frein, 150 kg (EN: swivel caster Ø100 mm with brake, 150 kg · NL: zwenkwiel Ø100 mm met rem, 150 kg) (`caster-100-brake-150kg`) | 4 | 18,15 € | 72,60 € | [hornbach](https://www.hornbach.nl/p/tarrox-zwenkwiel-elastisch-rubber-met-plaat-en-rem-o-100-mm/6058602/), 2026-12-27 |
| presse frontale d'établi petite, corps en fonte, platine 180 mm (EN: small front vise hardware, cast-iron carriage, 180 mm plate · NL: voortang-mechaniek klein, gietijzer, plaat 180 mm) (`vise-front-small`) | 1 | 70,32 € | 70,32 € | [feinewerkzeuge](https://www.feinewerkzeuge.de/Kleine-Vorderzange/307757), 2026-12-27 |
| levier de presse (EN: vise handle (tommy bar) · NL: bankschroefhendel) (`vise-handle`) | 1 | 14,90 € | 14,90 € | [feinewerkzeuge](https://www.feinewerkzeuge.de/Kleine-Vorderzange/307757), 2026-12-27 |
| butées d'établi Ø20 mm, jeu de 4 (EN: bench dogs Ø20 mm, set of 4 (Bessey BH-MFT) · NL: bankhaken Ø20 mm, set van 4) (`bench-dogs-20`) — un jeu de quatre | 1 | 12,36 € | 12,36 € | [sautershop](https://www.sautershop.com/en-int/bessey-bench-dog-set-bh-mft-be-bh-mft), 2026-12-27 |
| boulons poêliers M10×120 avec écrou, zingués, lot de 25 (EN: carriage bolts M10×120 with nut, galvanised, pack of 25 · NL: slotbouten met moer M10×120 verzinkt, 25 stuks) (`bolt-m10x120`) — quatre servent de goupilles de rallonge | 1 | 11,95 € | 11,95 € | [hornbach](https://www.hornbach.nl/p/reyher-slotbout-met-moer-10x120-mm-din-603-galv-verzinkt-25-stuks/10510104/), 2026-12-27 |
| vis à bois 5×80 mm torx zinguées, boîte de 200 (EN: wood screws 5×80 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 5×80 mm, 200 stuks) (`screw-5x80`) — environ 110 utilisées : tous les assemblages de l'ossature | 1 | 12,99 € | 12,99 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x80mm/), 2026-12-27 |
| vis à bois 4×40 mm torx zinguées, boîte de 200 (EN: wood screws 4×40 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 4×40 mm, 200 stuks) (`screw-4x40`) — environ 55 utilisées : couche inférieure du plateau, étagère, panneaux de rallonge sur leurs bras | 1 | 4,69 € | 4,69 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-4x40mm/), 2026-12-27 |
| vis à bois 4×30 mm torx zinguées, boîte de 200 (EN: wood screws 4×30 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 4×30 mm, 200 stuks) (`screw-4x30`) — environ 65 utilisées : couches supérieures sur les couches inférieures pendant la prise de la colle | 1 | — | — | [wovar](https://www.wovar.nl/), 2026-12-27 (non vérifié) |
| vis à bois 3,5×16 mm torx zinguées, boîte de 200 (EN: wood screws 3.5×16 mm, torx, zinc-plated, full thread, box of 200 · NL: voldraadschroeven verzinkt 3,5×16 mm, 200 stuks) (`screw-3.5x16`) — environ 45 utilisées : les revêtements | 1 | 3,49 € | 3,49 € | [wovar](https://www.wovar.nl/voldraadschroeven-verzinkt-35x16mm/), 2026-12-27 |
| vis à bois 5×40 mm torx zinguées, boîte de 200 (EN: wood screws 5×40 mm, torx, zinc-plated, full thread, box of 200 · NL: spaanplaatschroeven verzinkt 5×40 mm, 200 stuks) (`screw-5x40`) — 16 utilisées : platines de roulettes ; ajouter des rondelles si les têtes passent à travers | 1 | 6,99 € | 6,99 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x40mm/), 2026-12-27 |
| colle à bois D4, 946 ml (EN: waterproof wood glue D4, 946 ml (Titebond III) · NL: houtlijm watervast D4, 946 ml) (`glue-d4`) — couches du plateau et des rallonges, recouvrements des pieds et des traverses | 1 | 24,85 € | 24,85 € | [sautershop](https://www.sautershop.com/en-int/titebond-iii-ultimate-wood-glue-946-ml-i-123-1415), 2026-12-27 |

**Total des lignes avec prix : 404,05 €**

Remarque : 1 ligne(s) sans prix, non comptée(s) dans le total. Vérifier les prix en magasin avant d'acheter.
