# Workbench (FR: établi · NL: werkbank)

**English** · [Français](README.fr.md)

A mobile workbench on locking casters (FR: roulettes pivotantes à frein · NL: zwenkwielen met rem)
for a covered outdoor work area, built from Dutch shop timber and plywood (FR: contreplaqué · NL:
multiplex) with a circular saw (FR: scie circulaire · NL: cirkelzaag), a jigsaw (FR: scie sauteuse ·
NL: decoupeerzaag), a sander (FR: ponceuse · NL: schuurmachine) and a drill (FR: perceuse-visseuse ·
NL: accuboormachine). It is the first project in this repository and the bench the later projects
will be built on.

**Status: modelled, in design review.** The spec is approved and a first plan pack is generated. The
owner has not yet reviewed the design; nothing should be bought before that.

| File | Role |
|---|---|
| [spec.md](spec.md) | What the bench must do, and the decisions taken |
| [model/design.py](model/design.py) | The design: every size is here and nowhere else |
| [plans/README.md](plans/README.md) | The generated plan pack: renders, views, cut list, shopping list, part sheets |

![The bench with both wings on](plans/hero.png)

## The design in short

- **Frame.** One timber section throughout, planed spruce 44×94 (FR: épicéa raboté · NL: vuren
  geschaafd).
  Each leg is an L of two boards. Rails lap face to face onto the leg boards, glued and screwed, at
  two heights on all four sides. The legs stand on a skid at each end, with the casters under the skids.
- **Top.** Two layers of 18 mm pine construction plywood (FR: contreplaqué pin · NL: elliotis pine
  constructieplaat) glued together, under a 3 mm hardboard (FR: isorel · NL: hardboard) skin that is
  screwed on and renewed when worn. It overhangs the frame all round for clamps (FR: serre-joints ·
  NL: lijmklemmen).
- **Wings.** Two identical lift-off wings. Each has two arms that slide in under the top: an arm rests
  on a leg, is held down by the top, and is locked by a bolt (FR: boulon poêlier · NL: slotbout) pushed in
  from the front as a pin.
