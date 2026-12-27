# Spec — mobile workbench (établi · werkbank)

**Status:** in review (draft of 2026-12-27, four questions answered the same day). Not approved: the
open questions in section 7 must be closed first. Nothing is modelled until then.

## 1. Purpose

A workbench to build the other projects in this repository on: cutting construction timber and sheet
goods to size, assembling frames with screws, sanding and finishing. It lives outdoors under a roof and
must roll out of its bay to work and back in afterwards. It is also the first project, so it has to be
buildable before any workbench exists.

Main uses, most frequent first:

1. Assembly and screwing on a flat, solid surface.
2. Crosscutting boards to length.
3. Holding a workpiece still for sanding, drilling, sawing and routing.
4. Cutting sheet goods and long rips with the circular saw.
5. Storing clamps, jigs and consumables.

## 2. Constraints

| Constraint | Value | Source |
|---|---|---|
| Bay it parks in | 2700 mm wide × 1000 mm deep, maximum | measured by the owner |
| Target bench width | about 1500 mm | owner |
| Bench depth | 750 mm top (bay allows 1000 mm) | decided 2026-12-27 |
| Height | to be determined | see section 6 |
| Location | outdoors, under a roof | owner |
| Mobility | on casters | owner |
| Floor | to record: surface, slope, joints | open |
| Materials | timber and sheet goods sold locally (greater Amsterdam); every part from `catalog/stock.yaml` | repository rule |
| Joinery | mainly screws | owner |
| Tools to build it | circular saw, jigsaw, sander, drill/driver, clamps, sawhorses (all owned); shop cutting service for sheets | `docs/workshop/tools.md` |
| Built without a workbench | on sawhorses or the ground | follows from being the first project |
| Budget | none stated | open |

## 3. Functions

Priority: must / should / could / won't. Status: decided / proposed / open.

| # | Function | Priority | How it would be met | Status |
|---|---|---|---|---|
| F1 | Flat, rigid work and assembly surface | must | Two layers of 18 mm exterior-glued plywood on a rail frame | proposed |
| F2 | Rolls in and out of the bay, stays put in use | must | Four swivel casters Ø100–125 mm that lock wheel and swivel; legs designed so a lifting mechanism can be added later | decided |
| F3 | Survives outdoors under a roof | must | Exterior-glued sheets, sealed edges, finish on all faces, coated screws | proposed |
| F4 | Holds a workpiece: clamping | must | Top overhangs the frame by 40–60 mm on the front and both ends | proposed |
| F5 | Holds a workpiece: vise | must | Small cast-iron woodworking front vise at a front corner; an engineer's vise on a removable board for metal and small parts | proposed |
| F6 | Holds a workpiece: dog holes | should | Ø20 mm holes on a 96 mm grid over part of the top, with dogs and through-hole clamps | proposed |
| F7 | Replaceable work surface | should | 3 mm hardboard skin, screwed on, renewed when worn | proposed |
| F8 | Crosscutting boards | must | Circular saw with a square or crosscut jig on the top | proposed |
| F9 | Miter saw position | could | No miter saw is owned. One end of the top is kept clear so a saw can stand on it when bought (Q5) | proposed |
| F10 | Sheet goods and long rips | must | Saw on top with a straightedge guide on sacrificial support; see section 5 | decided |
| F11 | Router table | could | A framed opening sized for an insert plate, closed by a filler panel until a router is mounted | proposed |
| F12 | Storage | should | One full-width lower shelf; a clamp rack on one end | proposed |
| F13 | Power | should | Outdoor-rated switched socket strip fixed under the overhang, cable hook | proposed |
| F14 | Dust | could | Space on the lower shelf for a shop vacuum | proposed |
| F15 | Support for long stock | could | Fold-down or lift-off wings using the spare bay width | proposed |
| F16 | Weather cover | could | Fitted cover over the top when parked | proposed |
| F17 | Built-in table saw | won't | Not built. See section 5 | decided |
| F18 | Tool storage on the bench | won't | Power tools are stored indoors: condensation under a roof rusts them | proposed |

## 4. Tools and the bench

How each tool relates to the bench, and how much it would really be used for this kind of work. Detail
and sources: [tool guide](../../docs/workshop/tool-guide.md).

