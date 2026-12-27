# Conventions

How designs are written and what a plan pack contains.

## Units and axes

- Millimetres everywhere. No inches, no centimetres, in code or in prose.
- **X** = width, left to right when you face the front. **Y** = depth, front to back. **Z** = height,
  floor upwards. The origin is the front-left-bottom corner of the frame.

## Parts

A part is an axis-aligned box cut from one stock item.

- `length` runs along `axis`, `width` along `wide`, and thickness along the remaining axis.
- `at` is the minimum corner of the box (smallest x, y, z), whatever the orientation.
- `Board(name, stock, length)` takes its width and thickness from the stock section. By default it
  lies along X standing on edge (`wide="z"`); a vertical board (`axis="z"`) defaults to `wide="y"`.
- `Panel(name, stock, (length, width))` takes its thickness from the sheet and lies flat by default.
- A leading minus (`axis="-x"`, `wide="-y"`) turns the part round: its local start is at the high end.
  Use it to place a mirrored copy of a part with holes, so both copies stay one cut-list line.
- `Hole(x, y, d)`: `x` along the length from the start (negative = from the far end), `y` across from
  the reference edge (omitted = centred). `face="edge"` drills through the width instead of the
  thickness. `depth` makes it blind.
- `Notch(x, length, depth, side)`: a rectangular cut-out from a long edge, `side="near"` (width 0) or
  `"far"`.
- `Cutout(x, y, length, width)`: a rectangular opening inside a part, through its full thickness;
  `x`, `y` is its corner nearest the part's start.

Two things in a design are not parts:

- `Design.ground` is the Z of the floor. Set it when the wood starts above the floor (on casters or
  feet): the height in the report and on the front and side views is then measured from the floor.
- `Fixture(name, at, size)` is a bought item shown as a plain grey box in the views and renders, so a
  caster or a vise can be seen in place. It is not cut, not counted in the lists and not checked for
  collisions; what is bought is listed in `Design.hardware`.

`Hardware(key, qty)` counts catalogue units: screws are sold by the box, so one box is `qty=1` and the
number of screws used goes in the note.

Limits of the current model, to keep in mind:

- Parts are rectangular. Angled braces, curves and bevels cannot be modelled yet.
- A notch always goes through the full thickness. Half-laps are not modelled.
- Assembly views show every part as a plain rectangle; holes, notches and cut-outs appear on the
  part sheets.
- The sheet count in the shopping list comes from a simple packing and is not guaranteed minimal.

## Stock

Every part's `stock` is a key in `catalog/stock.yaml`. Keys read `material-thickness×width` for boards
(`vuren-44x94`) and `material-thickness` for sheets (`plywood-pine-18`). Add the item to the catalogue,
with a dated offer, before using it in a design.

## Cut-list numbers

Parts that are the same piece of wood — same name, stock, size, holes and notches — share one number.
Numbers follow the order in which parts first appear in `design.py`, so put structural parts first.

## Allowances

- **Kerf:** 3 mm per saw cut (`Design.kerf`).
- **End trim:** 10 mm per bought board for squaring a rough end (`Design.end_trim`).
- Board lengths in the shopping list include both. Part dimensions are always finished sizes.

## Plan pack

`mise run build <project>` writes `projects/<project>/plans/`:

| File | Content |
|---|---|
| `README.md` | Index page with renders, views and links |
| `hero.png`, `exploded.png` | 3D renders, assembled and exploded |
| `views/front.svg`, `side.svg`, `top.svg` | Assembly views with overall and chosen dimensions |
| `parts/NN-name.svg` | One sheet per cut-list number: outline, holes, notches, chain dimensions |
| `cutlist.md`, `cutlist.csv` | Number, name, quantity, length, width, thickness, stock |
| `bom.md` | Boards per length with a cutting order, sheets, hardware, prices with source and date |
| `model.scad` | 3D model; open in OpenSCAD and use the Customizer to explode it or step through assembly |
| `report.json` | Automatic checks and build status |

Still to come: part-number balloons on the views, step-by-step assembly pages, a sheet cutting
diagram, and a single printable PDF.

The target format follows the structure of commercial plan packs: picture → dimensioned views →
exploded view → cut list → one drawing per part → assembly steps
([notes](references/example-plans.md)).

## Checks

The build stops, writing only `report.json`, if a check reports an error:

| Code | Meaning |
|---|---|
| `collision` | Two parts occupy the same space (touching is fine; a notch that makes room is fine) |
| `envelope` | The design is larger than `Design.envelope` |
| `too-long` | A board is longer than the longest length sold |
| `too-big-for-sheet` | A panel does not fit its sheet |
| `hole-outside`, `hole-too-deep`, `notch-outside`, `cutout-outside` | A feature breaks out of its part |
| `ripped-board` (warning) | A board's width differs from its stock, so it must be ripped lengthwise |

What the checks do **not** cover yet: strength, stiffness, tipping, and whether a joint can actually be
assembled. Those are reviewed by hand with the `design-review` skill.

## Writing

- English, plain words. Add French and Dutch terms from the [glossary](glossary.md) where a tool,
  material or hardware item is introduced.
- State where a number came from when it is not generated: a shop page with a date, a cited source, or
  "estimate".
- Never copy drawings, photos or text from third-party plans; link to them.
