---
name: wood-model
description: Write or change a project's model/design.py using the woodkit library — declaring boards, panels, holes, notches and hardware from catalogue stock. Use when modelling an approved spec, adjusting dimensions, adding parts, or fixing build errors such as collisions.
---

# Modelling a design with woodkit

Only model a project whose `spec.md` status is `approved`. Read `docs/conventions.md` first; this
skill adds working practice on top of it.

## The loop

```sh
mise run check <project>     # fast: resolves parts and runs the checks, writes nothing
mise run build <project>     # writes plans/ and renders
mise run preview <project>   # PNG previews of the SVG drawings in build/<project>/
```

Numbers decide, pictures confirm: read the findings and `plans/report.json` first, then look at
`plans/hero.png`, `plans/exploded.png` and the previews. Look at one to three pictures, not all.

## Writing design.py

Start from `projects/_template/model/design.py`. Keep this order in the file:

1. **Parameters** — overall sizes and choices as named constants at the top, in millimetres.
2. **Stock** — the catalogue keys used, and their section sizes as constants for positioning.
3. **Derived values** — computed from the parameters. No bare numbers further down.
4. **Part definitions** — one `Board(...)` or `Panel(...)` per distinct piece.
5. **Placement** — `part.placed(x, y, z)` for each copy, in assembly order.
6. **`design = Design(...)`** — with hardware, envelope, extra dimensions and notes. Set `ground`
   when the piece stands on casters or feet, and add a `Fixture` box for each bought item worth
   seeing in the drawings (casters, a vise). `wood_supplier="<name>"` pins the supplier all boards
   and sheets are priced at; leave it out to take the cheapest one that sells them all.

Rules:

- Every position is an expression of the parameters, so changing `WIDTH` moves everything.
- State the datum in the docstring: origin at the front-left-bottom corner of the frame.
- Use stock exactly as sold. A board whose width differs from its stock triggers a `ripped-board`
  warning: redesign around a stock width before accepting a rip.
- Identical pieces must be identical in data, so they share a cut-list number. For a mirrored copy of a
  part with holes, turn it round with `wide="-y"` (or `axis="-x"`) instead of writing a second part.
- Give `step` numbers in the order things are assembled: frames first, then what joins them, then
  shelves, then the top.
- Put structural parts first; cut-list numbers follow first appearance.
- Add a `Dim(...)` for every dimension someone needs while building that is not an overall size:
  shelf heights, clear openings, overhangs.
- Add a stock item to `catalog/stock.yaml` (with a dated offer) before using it. Never invent a
  section.
- Every text the plan pack prints carries its French version: the design's title, part names, part
  notes, hardware notes and `Design.notes` are written `Text("leg", fr="pied")`. Change both when one
  changes. Take part words from `docs/glossary.md`. Notes on holes and cut-outs and fixture names
  appear only on the drawings and stay plain English strings.

## Screw joinery conventions

- Pre-drill a clearance hole in the piece the screw passes through: Ø5 for 5 mm screws, Ø4 for 4 mm.
  Model those holes; the pilot hole in the receiving piece is not modelled.
- Keep screws at least 20 mm from an end and 15 mm from an edge of softwood, and use two per joint
  where the width allows, so the joint cannot pivot.
- Screws into end grain hold poorly. Where a joint carries load, prefer a screw through face grain
  into face grain (a rail lapped on the side of a leg), or add a cleat or bracket.
- Screw length: about twice the thickness of the piece being fastened, without breaking through.
- Sheet material on a frame: screws every 150–250 mm, at least 10 mm from the sheet edge.

These are working rules of thumb, not engineering values; the `design-review` skill checks the result.

## Fixing findings

| Finding | Usual cause | Fix |
|---|---|---|
| `collision` | A length that forgot a neighbour's thickness | Subtract the neighbour's section; or add a `Notch` where a panel passes a leg |
| `envelope` | Overhangs or casters not counted | Reduce the parameter, not the envelope |
| `too-long` | A span over the longest board sold | Shorten, or splice over a support and say so in a note |
| `too-big-for-sheet` | Panel over 2440 × 1220 | Split the panel over a rail |
| `hole-outside` | Negative coordinate misread | `x=-25` means 25 mm from the far end |
| `cutout-outside` | An opening touching or crossing an edge | Use a `Notch` for an opening that reaches the edge |
| `untranslated` (warning) | A name or note written as a plain string | Write it as `Text("…", fr="…")` |

If a design needs something the model cannot express (an angled brace, a half-lap), do not fake it
with a wrong box. Leave it out of the model, describe it in `Design.notes`, and tell the owner.