- **Vise.** Front vise hardware (FR: presse d'établi · NL: voortang) with a wooden jaw made from
  offcuts, on the front, left of centre.
- **Router opening.** Cut in the right-hand bay for the 298 × 235 mm insert plate
  (FR: plaque d'insertion · NL: inlegplaat) and closed by its own offcuts until a router
  (FR: défonceuse · NL: bovenfrees) is bought.
- **Dog holes** (FR: trous de butée · NL: bankhaakgaten). Ø20 mm on a 96 mm grid in the middle bay,
  through the full thickness of the top.

Sizes, the cut list and the shopping list are in the [plan pack](plans/README.md).

## What was settled while modelling

The spec left five points to sourcing and modelling. They are settled as follows, for the owner to
confirm:

| Point | Outcome | Why |
|---|---|---|
| S1 Router insert plate | The opening fits a 298 × 235 × 9 mm plate; none is bought yet | A plate is chosen with the router. One shop sells an aluminium plate with levelling screws and a plastic one in this size ([hardware](../../docs/materials/hardware.md)) |
| S2 Plywood grade | Pine construction plywood for every panel | Under a skin and a roof a dearer grade buys little; okoumé costs about five times as much per sheet |
| S3 Wings | Two arms per wing under the top, a bolt as a pin, stored off the bench | No hinge, no leg on the floor, nothing but rectangular parts |
| S4 Dog-hole zone | Full thickness | Bench dogs (FR: butées d'établi · NL: bankhaken) work in it; clamps are fed from below |
| S5 Space for a shop vacuum (FR: aspirateur d'atelier · NL: bouwstofzuiger) | The whole shelf is free; the clear height above it is on the front view | Check the vacuum against it when buying |

Three things differ from the approved spec and are recorded there as decisions awaiting confirmation:

1. **The vise is not at the corner.** The wing arms use the corners under the top, so the vise sits
   further along the front.
2. **The top overhangs at the back too.** It makes the two wings identical and gives a clamping edge
   at the back when the bench is rolled out.
3. **The vise is hardware plus a made wooden jaw**, not a vise with iron jaws: no iron-jawed vise
   with checked dimensions was found within the budget.

## Design review (2026-12-27)

A hobby-level review by reading the model, following the
[design-review checklist](../../.agents/skills/design-review/SKILL.md). The automatic checks cover
geometry only; they report no collision and no stock problem. Weights are estimated from the model's
volumes with assumed densities (spruce 450, pine plywood 550, hardboard 900 kg/m³), casters assumed
at 1.5 kg each. Nothing here is an engineering calculation, and nothing has been test-built.

| Severity | Looked at | Value from the model | Compared with | Suggested action |
|---|---|---|---|---|
| should fix | Tipping with a wing on | About 68 kg on the outer edge of one wing tips the empty bench; about 119 kg at the middle of a wing | A person leaning or sitting there | Wings carry work, not people. It is in the plan notes. A loaded shelf raises the figure |
| should fix | Screws outdoors | The screws (FR: vis à bois · NL: houtschroeven) listed are zinc-plated; the shop page gives no outdoor class | Repository rule: coated or stainless | Decide before buying: accept zinc-plated under the roof, or price A2 stainless at the same shop |
| should fix | Vise position | 460 mm from the left end of the frame | Spec F5 asked for a front corner | Confirm, or shorten the wing arms' reach and move it left |
| should fix | Vise geometry | The height of the rods and screw under the carriage is not on the shop's drawing | The holes through the rail must match it | The holes are not drawn. Buy the vise first and mark them from it |
| note | Racking | Rails at two heights on four sides, glued and screwed laps of 94 × 94 mm with four screws, shelf screwed down. No back or side panel | Checklist asks for one of: panel, rails at two heights, glued laps | Not calculated. If the bench racks in use, screw a panel from the plywood offcuts across the back |
| note | Load path | The top bears on the full-height leg boards, the legs on the skids, the skids on the casters below them. Screws into end grain only locate parts | Prefer bearing and face-to-face laps | None |
| note | Top stiffness | Doubled 18 mm; supports 400, 512 and 400 mm apart along the length, 562 mm between the long rails | Rails about 600 mm apart (rule of thumb) | None |
| note | Upper long rail | 100 kg at mid-span of one rail: about 4.6 N/mm² and 1.3 mm of sag (simple beam, stiffness assumed) | Estimate only | None. The vise holes weaken it locally; the front vise block is glued over the same length |
| note | Shelf | 562 mm between the long rails, a cross rail under the middle | About 800 mm (rule of thumb) | None |
| note | Load per caster | Bench and wings about 101 kg, a person at 150 kg, 60 kg on the shelf: 311 kg, 104 kg each on three casters | Catalogue rating 150 kg | None |
| note | Tipping forward | About 320 kg on the front edge of the empty bench | Design load of a person on the top | None. The skids run the full depth of the top for this |
| note | Parking | Four casters that lock wheel and swivel, as decided | Sources disagree on whether that is steady enough for hand planing | The skids leave room for a lifting mechanism later |
| note | Working height | 900 mm: caster, skid, leg and top | Spec | Depends on the real height of the casters bought: see the plan notes |
| note | Clamping | 50 mm overhang all round, free of rails except along the vise | 40–60 mm | None |
| note | Outdoors | Exterior-glued plywood, no MDF; the hardboard skin is the least damp-tolerant part | Checklist | Seal edges and end grain, finish all faces, expect to renew the skin |
| note | Cuts | Crosscuts of 44×94 only; rectangular panels; four corner notches and three openings with the jigsaw | Tools owned | Have the shop cut the panels |
| note | Dog holes | 21 holes of Ø20 mm through 39 mm | Must be square to the top | The hardest job in the build with a hand drill: use a drill guide (FR: guide de perçage · NL: boorgeleider) and practise on an offcut |
| note | Gluing the top | One face of 1500 × 750 mm | The wood glue (FR: colle à bois · NL: houtlijm) listed has an open time of 10 minutes at most | Do a dry run, spread with a roller, have the screws started |
| note | Assembly order | The shelf is as long as the frame, so it goes in before any upper rail; leg boards are joined before the rails cover their screws; the skids are screwed on while the end frames lie flat | Each step leaves room for the drill | Reasoned from the model, not test-built |
| note | Edges | Skid ends reach to the edge of the top at ankle height; the pin heads stand out under the front overhang | No sharp corner where the body passes | Round the skid ends and all corners of the top and wings |
| note | Router | The opening is closed until a router is bought | A bench-mounted tool needs a switch reachable without reaching under the top | Design the switch and guard with the router; not part of this version |
| not checked | Brake pedals | — | Reachable with the foot under the overhang | Needs the casters in hand |
| not checked | Power strip, weather cover, engineer's vise board, finish | Not designed and not in the shopping list | Spec F5, F13, F16, F3 | Next pass |

## Known limits of this plan pack

- No step-by-step assembly pages, no part numbers on the views, no sheet cutting diagram, no PDF.
- The caster plate screws and the vise holes are marked from the parts in hand, not drawn.
- The casters and the vise appear as grey boxes.
- Shipping is not in the prices. Four lines come from shops in Germany.

## Verify before cutting

- The build height of the casters bought (the leg length follows from it).
- The real section of the timber and the real thickness of the plywood.
- The vise: every dimension, with the part on the table.
- The insert plate, if one is bought now.

## To add by hand to the shopping list

Not known to the generator yet: exterior finish and edge sealer, sandpaper (FR: papier de verre ·
NL: schuurpapier), a paint roller (FR: rouleau à peinture · NL: verfroller) for the glue, washers
(FR: rondelles · NL: ringen) for the caster screws if needed, four bolts or coach screws (FR:
tire-fonds · NL: houtdraadbouten) for the vise carriage, and drill bits (FR: forets · NL: boren) —
Ø4 and Ø5 with a countersink (FR: fraise à chanfreiner · NL: verzinkboor), a Ø10 bit long enough to
pass three boards for the wing pins, a Ø20 bit with a drill guide (FR: guide de perçage · NL:
boorgeleider) for the dog holes, and spade bits (FR: mèches plates · NL: speedboren) for the vise
rods and screw.

Background reading:

- [Tool guide](../../docs/workshop/tool-guide.md) — which tools are worth having, and the safety
  assessment of mounting a circular saw under a bench
- [Plan sources](../../docs/references/plan-sources.md) — comparable workbench designs
- [Notes on the example plan packs](../../docs/references/example-plans.md)
