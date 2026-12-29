# Spec — mobile workbench (FR: établi · NL: werkbank)

**English** · [Français](spec.fr.md)

**Status:** approved (2026-12-27). Changes from here on are deliberate edits with a new decision
line in section 8.

## 1. Purpose

A workbench to build the other projects in this repository on: cutting construction timber (FR: bois
d'œuvre · NL: bouwhout) and sheet goods (FR: panneaux · NL: plaatmateriaal) to size, assembling frames
with screws, sanding and finishing. It lives outdoors under a roof and must roll out of its bay to
work and back in afterwards. It is also the first project, so it has to be buildable before any
workbench exists.

Main uses, most frequent first:

1. Assembly and screwing on a flat, solid surface.
2. Crosscutting boards to length.
3. Holding a workpiece still for sanding, drilling, sawing and routing.
4. Cutting sheet goods and long rips with the circular saw (FR: scie circulaire · NL: cirkelzaag).
5. Storing clamps (FR: serre-joints · NL: lijmklemmen), jigs (FR: gabarits · NL: mallen) and
   consumables.

## 2. Constraints

| Constraint | Value | Source |
|---|---|---|
| Bay it parks in | 2700 mm wide × 1000 mm deep, maximum | measured by the owner |
| Target bench width | about 1500 mm | owner |
| Bench depth | 750 mm top (bay allows 1000 mm) | decided 2026-12-27 |
| Height | 900 mm, floor to the top of the work surface | decided 2026-12-27 |
| Location | outdoors, under a roof | owner |
| Mobility | on casters (FR: roulettes · NL: wielen) | owner |
| Floor | smooth and flat; no marked joints, slope or threshold | owner |
| Load | a person on the top as well as the work and tools: about 150 kg on the top | decided 2026-12-27 |
| Materials | timber and sheet goods sold locally (greater Amsterdam); every part from `catalog/stock.yaml` | repository rule |
| Joinery | mainly screws (FR: vis à bois · NL: houtschroeven) | owner |
| Tools to build it | circular saw, jigsaw (FR: scie sauteuse · NL: decoupeerzaag), sander (FR: ponceuse · NL: schuurmachine), drill/driver (FR: perceuse-visseuse · NL: accuboormachine), clamps, sawhorses (FR: tréteaux · NL: zaagbokken) (all owned); shop cutting service for sheets | `docs/workshop/tools.md` |
| Built without a workbench | on sawhorses or the ground | follows from being the first project |
| Budget | €600 or more for the bench, tools excluded | owner |

## 3. Functions

Priority: must / should / could / won't. Status: decided / proposed / open.

| # | Function | Priority | How it would be met | Status |
|---|---|---|---|---|
| F1 | Flat, rigid work and assembly surface | must | Two layers of 18 mm exterior-glued plywood (FR: contreplaqué · NL: multiplex) on a rail frame | decided |
| F2 | Rolls in and out of the bay, stays put in use | must | Four swivel casters with brake (FR: roulettes pivotantes à frein · NL: zwenkwielen met rem) Ø100 mm that lock wheel and swivel; legs designed so a lifting mechanism can be added later | decided |
| F3 | Survives outdoors under a roof | must | Exterior-glued sheets, sealed edges, finish on all faces, coated screws | decided |
| F4 | Holds a workpiece: clamping | must | Top overhangs the frame by 50 mm on all four sides | decided |
| F5 | Holds a workpiece: vise | must | Small front vise (FR: presse d'établi · NL: voortang) with a cast-iron carriage and a wooden jaw, on the front, left of centre; an engineer's vise (FR: étau · NL: bankschroef) on a removable board for metal and small parts | decided |
| F6 | Holds a workpiece: dog holes (FR: trous de butée · NL: bankhaakgaten) | should | Ø20 mm holes on a 96 mm grid over part of the top, with bench dogs (FR: butées d'établi · NL: bankhaken) and through-hole clamps | decided |
| F7 | Replaceable work surface | should | 3 mm hardboard (FR: isorel · NL: hardboard) skin, screwed on, renewed when worn | decided |
| F8 | Crosscutting boards | must | Circular saw with a square (FR: équerre · NL: winkelhaak) or crosscut jig on the top | decided |
| F9 | Miter saw (FR: scie à onglet · NL: afkortzaag) position | could | No miter saw is owned. When one is bought it stands on one end of the top when needed and is stored elsewhere; nothing is built for it | decided |
| F10 | Sheet goods and long rips | must | Saw on top with a straightedge guide on sacrificial support; see section 5 | decided |
| F11 | Router table (FR: table de défonceuse · NL: freestafel) | should | A framed opening for an insert plate (FR: plaque d'insertion · NL: inlegplaat), built now and closed by a flush filler panel until a router (FR: défonceuse · NL: bovenfrees) is bought | decided |
| F12 | Storage | should | One full-width lower shelf; a clamp rack on one end | decided |
| F13 | Power | should | Outdoor-rated switched socket strip (FR: bloc multiprise · NL: stekkerdoos) fixed under the overhang, cable hook | decided |
| F14 | Dust | should | Space kept on the lower shelf for a shop vacuum (FR: aspirateur d'atelier · NL: bouwstofzuiger) (purchase planned), sized when the model is known | decided |
| F15 | Support for long stock | should | Two lift-off wings that hook onto the ends and are stored off the bench | decided |
| F16 | Weather cover | could | Fitted cover over the top when parked | decided |
| F17 | Built-in table saw (FR: scie sur table · NL: tafelzaag) | won't | Not built. See section 5 | decided |
| F18 | Tool storage on the bench | won't | Power tools are stored indoors: condensation under a roof rusts them | decided |

## 4. Tools and the bench

How each tool relates to the bench, and how much it would really be used for this kind of work. Detail
and sources: [tool guide](../../docs/workshop/tool-guide.md).

| Tool | Owned? | Used with the bench for | Use | Verdict |
|---|---|---|---|---|
| Circular saw (FR: scie circulaire · NL: cirkelzaag) | yes, blade 160–190 mm | Crosscuts with a square; sheets and rips with a straightedge guide. Cuts the 44 mm frame timber in one pass | high | core |
| Drill/driver (FR: perceuse-visseuse · NL: accuboormachine) | yes | Every joint | high | core |
| Jigsaw (FR: scie sauteuse · NL: decoupeerzaag) | yes | Notches, cut-outs, curves | medium | core |
| Sander (FR: ponceuse · NL: schuurmachine) | yes | Surface prep, easing edges | high | core |
| Clamps (FR: serre-joints · NL: lijmklemmen) | yes | Holding guides and work to the overhang | high | core |
| Vise (FR: étau, presse d'établi · NL: bankschroef, voortang) | no | Holding boards on edge and upright | high once fitted | core, buy with the bench |
| Bench dogs Ø20 mm (FR: butées d'établi · NL: bankhaken) | no | Holding flat work on the top | medium–high | high value, cheap |
| Miter saw (FR: scie à onglet · NL: afkortzaag) | no | Repeat crosscuts of frame timber | medium; high on slat-heavy projects | useful, not essential — give it a place, do not build the bench around it |
| Router (FR: défonceuse · NL: bovenfrees) | no | Rounding edges (matters outdoors), flush trimming; later grooves | medium hand-held; low in a table at first | useful early hand-held; the opening for a table insert is built now |
| Plunge saw + rail (FR: scie plongeante sur rail · NL: invalzaag met geleiderail) | no | Sheet goods, long rips, with far better dust control | medium–high | first cutting upgrade to consider |
| Pocket-hole jig (FR: gabarit pour vis en biais · NL: pocket-hole boormal) | no | Fast hidden screw joints | medium | optional |
| Shop vacuum (FR: aspirateur d'atelier · NL: bouwstofzuiger) | no, purchase planned | Dust from sander and saws | high | high value |
| Table saw (FR: scie sur table · NL: tafelzaag) | no | Narrow and repeat rips | low for now | later, only if rips become routine |
| Planer (FR: raboteuse · NL: vandiktebank), jointer (FR: dégauchisseuse · NL: vlakbank), bandsaw (FR: scie à ruban · NL: lintzaag), drill press (FR: perceuse à colonne · NL: kolomboormachine) | no | Rough timber, resawing | very low with planed stock | not needed |

## 5. Cutting sheets and rips: the circular saw question

The idea raised was to fix the existing circular saw to the bench, blade up, as a makeshift table saw.
Three ways to cover the same need:

| Option | What it is | Risk | Cost |
|---|---|---|---|
| **A. Saw on top, guided** (recommended) | The saw is used the right way up, running along a home-made plywood straightedge; the sheet lies on sacrificial battens (FR: tasseaux · NL: latten) or foam on the bench. A hinged rail over the dog holes can come later for repeat square cuts. A budget plunge saw with rail is the upgrade | As safe as normal circular-saw use; guard and trigger work as designed | about €10 for the guide; €120–150 for a plunge saw later |
| B. Purpose-built saw table | A commercial table made to take a hand-held saw underneath, with its own guard, safety switch and a riving-knife (FR: couteau diviseur · NL: spouwmes) requirement. It would stand on or beside the bench | Acceptable when used as its manual says, and only with a saw that has a riving knife | about €240–450 |
| C. Home-made inverted saw in the bench | Saw screwed under an insert plate, trigger tied on, switched at the plug | **High.** No blade guard (FR: protège-lame · NL: beschermkap), usually no riving knife, trigger locked on, no protection against restarting after a power cut, improvised fence. The saw's manual forbids it. Kickback on narrow rips is the typical injury | low |

**Decided 2026-12-27: option A.** The top is designed so that nothing prevents B or a real jobsite saw
later. Option C is documented because it was asked about; it is not built. Most of the
need for ripping disappears when parts are designed around the widths timber is sold in.

## 6. Proposals

Each is a starting point with its reason. Items marked decided were chosen by the owner; the rest are
open to change until the spec is approved.

**Size**

- **Width 1500 mm** for the top. Leaves 1200 mm of bay for the wings or for standing room.
- **Depth 750 mm** (decided). Parked against the back of the bay, the bench is worked from the
  front; reach across is comfortable to about 700–800 mm (an estimate, not a sourced figure). A full
  1000 mm would fill the bay and leave the back strip out of reach.
- **Height 900 mm** (decided), floor to the top of the work surface. Published references give about
  915 mm as the common standard, lower (about 850 mm) for hand planing and higher for detail and
  power-tool work. A miter saw standing on the top has its table above bench height, so long stock
  then needs support blocks as high as the saw's table.

**Top**

- Two layers of 18 mm exterior-glued plywood, glued with D4 wood glue (FR: colle à bois · NL:
  houtlijm) and screwed: 36 mm. A published basic bench uses the same build.
- A 3 mm hardboard skin on top, screwed so it can be replaced.
- Overhang of 50 mm beyond the frame on all four sides, for clamps.
- Dog holes Ø20 mm on a 96 mm grid over one zone. In a 36 mm top, dogs work, and clamps work when fed
  from below, but some surface clamps are too short: either choose clamps to suit or leave the dog
  zone single thickness. To settle while modelling.
- Plywood grade: the budget allows better than pine construction plywood. The thickness stays 18 mm
  per layer whatever the grade, so the choice is made during sourcing and does not change the design.
- **A framed opening for a router insert plate** (decided), closed by a flush filler panel until a
  router is bought. A flush plate normally sits in a rebate cut with a router, and none is owned. So
  the opening goes through the full thickness, cut with the jigsaw, and is cut smaller in the lower
  layer than in the upper one: the rim of the lower layer left all round is the ledge the plate or
  filler rests on. Its size follows an insert plate chosen during sourcing. It sits clear of the
  rails, the vise and the dog-hole zone. It is one more joint in the top: its edges are sealed like
  the outer ones.

**Frame**

- Legs and rails from planed spruce 44×94 (FR: épicéa raboté · NL: vuren geschaafd), designed around
  that width so nothing is ripped.
- Rails at two heights on every side, and the lower shelf screwed down as a stiffening panel, so the
  frame does not rack. No diagonal braces (the current model cannot draw them, and panels do the job).
- Joints screwed through face grain where they carry load, not only into end grain.

**Mobility**

- Four swivel casters with brakes, Ø100 mm: the floor is smooth and flat, so larger wheels and
  levelling feet are not needed. Each is rated so that three of them carry the whole loaded bench,
  a person on the top included.
- Caster build height (128 mm for the Ø100 mm one in the catalogue) is part of the working height.
- The bench is kept still by locking the casters (decided). The legs leave room to add a lifting
  mechanism later if locked casters prove too lively for sawing by hand.

**Workholding**

- A small front vise (about €70–115): cast-iron carriage, steel front plate, wooden jaw made from
  offcuts. It sits on the front, left of centre, and closes against the front edge of the top, so
  long work clamps along that edge. Needs a spacer block under the top.
- Four Ø20 mm dogs and two through-hole clamps.
- A screw-on planing stop.

**Wings and storage**

- Two lift-off wings (decided), level with the top when hooked onto the ends and stored off the bench.
  Bench and both wings together stay within the 2700 mm bay, so each is at most 600 mm long. How they
  hook on and are propped is settled while modelling; the clamping overhang at the ends must stay
  usable when the wings are off.
- The lower shelf holds clamps, jigs, consumables and, once bought, the shop vacuum. No power tool
  stays on the bench.

**Building it without a bench**

- Sheet goods cut to size by the shop's cutting service; boards crosscut at home on sawhorses with the
  circular saw and a square.
- Frames assembled flat on the ground, then stood up and joined.
- The top is laminated on the finished frame, which is by then the flattest surface available.

## 7. Open questions

None is left on what the bench must do. The five points left to sourcing and modelling (S1–S5) are
settled in section 8 and explained in the project [README](README.md); they, and the design review
there, await the owner's confirmation before anything is bought.

## 8. Decisions

- 2026-12-27 — Plans are generated from a data-first model with OpenSCAD renders
  ([why](../../docs/references/cad-options.md)).
- 2026-12-27 — Sheets and rips are cut with the saw on top, guided (option A). No inverted saw.
- 2026-12-27 — Four locking swivel casters; the legs leave room for a lifting mechanism later.
- 2026-12-27 — Top depth 750 mm.
- 2026-12-27 — Owned and confirmed: drill/driver, clamps, sawhorses. Router and miter saw are not owned.
- 2026-12-27 — Power tools are not stored on the bench (condensation under a roof).
- 2026-12-27 — Working height 900 mm.
- 2026-12-27 — Floor is smooth and flat: Ø100 mm casters, no levelling feet.
- 2026-12-27 — Budget €600 or more, so the top may use a better plywood than pine.
- 2026-12-27 — Design load: a person on the top, about 150 kg, besides work and tools.
- 2026-12-27 — A miter saw, once bought, stands on the top when needed. No lowered bay.
- 2026-12-27 — The router insert opening is framed now, against the recommendation to leave the top
  whole until a router is owned. It is built without a router: through opening, plate on cleats.
- 2026-12-27 — Two lift-off wings are part of version 1.
- 2026-12-27 — A shop vacuum is not owned; its purchase is planned and space is kept for it.
- 2026-12-27 — Spec approved by the owner, functions F1–F18 as written.

Taken while modelling, awaiting the owner's confirmation at the design review:

- 2026-12-27 — The vise sits on the front, left of centre, not at a corner (changes F5): the wing
  arms use the corners under the top.
- 2026-12-27 — The vise is front-vise hardware with a wooden jaw made from offcuts: no iron-jawed
  vise with checked dimensions was found within the budget.
- 2026-12-27 — The top overhangs the frame by 50 mm on all four sides, the back included: the two
  wings are then identical, and the back edge takes clamps when the bench is rolled out.
- 2026-12-27 — The frame uses one section, 44×94; no 44×69.
- 2026-12-27 — S1: the router opening fits the 298 × 235 × 9 mm insert plate several makers share.
  No plate is bought until there is a router.
- 2026-12-27 — The plate or filler rests on a ledge left in the lower layer of the top, not on
  cleats screwed underneath (changes how F11 is built): the opening is cut smaller in the lower
  layer, so no extra part is needed.
- 2026-12-27 — S2: pine construction plywood for every panel.
- 2026-12-27 — S3: wings 550 mm long, each on two arms that slide in under the top, locked by a pin.
- 2026-12-27 — S4: the dog-hole zone keeps the full thickness of the top.
- 2026-12-27 — S5: the whole shelf is left free for the shop vacuum.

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
