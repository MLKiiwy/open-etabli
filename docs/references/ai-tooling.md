# AI tooling: skills, MCP servers and apps

**English** · [Français](ai-tooling.fr.md)

A survey from 2026-12-27 of agent tooling that could help a woodworking repository: agent skills, MCP
servers, and apps that generate plans. Short version: nothing off the shelf fits metric, screw-joined
projects sourced from Dutch shops, but there is a lot worth learning from.

## What is wired into this repository

`.mcp.json` declares two servers. Claude Code asks for approval the first time it sees them.

| Server | Why | Notes |
|---|---|---|
| [openscad-mcp](https://github.com/RobertCoop/openscad-mcp) (MIT) | Lets an agent render and inspect `.scad` models interactively | Pinned to 0.6.1. Needs OpenSCAD installed. The build itself does not depend on it |
| [mcp-youtube-transcript](https://github.com/jkawamoto/mcp-youtube-transcript) (MIT) | Many workbench (FR: établi · NL: werkbank) designs exist only as videos; this reads their transcripts for research | Pinned to tag v0.8.5. Read-only |

## Reviewed and not wired

| Server | Verdict |
|---|---|
| [build123d-mcp](https://github.com/pzfreo/build123d-mcp) (Apache-2.0, very active) | Best-maintained CAD server found, but for a different stack. It runs agent-written Python behind an import allowlist; its own docs call it local-development only |
| [NestingCalc](https://nestingcalc.com/) (hosted, closed, no key) | Cutting optimisers and timber (FR: bois d'œuvre · NL: hout) calculators. Could cross-check our own packing; part sizes would go to a third party. To try it: `{"type": "http", "url": "https://mcp.nestingcalc.com/mcp"}` |
| [WoodSketch](https://github.com/FMastro/woodsketch) (Apache-2.0, local app + CLI) | Parametric furniture recipes with cut lists and build sheets; US defaults with metric overrides. Needs its app installed |
| CutPlan, SmartCut (hosted) | One-tool or tightly limited free tiers. Skip |
| ShopPrentice Studio (hosted, OAuth) | Designs live in their account. Inspiration only |
| FreeCAD, Blender, SketchUp, Fusion 360, Onshape bridges | Each needs a running GUI app or a cloud account. Skip for a code-first workflow |
| Zoo / KittyCAD | Cloud, metered, aimed at mechanical parts. Skip |
| Store scrapers | A German DIY-store server and paid scrapers for Dutch chains exist; none is suitable. There is no MCP for Hornbach NL, GAMMA, Praxis or Bol.com |

Not found at all: MCP servers for wood species, joinery, or beam deflection to European codes.

## Skills worth learning from

This repository's skills in `.agents/skills/` are its own, written for its own model. These projects
shaped them; licences are noted because only MIT and Apache-2.0 material may be adapted.

| Project | Licence | Idea taken |
|---|---|---|
| [bacarndiaye/woodworking-skill](https://github.com/bacarndiaye/woodworking-skill) | MIT | Mandatory brief fields before designing; lock the design before producing the shop package; a "verify before cutting" list; a single source of truth; a pre-delivery checklist |
| [RobertCoop/openscad-mcp `openscad-design`](https://github.com/RobertCoop/openscad-mcp) | MIT | "Numbers decide, pictures confirm"; state units, orientation and datum first; a check that did not run is not a pass |
| [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | MIT | A drawing is a script next to the model that imports its constants; lint for overlapping annotations |
| [alicanrowe/hardwood-furniture-cad](https://github.com/alicanrowe/hardwood-furniture-cad) | MIT | A shop profile: size the joinery to the tools owned; flag drawings that no longer match the model |
| [joachimpomme-ctrl/Skills `l-etabli`](https://github.com/joachimpomme-ctrl/Skills) (French) | MIT | Deflection checks with normative stiffness values and creep; every value carries its provenance |
| [aki77/skills `diy-drawing`](https://github.com/aki77/skills) | MIT in the skill, no repo licence | Never let the model emit raw drawing coordinates; keep store stock constants in one reference file |
| [ShopPrentice](https://github.com/ShopPrentice/shopprentice) | MIT | Reference pages per joint and per furniture type |
| [lukapiskorec/craftbot](https://github.com/lukapiskorec/craftbot) | custom | Read the supplier's stock before sizing parts |
| [PhilipMathieu/wood](https://github.com/PhilipMathieu/wood) | none — ideas only | Prices with date and source; a price without a date is an error; checks return findings and never raise |

Do not copy from: `flowful-ai/cad-skill` (non-commercial licence), GPL or AGPL tools such as
OpenCutList, opcut, CADAM and draftwright (calling a GPL command-line tool is fine; vendoring its code
is not), and repositories without a licence.

## Apps that generate plans

| App | Output | Use here |
|---|---|---|
| [WoodSketch](https://woodsketch.net) | Cut list, cutting diagrams, shopping list, build sheets from a JSON recipe | A possible second opinion |
| [nurb](https://github.com/Shpigford/nurb) | Desktop app that designs for "the tools you own" | Inspiration for the tools profile |
| [OpenCutList](https://github.com/lairdubois/lairdubois-opencutlist-sketchup-extension) | SketchUp cut lists (GPL) | Its CSV column layout is a good interchange target |
| Zoo Text-to-CAD, CADAM, TimberLab, CutPlan | Various | Not useful for this repository |

## Gaps this repository has to fill itself

1. A Dutch stock catalogue with dated price provenance — no store API exists, so prices are read by a
   person or an agent and confirmed.
2. Furniture assembly drawings: multi-part views, part numbers, exploded views, per-part sheets.
3. Screw-joined construction-lumber joinery: screw (FR: vis à bois · NL: houtschroef) schedules, pre-drilling, hardware lists.
4. Workbench checks: racking, caster (FR: roulette · NL: wiel) load, tipping with a vise
   (FR: étau · NL: bankschroef) overhang, top deflection.
5. Tool-aware planning from the tool inventory, including cut sequences for a circular saw
   (FR: scie circulaire · NL: cirkelzaag).
6. A combined board (FR: planche · NL: plank) and sheet (FR: panneau · NL: plaatmateriaal)
   optimiser with offcut reuse.
7. Build steps tied to the model.