| Tool (FR · NL) | Owned? | Used with the bench for | Use | Verdict |
|---|---|---|---|---|
| Circular saw (scie circulaire · cirkelzaag) | yes | Crosscuts with a square; sheets and rips with a straightedge guide | high | core |
| Drill/driver (perceuse-visseuse · accuboormachine) | yes | Every joint | high | core |
| Jigsaw (scie sauteuse · decoupeerzaag) | yes | Notches, cut-outs, curves | medium | core |
| Sander (ponceuse · schuurmachine) | yes | Surface prep, easing edges | high | core |
| Clamps (serre-joints · lijmklemmen) | yes | Holding guides and work to the overhang | high | core |
| Vise (étau · bankschroef, voortang) | no | Holding boards on edge and upright | high once fitted | core, buy with the bench |
| Bench dogs Ø20 mm (butées · bankhaken) | no | Holding flat work on the top | medium–high | high value, cheap |
| Miter saw (scie à onglet · afkortzaag) | no | Repeat crosscuts of frame timber | medium; high on slat-heavy projects | useful, not essential — give it a place, do not build the bench around it |
| Router (défonceuse · bovenfrees) | no | Rounding edges (matters outdoors), flush trimming; later grooves | medium hand-held; low in a table at first | useful early hand-held; table insert later |
| Plunge saw + rail (scie plongeante · invalzaag) | no | Sheet goods, long rips, with far better dust control | medium–high | first cutting upgrade to consider |
| Pocket-hole jig | no | Fast hidden screw joints | medium | optional |
| Shop vacuum (aspirateur · bouwstofzuiger) | to confirm | Dust from sander and saws | high | high value |
| Table saw (scie sur table · tafelzaag) | no | Narrow and repeat rips | low for now | later, only if rips become routine |
| Planer, jointer, bandsaw, drill press | no | Rough timber, resawing | very low with planed stock | not needed |

## 5. Cutting sheets and rips: the circular saw question

The idea raised was to fix the existing circular saw to the bench, blade up, as a makeshift table saw.
Three ways to cover the same need:

| Option | What it is | Risk | Cost |
|---|---|---|---|
| **A. Saw on top, guided** (recommended) | The saw is used the right way up, running along a home-made plywood straightedge; the sheet lies on sacrificial battens or foam on the bench. A hinged rail over the dog holes can come later for repeat square cuts. A budget plunge saw with rail is the upgrade | As safe as normal circular-saw use; guard and trigger work as designed | about €10 for the guide; €120–150 for a plunge saw later |
| B. Purpose-built saw table | A commercial table made to take a hand-held saw underneath, with its own guard, safety switch and a riving-knife requirement. It would stand on or beside the bench | Acceptable when used as its manual says, and only with a saw that has a riving knife | about €240–450 |
| C. Home-made inverted saw in the bench | Saw screwed under an insert plate, trigger tied on, switched at the plug | **High.** No blade guard, usually no riving knife, trigger locked on, no protection against restarting after a power cut, improvised fence. The saw's manual forbids it. Kickback on narrow rips is the typical injury | low |

**Decided 2026-12-27: option A.** The top is designed so that nothing prevents B or a real jobsite saw
later. Option C is documented because it was asked about; it is not built. Most of the
need for ripping disappears when parts are designed around the widths timber is sold in.

## 6. Proposals

Each is a starting point with its reason; all are open to change until the spec is approved.

**Size**

- **Width 1500 mm** for the top. Leaves 1200 mm of bay for wings or for standing room.
- **Depth 750 mm** (decided). Parked against the back of the bay, the bench is worked from the
  front; reach across is comfortable to about 700–800 mm (an estimate, not a sourced figure). A full
  1000 mm would fill the bay and leave the back strip out of reach.
- **Height 900–950 mm**, to be fixed by the wrist-height rule: stand upright, arms hanging, and
  measure floor to wrist — that suits most bench work. Published references give about 915 mm as the
  common standard, lower (about 850 mm) for hand planing and higher for detail and power-tool work.
  If a miter saw is hosted, its table must end up level with the top. Only the resulting bench height
  is recorded here.

**Top**

