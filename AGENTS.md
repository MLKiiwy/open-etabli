# open-etabli — agent context

A public monorepo of DIY woodworking projects. Every project is built from lumber and sheet goods sold
in ordinary shops in the greater Amsterdam area, assembled mainly with screws, by a beginner with a
small set of tools. The first project is a mobile workbench ("établi") that the later projects are
built on.

## Layout

| Path | What it holds |
|---|---|
| `projects/<name>/spec.md` | Requirements and functions. Written and approved before anything is drawn |
| `projects/<name>/model/design.py` | The design as plain Python data (parts, stock, positions, holes) |
| `projects/<name>/plans/` | Generated plan pack. Never edit by hand; rebuild instead |
| `packages/woodkit/` | Library that turns a design into cut list, BOM, drawings and renders |
| `catalog/stock.yaml` | What can actually be bought: sections, lengths, sheets, hardware, dated prices |
| `docs/workshop/` | Tools owned, what each tool is for, the work area |
| `docs/materials/` | Lumber, sheet goods, hardware, suppliers |
| `docs/glossary.md` | English / French / Dutch terms |
| `docs/conventions.md` | Units, axes, part numbering, plan-pack format |
| `docs/references/` | Research: plan sources, CAD options, AI tooling, notes on example plans |
| `.agents/skills/` | Agent skills (linked into `.claude/skills/`) |
| `examples/` | Local-only third-party PDFs. Gitignored. Never commit, never copy from |

## Commands

```sh
scripts/install.sh          # one-time setup; safe to re-run
mise run doctor             # check the toolchain
mise run test               # unit tests
mise run build <project>    # validate + generate projects/<project>/plans/
mise run preview <project>  # PNG previews of the SVG drawings in build/ (for looking, not committed)
```

## Rules

1. **Language.** Repository content is in English. Where a tool, wood product or piece of hardware is
   named in docs, add the French and Dutch term from `docs/glossary.md` (add missing terms there).
   The owner sometimes writes in French; answer in the language they use.
2. **Privacy.** The repo is public. Never write names, e-mail addresses, street addresses, photos of
   the home, or body measurements into tracked files. Say "greater Amsterdam" for the location; the
   precise sourcing reference point is in the gitignored `CLAUDE.local.md`. A bench height is fine;
   the body measurement it came from is not.
3. **Spec before drawing.** The order is spec → model → plan pack → review. Do not model a project
   whose `spec.md` status is not `approved`. Open questions go in the spec, not in assumptions.
4. **Buy what exists.** Every part references a key in `catalog/stock.yaml`. No section, length or
   sheet that is not in the catalogue. Prefer designing around stock widths so nothing needs ripping.
   Prices carry a supplier, a URL and the date checked; a price without a date is unverified.
5. **Build with what is owned.** A design may only require tools marked `owned` in
   `docs/workshop/tools.md`. If a cut or joint needs another tool, say so and offer the shop cutting
   service or a jig as the alternative. The workbench itself must be buildable without a workbench.
6. **One source of truth.** Dimensions live in `design.py` only. Cut list, BOM, drawings and renders
   are generated. Never hand-edit a number in `plans/` or repeat one in prose that can go stale.
7. **Numbers decide, pictures confirm.** After a build, read `plans/report.json` first (collisions,
   envelope, stock fit), then look at the rendered PNG and the SVG previews. A check that did not run
   is "not checked", never a pass.
8. **Safety.** Flag any setup that removes a guard, locks a trigger, or uses a tool in a way its
   manual forbids. Describe the risk plainly and give the safer way to get the same result. Never
   present such a setup as routine. This is hobby documentation, not professional engineering advice.
9. **Outdoor, covered.** Projects live outside under a roof: exterior-glued sheet material, D3 glue at
   minimum (D4 for laminated tops), coated or stainless screws, sealed edges, all faces finished.
10. **No third-party content.** Ideas, dimensions and mechanisms may be reused; drawings, photos, text
    and CAD files may not. Link to sources and credit the inspiration. See
    `docs/references/plan-sources.md` for which sources are link-only.
11. **Git.** Do not commit or push unless asked. Generated `plans/` are committed; `build/` is not.

## Conventions in one glance

- Units are millimetres everywhere. Kerf allowance 3 mm unless the design says otherwise.
- Axes: X = width (left→right, facing the front), Y = depth (front→back), Z = height (floor→up).
- A part is an axis-aligned box: `length` along its `axis`, `width` along `wide`, thickness on the
  remaining axis; `at` is its minimum corner.
- Identical parts share one cut-list number. Numbers are assigned in declaration order.

Full detail: `docs/conventions.md`.

## Skills

| Skill | Use it when |
|---|---|
| `new-project` | Starting a new project folder |
| `project-spec` | Writing or revising a `spec.md` with the owner |
| `wood-model` | Writing or changing a `design.py` |
| `plan-pack` | Building and checking a plan pack |
| `source-materials` | Mapping parts to shop stock, refreshing prices, making the purchase list |
| `design-review` | Reviewing a design for strength, stability, ergonomics, weather and safety |
