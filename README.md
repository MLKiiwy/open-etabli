# open-etabli

Open, parametric plans for DIY woodworking projects — starting with a mobile workbench
(*établi* in French, *werkbank* in Dutch).

Every project here is designed to be:

- **built from shop stock** — planed softwood sections and sheet goods sold by ordinary DIY stores and
  timber merchants (the catalogue targets the greater Amsterdam area, but the sections are common
  across Europe);
- **assembled with screws** and a small set of tools a beginner is likely to own;
- **defined as code** — one Python file describes the parts; the cut list, shopping list, dimensioned
  drawings and 3D renders are generated from it, so they cannot drift apart.

## Projects

| Project | Status | Description |
|---|---|---|
| [workbench](projects/workbench/) | Modelled, in design review | Mobile workbench on locking casters for a covered outdoor work area |

## How it works

```
projects/<name>/spec.md            what the thing must do (agreed first)
projects/<name>/model/design.py    the parts, as plain data
        │  mise run build <name>
        ▼
projects/<name>/plans/
    cutlist.md / cutlist.csv       every part: number, length, width, thickness, stock
    bom.md                         what to buy: boards per length, sheets, hardware, cost
    views/*.svg                    front / side / top views with dimensions
    parts/*.svg                    one dimensioned drawing per part, with hole positions
    model.scad                     3D model for OpenSCAD
    hero.png / exploded.png        renders
    report.json                    automatic checks (collisions, envelope, stock fit)
```

The model is deliberately simple: woodworking parts are mostly rectangular, so a part is a box with a
stock reference, a position, and optional holes and notches. [OpenSCAD](https://openscad.org) is used
only to render the 3D pictures. Why this stack was chosen over the alternatives is written up in
[docs/references/cad-options.md](docs/references/cad-options.md).

## Quick start

```sh
# after cloning this repository:
scripts/install.sh           # installs the toolchain with mise + Homebrew, safe to re-run
mise run build _template     # builds the sample frame into projects/_template/plans/
```

Requirements: macOS or Linux, [mise](https://mise.jdx.dev). On macOS the script uses Homebrew for
OpenSCAD and poppler; on Linux it tells you which packages to install.

## Documentation

| Topic | Where |
|---|---|
| Tools: what is owned, what each tool is for, what a beginner really needs | [docs/workshop/](docs/workshop/) |
| Lumber, sheet goods, hardware, suppliers | [docs/materials/](docs/materials/) |
| English / French / Dutch glossary | [docs/glossary.md](docs/glossary.md) |
| Units, axes, part numbering, plan-pack format | [docs/conventions.md](docs/conventions.md) |
| Research: plan sources, CAD options, AI tooling | [docs/references/](docs/references/) |

## Working with AI agents

The repository is set up for coding agents: [AGENTS.md](AGENTS.md) holds the rules, and
[.agents/skills/](.agents/skills/) holds task-specific skills (spec interview, modelling, plan pack,
sourcing, design review). Claude Code picks them up through `CLAUDE.md` and `.claude/skills/`.

## Safety

These are hobby plans, shared as-is, without any warranty. Power tools injure people. Read the manual
of every tool you use, keep guards in place, wear eye, ear and dust protection, and do not use a tool
in a way its manufacturer forbids. If a step looks unsafe to you, stop and find another way.

## Licence

- Code: [MIT](LICENSE)
- Plans, drawings and documentation: [CC BY-SA 4.0](LICENSE-PLANS)

Third-party plans referenced in the docs remain the property of their authors and are linked, never
copied.
