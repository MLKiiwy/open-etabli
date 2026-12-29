# Liste d'achats — Châssis d'exemple

[English](bom.md) · **Français**

Généré à partir de `model/design.py` et de `catalog/stock.yaml` ; ne pas modifier.
Les longueurs de planches comptent 3 mm par trait de scie et 10 mm par planche pour remettre un bout d'équerre.

## Planches

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| épicéa raboté 44×94 (EN: planed spruce 44×94 · NL: vuren geschaafd 44×94) (`vuren-44x94`) | 3 × 2400 mm | 6,40 € | 19,20 € | 11 % | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-94-x-ca-2400-mm/5185894/), 2026-12-29 |
| épicéa raboté 44×69 (EN: planed spruce 44×69 · NL: vuren geschaafd 44×69) (`vuren-44x69`) | 1 × 2400 mm | 4,30 € | 4,30 € | 7 % | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-69-x-ca-2400-mm/5185888/), 2026-12-29 (non vérifié) |

Débit de chaque planche :

- `vuren-44x94` planche 1 (2400 mm) : 1112 + 1112
- `vuren-44x94` planche 2 (2400 mm) : 832 + 832 + 412
- `vuren-44x94` planche 3 (2400 mm) : 832 + 832 + 412
- `vuren-44x69` planche 1 (2400 mm) : 1112 + 1112

## Panneaux

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| contreplaqué pin 18 mm (EN: pine construction plywood 18 mm · NL: elliotis pine constructieplaat 18 mm) (`plywood-pine-18`) | 1 × 2440 × 1220 mm (2 pièces) | 31,45 € | 31,45 € | 47 % | [hornbach](https://www.hornbach.nl/p/constructieplaat-elliotis-pine-2-zijdige-tong-groef-2440x1220x18-mm/10000082/), 2026-12-29 |

## Tout le bois chez un seul fournisseur

Les planches et les panneaux ci-dessus sont chiffrés chez hornbach : le bois fait une seule commande. La même liste chez chaque fournisseur du catalogue :

| Fournisseur | Planches | Panneaux | Total bois | Avec la carte gratuite du magasin | Remarques |
|---|---|---|---:|---:|---|
| hornbach | 3 × 44×94 × 2400 mm, 1 × 44×69 × 2400 mm | 1 × 18 mm | 54,95 € | — | retenu ci-dessus ; 1 prix non vérifié(s) |
| gamma | 3 × 44×94 × 2400 mm, 1 × 44×69 × 2700 mm | 1 × 18 mm | 99,15 € | 68,45 € | 3 prix non vérifié(s) |
| praxis | 3 × 44×94 × 2700 mm | 1 × 18 mm | — | — | pas de prix pour : épicéa raboté 44×69 |

La livraison et les frais de coupe ne sont pas dans ces totaux. Le fournisseur est choisi sur le prix affiché ; indiquer `wood_supplier` dans `design.py` pour en retenir un autre.

## Quincaillerie

| Article | Qté | Prix unitaire | Coût | Source du prix |
|---|---:|---:|---:|---|
| vis à bois 5×80 mm torx zinguées, boîte de 200 (EN: wood screws 5×80 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 5×80 mm, 200 stuks) (`screw-5x80`) — 24 utilisées : assemblages du châssis | 1 | 12,99 € | 12,99 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x80mm/), 2026-12-27 |
| vis à bois 4×40 mm torx zinguées, boîte de 200 (EN: wood screws 4×40 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 4×40 mm, 200 stuks) (`screw-4x40`) — 20 utilisées : plateau et étagère | 1 | 4,69 € | 4,69 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-4x40mm/), 2026-12-27 |

**Total des lignes avec prix : 72,63 €**

Remarque : 1 prix non vérifié(s). Vérifier les prix en magasin avant d'acheter.
