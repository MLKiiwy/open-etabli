---
name: plan-pack
description: Build a project's plan pack (cut list, shopping list, dimensioned drawings, 3D renders) and check it before handing it over. Use after a design changes, when the owner asks for plans, drawings, a cut list or a shopping list, or before committing generated plans.
---

# Building and checking a plan pack

The pack in `projects/<project>/plans/` is generated. Never edit a file in it by hand; change
`model/design.py` or `catalog/stock.yaml` and rebuild.

## Build

```sh
mise run build <project>
mise run preview <project>
```

If the build stops with errors it writes only `report.json`. Fix the design (see the `wood-model`
skill) and build again. Do not hand over a pack whose `report.json` status is not `ok`.

The build writes the index, the cut list and the shopping list twice: `README.md`, `cutlist.md`,
`bom.md` in English and `README.fr.md`, `cutlist.fr.md`, `bom.fr.md` in French. Drawings, the CSV, the
3D model and the report exist once.

## Check before delivery

Work through this list every time. A check you did not do is "not checked" — say so, do not imply a
pass.

1. **Report.** `report.json`: status `ok`, no errors, every warning understood. Renders `ok`.
2. **Overall size** in the report against the spec's envelope, remembering that the report counts
   wood only: add caster height and anything else in `hardware`.
3. **Cut list** (`cutlist.md`): the number of pieces matches what the design intends; no two lines
   that should be one (a sign that two "identical" parts differ by a hole or a millimetre).
4. **Shopping list** (`bom.md`): each board's cutting order adds up to less than its length; waste is
   plausible; every price has a date; lines without a price are called out; the boards and sheets
   all come from the supplier named under "All the wood from one supplier", and that table's
   unverified prices are named when the totals are quoted.
5. **Hero and exploded renders:** nothing floating, nothing passing through anything else, the piece
   looks like the spec.
6. **Views** (previews of `views/*.svg`): overall dimensions equal the report; extra dimensions are
   the ones a builder needs; no label sits on top of another.
7. **Part sheets** (previews of `parts/*.svg`): hole positions are measured from the end a builder
   would measure from; chain dimensions add up to the length.
8. **Buildable with the tools owned:** every cut and hole can be made with tools marked `owned` in
   `docs/workshop/tools.md`, or the spec says how else it is done.
9. **French files:** no `untranslated` warning in the report (each one is a part name or note that
   appears in English in the French files; add its French text in `design.py`), and
   `mise run translations` passes.
10. **Privacy:** no personal detail has slipped into notes or titles.

## Handing over

Tell the owner, in this order: what the pack contains and where its index is
(`plans/README.md`, in French `plans/README.fr.md`); the overall size and the priced total, with how many lines are unpriced or
unverified; anything a check flagged; and what is not covered yet (the current pack has no assembly
steps, no part-number balloons on views, no sheet cutting diagram and no PDF).

Add a "verify before cutting" list when relevant: real thickness of the sheet bought, real section of
the boards, the hosted tool's actual dimensions, caster build height.

## Target format

The pack follows the structure of commercial plan packs: picture → dimensioned views → exploded view →
cut list → one drawing per part → assembly steps. See `docs/references/example-plans.md`. Generated
`plans/` are committed; `build/` previews are not.
