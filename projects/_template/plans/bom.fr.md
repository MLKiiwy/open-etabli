# Liste d'achats — Châssis d'exemple

[English](bom.md) · **Français**

Généré à partir de `model/design.py` et de `catalog/stock.yaml` ; ne pas modifier.
Les longueurs de planches comptent 3 mm par trait de scie et 10 mm par planche pour remettre un bout d'équerre.

## Planches

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| épicéa raboté 44×94 (EN: planed spruce 44×94 · NL: vuren geschaafd 44×94) (`vuren-44x94`) | 3 × 2700 mm | 7,20 € | 21,60 € | 21 % | [hornbach](https://www.hornbach.nl/c/bouwstoffen-hout-ramen-deuren/hout-plaatmateriaal/geschaafd-hout/S4536/), 2026-12-27 |
| épicéa raboté 44×69 (EN: planed spruce 44×69 · NL: vuren geschaafd 44×69) (`vuren-44x69`) | 1 × 2700 mm | 4,85 € | 4,85 € | 18 % | [hornbach](https://www.hornbach.nl/c/bouwstoffen-hout-ramen-deuren/hout-plaatmateriaal/geschaafd-hout/S4536/), 2026-12-27 |

Débit de chaque planche :

- `vuren-44x94` planche 1 (2700 mm) : 1112 + 1112 + 412
- `vuren-44x94` planche 2 (2700 mm) : 832 + 832 + 832
- `vuren-44x94` planche 3 (2700 mm) : 832 + 412
- `vuren-44x69` planche 1 (2700 mm) : 1112 + 1112

## Panneaux

| Matériau | Acheter | Prix unitaire | Coût | Chutes | Source du prix |
|---|---|---:|---:|---:|---|
| contreplaqué pin 18 mm (EN: pine construction plywood 18 mm · NL: elliotis pine constructieplaat 18 mm) (`plywood-pine-18`) | 1 × 2440 × 1220 mm (2 pièces) | 31,45 € | 31,45 € | 47 % | [hornbach](https://www.hornbach.nl/c/bouwstoffen-hout-ramen-deuren/hout-plaatmateriaal/plaatmateriaal/S4485/), 2026-12-27 |

## Quincaillerie

| Article | Qté | Prix unitaire | Coût | Source du prix |
|---|---:|---:|---:|---|
| vis à bois 5×80 mm torx zinguées, boîte de 200 (EN: wood screws 5×80 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 5×80 mm, 200 stuks) (`screw-5x80`) — 24 utilisées : assemblages du châssis | 1 | 12,99 € | 12,99 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x80mm/), 2026-12-27 |
| vis à bois 4×40 mm torx zinguées, boîte de 200 (EN: wood screws 4×40 mm, torx, zinc-plated, box of 200 · NL: spaanplaatschroeven verzinkt 4×40 mm, 200 stuks) (`screw-4x40`) — 20 utilisées : plateau et étagère | 1 | 4,69 € | 4,69 € | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-4x40mm/), 2026-12-27 |

**Total des lignes avec prix : 75,58 €**
