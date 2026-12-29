# Notes on the example plan packs

**English** · [Français](example-plans.fr.md)

Four commercial plan PDFs are kept locally in `examples/` (gitignored, not redistributable). These
notes record what their format is and which ideas are worth borrowing. Nothing from the files is
reproduced here.

## The shared format

All four follow the same sequence, which is the target for this repository's plan packs:

1. **Hero image** — a rendered view of the finished piece, sometimes with tools in place.
2. **Dimensioned views** — front, side and top with overall sizes, plus small isometric views.
3. **Exploded view** — every part pulled apart and labelled with a circled number.
4. **Cut list** — a table: number, length, width, thickness, quantity.
5. **One page per part** — the part drawn flat with every hole and notch dimensioned as a chain from
   one end, a small 3D picture of the part, and "number × quantity".
6. **Assembly steps** — one image per step: parts added in that step are coloured, earlier ones are
   line drawings, with a close-up bubble showing the fastener.

What works well: no prose is needed to follow them; numbering is consistent from exploded view to cut
list to part pages to assembly steps; chain dimensions make marking out easy.

What they lack: a shopping list tied to real stock lengths, any mention of where to buy, tolerances,
finish, safety notes, and the source model.

## The four designs

| File | Piece | Overall size (mm) | Construction |
|---|---|---|---|
| `mobile-etabli-for-woodwork.pdf` (64 pages) | Mobile workbench with a miter-saw (FR: scie à onglet · NL: afkortzaag) area and a table-saw (FR: scie sur table · NL: tafelzaag) bay | 2400 × 900 × 900 | 80×80 posts and beams (FR: poteaux et poutres · NL: palen en balken), 18 mm panels (FR: panneaux · NL: plaatmateriaal), 30 mm top in three pieces, six casters (FR: roulettes · NL: wielen), 27 part numbers |
| `mobile-small-table.pdf` (20 pages) | Slatted work table on casters | 1500 × 800 × 690 | 80×80 legs, 70×25 rails, 100×20 slats, 9 part numbers |
| `mobile-small-furniture.pdf` (44 pages) | Kitchen trolley with drawer and door | 800 × 600 × 830 | 60×60 legs, 20 mm panels, 19 part numbers |
| `outside-furniture-along-wall.pdf` (41 pages) | Potting bench with pegboard (FR: panneau perforé · NL: gaatjesboard) back | 1240 × 470 × 1300 | 100×20 and 80×20 boards, 18 mm panels, 18 part numbers |

## Ideas worth borrowing for the workbench

From the workbench example:

- **A recessed bay** so a benchtop machine sits with its table flush with the bench top, turning the
  bench into infeed and outfeed support.
- **A top in sections**, so one section can be lower, removable or replaced.
- **Open shelving on the long side and ends** for tool cases.
- **Six casters** on a long bench: a middle pair as well as the corners.
- **Panels as structure:** vertical dividers and a full bottom panel stiffen the frame against
  racking without diagonal braces.

What to change for this project:

- It is 2400 mm long and uses 80×80 timber and a 30 mm top, neither of which is common Dutch shop
  stock. This project targets about 1500 mm and 44 mm sections with a doubled 18 mm top.
- It hosts a real table saw. This project has none; see the cutting section of the workbench spec.
- Many parts have notched corners that need accurate jigsaw (FR: scie sauteuse · NL: decoupeerzaag) or
  router (FR: défonceuse · NL: bovenfrees) work. Fewer notches suit the tools owned.
- Its joinery appears to rely on angled pocket screws (FR: vis en biais · NL: pocket-hole schroeven)
  throughout; a pocket-hole jig (FR: gabarit pour vis en biais · NL: pocket-hole boormal) is not owned
  yet.
