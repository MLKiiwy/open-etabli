# Conventions

**English** · [Français](conventions.fr.md)

How designs are written and what a plan pack contains.

## Units and axes

- Millimetres everywhere. No inches, no centimetres, in code or in prose.
- **X** = width, left to right when you face the front. **Y** = depth, front to back. **Z** = height,
  floor upwards. The origin is the front-left-bottom corner of the frame.

## Parts

A part is an axis-aligned box cut from one stock item.

- `length` runs along `axis`, `width` along `wide`, and thickness along the remaining axis.
- `at` is the minimum corner of the box (smallest x, y, z), whatever the orientation.
- `Board(name, stock, length)` is a board (FR: planche · NL: plank). It takes its width and thickness
  from the stock section. By default it lies along X standing on edge (`wide="z"`); a vertical board
  (`axis="z"`) defaults to `wide="y"`.
- `Panel(name, stock, (length, width))` is a panel cut from a sheet (FR: panneau · NL: plaat). It
  takes its thickness from the sheet and lies flat by default.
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

- `Design.ground` is the Z of the floor. Set it when the wood starts above the floor, on casters
  (FR: roulettes · NL: wielen) or feet: the height in the report and on the front and side views is
  then measured from the floor.
- `Fixture(name, at, size)` is a bought item shown as a plain grey box in the views and renders, so a
  caster or a vise (FR: étau · NL: bankschroef) can be seen in place. It is not cut, not counted in
  the lists and not checked for collisions; what is bought is listed in `Design.hardware`.

`Hardware(key, qty)` counts catalogue units: screws (FR: vis · NL: schroeven) are sold by the box, so
one box is `qty=1` and the number of screws used goes in the note.

`Text("leg", fr="pied")` is a text with its French version. Use it for everything the plan pack
prints: the design's title, part names, part notes, hardware notes and `Design.notes`. It behaves as
the English string, so parts still group by name.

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

- **Kerf** (FR: trait de scie · NL: zaagsnede): 3 mm per saw cut (`Design.kerf`).
- **End trim:** 10 mm per bought board for squaring a rough end (`Design.end_trim`).
- Board lengths in the shopping list include both. Part dimensions are always finished sizes.

## Buying the wood

- **One supplier for the wood.** All the boards and sheets of a project are bought from one supplier,
  so the wood is a single order or a single trip. The shopping list prices them at
  `Design.wood_supplier`, or, when that is not set, at the cheapest supplier in the catalogue that
  sells every one of them, and it compares the same list at each supplier. Hardware can come from
  elsewhere.
- **List price decides.** A price with a shop's free loyalty card (`card_price` in the catalogue) is
  shown beside the list price; it does not choose the supplier, because such prices are often
  temporary.
- **At equal cost the shorter board is bought:** it is easier to carry home.

## Plan pack

`mise run build <project>` writes `projects/<project>/plans/`:

| File | Content |
|---|---|
| `README.md`, `README.fr.md` | Index page with renders, views and links, in English and in French |
| `hero.png`, `exploded.png` | 3D renders, assembled and exploded |
| `views/front.svg`, `side.svg`, `top.svg` | Assembly views with overall and chosen dimensions |
| `parts/NN-name.svg` | One sheet per cut-list number: outline, holes, notches, chain dimensions |
| `cutlist.md`, `cutlist.fr.md` | Number, name, quantity, length, width, thickness, stock |
| `cutlist.csv` | The same list as data, in English |
| `bom.md`, `bom.fr.md` | Boards per length with a cutting order, sheets, the wood priced at each supplier, hardware, prices with source and date; every item named in English, French and Dutch |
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
| `untranslated` (warning) | A title, part name or note has no French text; the French files show it in English |

What the checks do **not** cover yet: strength, stiffness, tipping, and whether a joint can actually be
assembled. Those are reviewed by hand with the `design-review` skill.

## Languages

English is the primary language. French is a translation of it, kept in step.

- **One French file per document.** `name.md` has `name.fr.md` beside it: `README.md` →
  `README.fr.md`, `spec.md` → `spec.fr.md`. This covers every Markdown document in the repository
  except agent instructions (`AGENTS.md`, `CLAUDE.md`, `.agents/skills/`), which tools load by name,
  and the licence texts.
- **English first, French in the same change.** Edit the English file, then bring the French file to
  the same content: same sections in the same order, same tables, same numbers, same links. Nothing
  is added to or left out of the French file. A change that touches only one of the two is not done.
- **Language switch.** The line under the title links the two files: `**English** ·
  [Français](name.fr.md)` in the English file, `[English](name.md) · **Français**` in the French one.
- **Links.** A French file links to the French file of its target (`glossary.fr.md`). Links to
  folders, code, drawings and external pages are the same in both.
- **Not translated.** Code, commands, file paths, catalogue keys, status values and anything else in
  backticks stay as they are, so that a value a rule or a script reads (`approved`, `owned`) is
  spelled one way only.
- **Numbers.** The values are the same in both files. The French file writes them the French way: a
  decimal comma and the euro sign after the amount (`€18.15` becomes `18,15 €`).
- **Terms in three languages.** Where a tool, a material or a piece of hardware is named, its French
  and Dutch terms from the [glossary](glossary.md) stand right beside the name:
  `circular saw (FR: scie circulaire · NL: cirkelzaag)`. In the French file the French term comes
  first, followed by the other two: `scie circulaire (EN: circular saw · NL: cirkelzaag)`. Do this at
  the first mention in each document and in every table or list that names the item as an entry; a
  table with one column per language does the same job. Add a missing term to the glossary before
  using it. Dutch is there because the shops label their shelves in Dutch.
- **Generated files.** The plan pack's Markdown files are written in both languages by the build. The
  French texts for a design's own words (title, part names, notes) are given next to the English in
  `design.py` with `Text("leg", fr="pied")`; the catalogue gives every item a name in `en`, `fr` and
  `nl`. A text without a French version is reported as an `untranslated` warning. Drawings, the CSV
  cut list, the 3D model and the check report carry numbers and part numbers and exist once, in
  English.

`mise run translations` checks that every document has its French file, that the French file was
updated since the English one last changed, and that both have the same headings, tables and code
blocks. It cannot judge the wording. After bringing a French file up to date, record it with
`mise run translations --stamp <file.fr.md>`: this stores a fingerprint of the English file in the
first line of the French one. Never stamp a file that was not actually brought up to date.

## Writing

- Plain words. Languages and the terms to add are covered in the section above.
- State where a number came from when it is not generated: a shop page with a date, a cited source, or
  "estimate".
- Never copy drawings, photos or text from third-party plans; link to them.
