# CAD options, and why this stack

**English** · [Français](cad-options.fr.md)

Research from 2026-12-27 into how to produce woodworking plans from code. The requirement: an agent or
a person edits a text file, and scripts generate — without a GUI — a 3D picture, dimensioned views, an
exploded view, a cut list, one drawing per part, and a shopping list, all as files that diff well in
git.

## Decision

**A data-first model in Python, with OpenSCAD used only as the 3D renderer.**

Parts are declared as plain data (stock, length, position, holes, notches). The repository's own
library, `woodkit`, generates the cut list, shopping list and dimensioned SVG drawings directly from
that data, and writes a `.scad` file that OpenSCAD turns into pictures.

Reasons:

- Woodworking parts here are almost all rectangular, so a CAD kernel is not needed for the outputs
  that matter most (cut list, drawings).
- The source stays readable for someone who is not a CAD user: a list of boards
  (FR: planche · NL: plank) with numbers.
- OpenSCAD renders a PNG from the command line in seconds, and its app gives sliders to explode the
  model.
- Every real-world example found pairs a modeller with its own script layer for cut lists and
  drawings; none relies on one tool alone.

Cost: the repository owns the drawing generator, and non-rectangular parts need explicit support.
A CAD-kernel exporter (for STEP files or angled parts) can be added later on top of the same data.

## Findings that drove it

| Finding | Source |
|---|---|
| OpenSCAD has no dimension annotations, and `projection()` flattens a model into one merged outline, so it cannot produce dimensioned vector views. Confirmed by a local test | [DraftSCAD notes](https://github.com/CameronBrooks11/DraftSCAD/blob/main/docs/getting-started.md) |
| OpenSCAD's stable release is still 2021.01; current work ships as snapshots. On macOS the plain Homebrew cask is disabled; `openscad@snapshot` is the working one | [releases](https://github.com/openscad/openscad/releases), [cask](https://formulae.brew.sh/cask/openscad@snapshot) |
| OpenSCAD exports PNG, SVG, DXF, PDF, STL, 3MF from the CLI, with camera, parameter overrides and animation; no STEP or glTF | [CLI manual](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Using_OpenSCAD_in_a_command_line_environment) |
| build123d has a real drawing path (hidden-line views, dimension lines, SVG/DXF, STEP) but its API changed heavily in the 0.15 release, and it has no built-in raster output | [release notes](https://github.com/build123d/build123d/releases), [drawing tutorial](https://github.com/build123d/build123d/blob/main/docs/tutorials/bracket_drawing.rst) |
| FreeCAD still cannot export TechDraw pages cleanly without the GUI | [issue 5710](https://github.com/FreeCAD/FreeCAD/issues/5710) |
| In one benchmark, language models wrote valid OpenSCAD more reliably than CadQuery; build123d was not tested | [P3D-Bench](https://arxiv.org/html/2606.11152v2) |
| mise has no package for OpenSCAD or FreeCAD; it does have python, uv, resvg and typst | [mise registry](https://github.com/jdx/mise/tree/main/registry) |

## The options compared

Scores from 1 (poor) to 5 (good) are the researcher's judgement from the evidence, not measurements.

| Option | Agent writes it reliably | Dimensioned 2D | Exploded view | Cut list | Picture without GUI | Readable for a beginner | File exchange (STEP…) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Data-first + OpenSCAD renderer** | 5 | 4 | 4 | 5 | 4 | 5 | 3 | **Chosen** |
| OpenSCAD only (+ BOSL2) | 5 | 2 | 3 | 3 | 5 | 5 | 2 | Simple, but drawings are raster only |
| build123d (Python, CAD kernel) | 3 | 4 | 4 | 4 | 3 | 3 | 5 | Runner-up; best for angled parts and STEP |
| CadQuery | 4 | 2 | 3 | 4 | 4 | 3 | 5 | Stable, but no dimension API in core |
| FreeCAD scripted + Woodworking workbench | 3 | 3 | 3 | 4 | 2 | 2 | 5 | Good as a GUI tool, poor for scripts |
| SketchUp + OpenCutList | 1 | 4 | 3 | 5 | 1 | 4 | 3 | The hobby standard, but not code and not headless; extensions need the paid Pro plan |
| Blender (as a renderer) | 4 | 1 | 4 | 2 | 5 | 2 | 3 | Only useful for beauty renders |
| JSCAD / Replicad | 3 | 1 | 3 | 3 | 2 | 3 | 3 | No advantage here |

Ruled out: Zoo KCL (hosted API), Onshape (cloud, not git), Maker.js (2D only), and several abandoned
projects (Fornjot, CADmium, CadHub).

## Examples worth studying

| Repository | What it shows |
|---|---|
| [dompm/woodworking](https://github.com/dompm/woodworking) | OpenSCAD models → orthographic and exploded PNGs, cut lists, guides. No licence |
| [fxdave/woodworkers-lib](https://github.com/fxdave/woodworkers-lib) | OpenSCAD panels (FR: panneau · NL: plaatmateriaal) that print their own cut list |
| [CameronBrooks11/tiny-house-scad](https://github.com/CameronBrooks11/tiny-house-scad) | Cut list and buy list from OpenSCAD `echo` |
| [jtgcyber/home-diy-skills](https://github.com/jtgcyber/home-diy-skills) | build123d "from boxes", with its own dependency-free SVG drawing kit |
| [PhilipMathieu/wood](https://github.com/PhilipMathieu/wood) | Closest architecture: parts with cut-list metadata, stock file with dated prices, 1D and 2D optimisers, checks. No licence |
| [slippylabs/woodworking.slippylabs.com](https://github.com/slippylabs/woodworking.slippylabs.com) | JavaScript parametric plans with SVG views and board packing. No licence |
| [Sunwood-ai-labs/cad-agent-sandbox](https://github.com/Sunwood-ai-labs/cad-agent-sandbox) | The same cupboard built by an agent in four CAD tools, scored |
| Hacker News, "CAD for woodworking with LLM support?" | [Discussion](https://news.ycombinator.com/item?id=50067325): no consensus on a tool; shop drawings matter more than renders |

Repositories without a licence are studied for structure only; no code is copied from them.

## If the choice has to be revisited

Signs that the data-first model is no longer enough: many angled or curved parts, joints that need
exact interference checks, or a need to exchange STEP files. The next step would then be a build123d
exporter fed by the same part data, not a rewrite.
