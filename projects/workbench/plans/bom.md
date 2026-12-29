# Shopping list — Mobile workbench

**English** · [Français](bom.fr.md)

Generated from `model/design.py` and `catalog/stock.yaml`; do not edit.
Board lengths allow 3 mm per saw cut and 10 mm per board for squaring an end.

## Boards

| Stock | Buy | Each | Cost | Waste | Price source |
|---|---|---:|---:|---:|---|
| planed spruce 44×94 (FR: épicéa raboté 44×94 · NL: vuren geschaafd 44×94) (`vuren-44x94`) | 8 × 2700 mm | €7.20 | €57.60 | 6% | [hornbach](https://www.hornbach.nl/p/konsta-vuren-balk-geschaafd-44-x-94-x-ca-2700-mm/5185895/), 2026-12-29 |

How to cut each board:

- `vuren-44x94` board 1 (2700 mm): 1400 + 1000 + 250
- `vuren-44x94` board 2 (2700 mm): 1400 + 1000 + 250
- `vuren-44x94` board 3 (2700 mm): 1400 + 1000
- `vuren-44x94` board 4 (2700 mm): 1400 + 1000
- `vuren-44x94` board 5 (2700 mm): 750 + 750 + 689 + 474
- `vuren-44x94` board 6 (2700 mm): 689 + 689 + 689 + 595
- `vuren-44x94` board 7 (2700 mm): 595 + 595 + 595 + 562
- `vuren-44x94` board 8 (2700 mm): 562 + 562 + 474 + 474 + 474

## Sheets

| Stock | Buy | Each | Cost | Waste | Price source |
|---|---|---:|---:|---:|---|
| pine construction plywood 18 mm (FR: contreplaqué pin 18 mm · NL: elliotis pine constructieplaat 18 mm) (`plywood-pine-18`) | 3 × 2440 × 1220 mm (9 pieces) | €31.45 | €94.35 | 45% | [hornbach](https://www.hornbach.nl/p/constructieplaat-elliotis-pine-2-zijdige-tong-groef-2440x1220x18-mm/10000082/), 2026-12-29 |
| hardboard 3 mm (FR: isorel 3 mm · NL: hardboard 3 mm) (`hardboard-3`) | 2 × 2440 × 1220 mm (3 pieces) | €8.48 | €16.96 | 67% | [hornbach](https://www.hornbach.nl/p/hardboardplaat-2440x1220x3-mm/10000091/), 2026-12-29 |

## All the wood from one supplier

The boards and sheets above are priced at hornbach, so the wood is a single order. The same list at each supplier in the catalogue:

| Supplier | Boards | Sheets | Wood total | With the shop's free card | Remarks |
|---|---|---|---:|---:|---|
| hornbach | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | €168.91 | — | used above |
| gamma | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | €290.67 | €212.27 | 3 price(s) are unverified |
| praxis | 8 × 44×94 × 2700 mm | 3 × 18 mm, 2 × 3 mm | €302.55 | — |  |

Delivery and cutting fees are not in these totals. The supplier is chosen on the list price; set `wood_supplier` in `design.py` to name another.

## Hardware

| Item | Qty | Each | Cost | Price source |
|---|---:|---:|---:|---|
| swivel caster Ø100 mm with brake, 150 kg (FR: roulette pivotante Ø100 mm à frein, 150 kg · NL: zwenkwiel Ø100 mm met rem, 150 kg) (`caster-100-brake-150kg`) | 4 | €18.15 | €72.60 | [hornbach](https://www.hornbach.nl/p/tarrox-zwenkwiel-elastisch-rubber-met-plaat-en-rem-o-100-mm/6058602/), 2026-12-27 |
| small front vise hardware, cast-iron carriage, 180 mm plate (FR: presse frontale d'établi petite, corps en fonte, platine 180 mm · NL: voortang-mechaniek klein, gietijzer, plaat 180 mm) (`vise-front-small`) | 1 | €70.32 | €70.32 | [feinewerkzeuge](https://www.feinewerkzeuge.de/Kleine-Vorderzange/307757), 2026-12-27 |
| vise handle (tommy bar) (FR: levier de presse · NL: bankschroefhendel) (`vise-handle`) | 1 | €14.90 | €14.90 | [feinewerkzeuge](https://www.feinewerkzeuge.de/Kleine-Vorderzange/307757), 2026-12-27 |
| bench dogs Ø20 mm, set of 4 (Bessey BH-MFT) (FR: butées d'établi Ø20 mm, jeu de 4 · NL: bankhaken Ø20 mm, set van 4) (`bench-dogs-20`) — one set of four | 1 | €12.36 | €12.36 | [sautershop](https://www.sautershop.com/en-int/bessey-bench-dog-set-bh-mft-be-bh-mft), 2026-12-27 |
| carriage bolts M10×120 with nut, galvanised, pack of 25 (FR: boulons poêliers M10×120 avec écrou, zingués, lot de 25 · NL: slotbouten met moer M10×120 verzinkt, 25 stuks) (`bolt-m10x120`) — four are used, as wing pins | 1 | €11.95 | €11.95 | [hornbach](https://www.hornbach.nl/p/reyher-slotbout-met-moer-10x120-mm-din-603-galv-verzinkt-25-stuks/10510104/), 2026-12-27 |
| wood screws 5×80 mm, torx, zinc-plated, box of 200 (FR: vis à bois 5×80 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 5×80 mm, 200 stuks) (`screw-5x80`) — about 110 used: every joint of the frame | 1 | €12.99 | €12.99 | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x80mm/), 2026-12-27 |
| wood screws 4×40 mm, torx, zinc-plated, box of 200 (FR: vis à bois 4×40 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 4×40 mm, 200 stuks) (`screw-4x40`) — about 55 used: lower top layer, shelf, wing panels to their arms | 1 | €4.69 | €4.69 | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-4x40mm/), 2026-12-27 |
| wood screws 4×30 mm, torx, zinc-plated, box of 200 (FR: vis à bois 4×30 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 4×30 mm, 200 stuks) (`screw-4x30`) — about 65 used: upper layers onto lower layers while the glue sets | 1 | — | — | [wovar](https://www.wovar.nl/), 2026-12-27 (unverified) |
| wood screws 3.5×16 mm, torx, zinc-plated, full thread, box of 200 (FR: vis à bois 3,5×16 mm torx zinguées, boîte de 200 · NL: voldraadschroeven verzinkt 3,5×16 mm, 200 stuks) (`screw-3.5x16`) — about 45 used: the skins | 1 | €3.49 | €3.49 | [wovar](https://www.wovar.nl/voldraadschroeven-verzinkt-35x16mm/), 2026-12-27 |
| wood screws 5×40 mm, torx, zinc-plated, full thread, box of 200 (FR: vis à bois 5×40 mm torx zinguées, boîte de 200 · NL: spaanplaatschroeven verzinkt 5×40 mm, 200 stuks) (`screw-5x40`) — 16 used: caster plates; add washers if the heads pass through | 1 | €6.99 | €6.99 | [wovar](https://www.wovar.nl/spaanplaatschroeven-verzinkt-5x40mm/), 2026-12-27 |
| waterproof wood glue D4, 946 ml (Titebond III) (FR: colle à bois D4, 946 ml · NL: houtlijm watervast D4, 946 ml) (`glue-d4`) — top and wing layers, leg and rail laps | 1 | €24.85 | €24.85 | [sautershop](https://www.sautershop.com/en-int/titebond-iii-ultimate-wood-glue-946-ml-i-123-1415), 2026-12-27 |

**Total of priced lines: €404.05**

Note: 1 line(s) have no price and are not in the total. Check prices in the shop before buying.