- Two layers of 18 mm exterior-glued plywood, glued (D4) and screwed: 36 mm. A published basic bench
  uses the same build.
- A 3 mm hardboard skin on top, screwed so it can be replaced.
- Overhang of 40–60 mm beyond the frame on the front and both ends, for clamps.
- Dog holes Ø20 mm on a 96 mm grid over one zone. In a 36 mm top, dogs work, and clamps work when fed
  from below, but some surface clamps are too short: either choose clamps to suit or leave the dog
  zone single thickness. To settle while modelling.

**Frame**

- Legs and rails from planed spruce 44×94 and 44×69, designed around those widths so nothing is
  ripped.
- Rails at two heights on every side, and the lower shelf screwed down as a stiffening panel, so the
  frame does not rack. No diagonal braces (the current model cannot draw them, and panels do the job).
- Joints screwed through face grain where they carry load, not only into end grain.

**Mobility**

- Four swivel casters with brakes, Ø100 mm at least, Ø125 mm if the height allows; each rated so that
  three of them carry the whole loaded bench.
- Caster build height (128 mm for the Ø100 mm one in the catalogue) is part of the working height.
- The bench is kept still by locking the casters (decided). The legs leave room to add a lifting
  mechanism later if locked casters prove too lively for sawing by hand.

**Workholding**

- A small cast-iron front vise (about €70–115) with wooden jaw liners at the front-left corner, its
  fixed jaw let in so that long work clamps against the front edge. Needs a spacer block under the top.
- Four Ø20 mm dogs and two through-hole clamps.
- A screw-on planing stop.

**Building it without a bench**

- Sheet goods cut to size by the shop's cutting service; boards crosscut at home on sawhorses with the
  circular saw and a square.
- Frames assembled flat on the ground, then stood up and joined.
- The top is laminated on the finished frame, which is by then the flattest surface available.

## 7. Open questions

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q3 | Is a shop vacuum owned? And for the circular saw: blade diameter, cut depth, riving knife or not | — | Completes section 4 and the tool inventory |
| Q5 | Miter saw hosting, once one is bought | on top when needed · a lowered bay at one end with the saw table level with the top · a separate stand | On top when needed: none is owned, and a lowered bay costs top area on a 1500 mm bench |
| Q6 | Router insert opening now or later? | frame the opening now · leave the top whole | Leave the top whole: no router is owned |
| Q7 | Floor in and around the bay: surface, slope, joints, thresholds | — | Decides caster size and whether levelling is needed |
| Q8 | Wings for long stock | none · fold-down · lift-off | None in version 1; keep the ends free of obstructions so they can be added |
| Q9 | Budget ceiling | — | Drives the plywood grade for the top |
| Q10 | Working height | 900–950 mm by the wrist-height rule | Measure and give the bench height only |

## 8. Decisions

- 2026-12-27 — Plans are generated from a data-first model with OpenSCAD renders
  ([why](../../docs/references/cad-options.md)).
- 2026-12-27 — Sheets and rips are cut with the saw on top, guided (option A). No inverted saw.
- 2026-12-27 — Four locking swivel casters; the legs leave room for a lifting mechanism later.
- 2026-12-27 — Top depth 750 mm.
- 2026-12-27 — Owned and confirmed: drill/driver, clamps, sawhorses. Router and miter saw are not owned.
- 2026-12-27 — Power tools are not stored on the bench (condensation under a roof). Proposed, not yet
  confirmed by the owner.

## 9. Out of scope for version 1

- Drawers and doors.
- A flip-top tool platform.
- Dust-collection ducting.
- Anything needing a table saw, planer or jointer to make.

## Sources

Height, top construction, casters and vises: see the source lists in
[tool-guide.md](../../docs/workshop/tool-guide.md) and
[hardware.md](../../docs/materials/hardware.md), in particular Fine Woodworking's "Work at the right
height" (https://www.finewoodworking.com/2017/11/01/work-at-the-right-height) and "A basic bench
that's quick to make" (https://www.finewoodworking.com/2013/03/13/a-basic-bench-thats-quick-to-make),
and the discussion of dog holes in thick tops
(https://www.festoolownersgroup.com/threads/diy-mft-style-workbench-thickness-concerns-help-needed.75753).
