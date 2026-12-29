# Shopping list — Sample frame

**English** · [Français](bom.fr.md)

Generated from `model/design.py` and `catalog/stock.yaml`; do not edit.
Board lengths allow 3 mm per saw cut and 10 mm per board for squaring an end.

## Boards

| Stock | Buy | Each | Cost | Waste | Price source |
|---|---|---:|---:|---:|---|
| planed spruce 44×94 (FR: épicéa raboté 44×94 · NL: vuren geschaafd 44×94) (`vuren-44x94`) | 3 × 2400 mm | €6.40 | €19.20 | 11% | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-94-x-ca-2400-mm/5185894/), 2026-12-29 |
| planed spruce 44×69 (FR: épicéa raboté 44×69 · NL: vuren geschaafd 44×69) (`vuren-44x69`) | 1 × 2400 mm | €4.30 | €4.30 | 7% | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-69-x-ca-2400-mm/5185888/), 2026-12-29 (unverified) |

How to cut each board:

- `vuren-44x94` board 1 (2400 mm): 1112 + 1112
- `vuren-44x94` board 2 (2400 mm): 832 + 832 + 412
- `vuren-44x94` board 3 (2400 mm): 832 + 832 + 412
- `vuren-44x69` board 1 (2400 mm): 1112 + 1112

## Sheets

| Stock | Buy | Each | Cost | Waste | Price source |
|---|---|---:|---:|---:|---|
| pine construction plywood 18 mm (FR: contreplaqué pin 18 mm · NL: elliotis pine constructieplaat 18 mm) (`plywood-pine-18`) | 1 × 2440 × 1220 mm (2 pieces) | €31.45 | €31.45 | 47% | [hornbach](https://www.hornbach.nl/p/constructieplaat-elliotis-pine-2-zijdige-tong-groef-2440x1220x18-mm/10000082/), 2026-12-29 |

## All the wood from one supplier

The boards and sheets above are priced at hornbach, so the wood is a single order. The same list at each supplier in the catalogue:

| Supplier | Boards | Sheets | Wood total | With the shop's free card | Remarks |
|---|---|---|---:|---:|---|
| hornbach | 3 × 44×94 × 2400 mm, 1 × 44×69 × 2400 mm | 1 × 18 mm | €54.95 | — | used above; 1 price(s) are unverified |
| gamma | 3 × 44×94 × 2400 mm, 1 × 44×69 × 2700 mm | 1 × 18 mm | €99.15 | €68.45 | 3 price(s) are unverified |
| praxis | 3 × 44×94 × 2700 mm | 1 × 18 mm | — | — | no price for: planed spruce 44×69 |

Delivery and cutting fees are not in these totals. The supplier is chosen on the list price; set `wood_supplier` in `design.py` to name another.

## Hardware

| Item | Qty | Each | Cost | Price source |
|---|---:|---:|---:|---|
| wood screws 5×80 mm, torx, zinc-plated, box of 200 (FR: vis à bois 5×80 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 5×80 mm, 200 stuks) (`screw-5x80`) — 24 used: frame joints | 1 | €12.99 | €12.99 | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x80mm/), 2026-12-27 |
| wood screws 4×40 mm, torx, zinc-plated, box of 200 (FR: vis à bois 4×40 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 4×40 mm, 200 stuks) (`screw-4x40`) — 20 used: top and shelf | 1 | €4.69 | €4.69 | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-4x40mm/), 2026-12-27 |

**Total of priced lines: €72.63**

Note: 1 price(s) are unverified. Check prices in the shop before buying.
