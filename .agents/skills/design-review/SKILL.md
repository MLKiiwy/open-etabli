---
name: design-review
description: Review a woodworking design for strength, stiffness, stability on casters, ergonomics, weather resistance, buildability with the tools owned, and safety. Use after modelling and before the owner buys material, or when asked whether a design is strong, stable, safe or practical enough.
---

# Design review

The automatic checks cover geometry only (collisions, envelope, stock fit). Everything below is a
review by reading the model, the spec and the renders. This is hobby-level guidance: say so, and never
present a judgement as an engineering calculation.

## How to report

One finding per line: severity (blocker / should fix / note), what was looked at, the measured value
from the model, the rule of thumb it was compared with and where that rule comes from, and the
suggested change. If something could not be assessed, write "not checked" with the reason. Do not
summarise as "looks fine".

## Checklist

### Structure

- **Racking** (the frame leaning into a parallelogram). A frame of legs and rails joined with screws
  alone racks. Look for at least one of: a sheet panel fixed to the frame as a back, side or shelf;
  rails at two heights on every side; or glued, lapped joints. Casters make this worse, because the
  feet are not held by the floor.
- **Joints carrying load.** Screws into end grain are weak; flag any joint where the load is carried
  only that way. Prefer a rail resting on, or lapped onto, the side of a leg.
- **Top stiffness.** Note the longest unsupported span of the top and what it will carry. A doubled
  18 mm top is the reference build (it follows a published basic-bench design; see the workbench
  spec). Rails about 600 mm apart under it are a rule of thumb, not a calculation. Wider spans or a
  single thickness: flag it.
- **Shelf spans.** 18 mm sheet over more than about 800 mm with a heavy load sags over time; add a
  rail under the middle or a front edge strip. (Rule of thumb; no calculation is done yet.)

### On casters

- **Load per caster.** Total weight of the piece plus everything on it, divided by three, not four —
  on an uneven floor one wheel can be unloaded. Compare with the caster rating in the catalogue.
- **Tipping.** With a vise or an overhang at one edge and a heavy push or a clamped workpiece, does
  the load fall outside the wheel footprint? Casters set in from the corners reduce the footprint.
- **Parking.** How does the piece stay still in use: total-lock casters, or resting on feet? Sources
  disagree on whether locked casters are enough for planing and sawing; record which the spec chose.
- **Height.** Caster build height is part of the working height. Check the total against the spec.

### Use

- **Working height** against the spec, and flush with any hosted tool's table.
- **Reach.** Depth over about 800 mm is hard to reach across from one side.
- **Clamping.** Is there an overhang of 40–60 mm, free of rails, where a clamp can grip? Do dog holes
  have clear space beneath them for clamps and for dust to fall through?
- **Tool access.** Switches reachable, cables not across the work, dust collection possible.
- **Storage** does not block the knees or the casters' brakes.

### Outdoors under a roof

- Exterior-glued sheet material; no standard MDF or chipboard.
- Every sheet edge and all end grain sealed; all faces finished.
- Coated or stainless screws.
- No ledge or pocket where water or wet sawdust can sit.
- Power tools are not stored on it.

### Buildability

- Every cut, hole and notch can be made with tools marked `owned` in `docs/workshop/tools.md`, or
  the spec says how else.
- The first project (the workbench) can be built without a workbench: on sawhorses or the ground.
- Each assembly step leaves room for the drill and the screw; nothing has to be screwed from inside a
  closed box.
- The heaviest sub-assembly can be lifted or turned over by the people available.

### Safety

- Any setup that removes a guard, locks a trigger on, or uses a tool against its manual is a blocker
  until the owner has seen the risk and the safer alternative in writing. See the circular-saw section
  of `docs/workshop/tool-guide.md`.
- A bench-mounted powered tool needs a way to cut power without reaching under the top.
- No sharp corner at hip height; ease exposed edges.

## After the review

Blockers go back to the `wood-model` skill, or to the `project-spec` skill if the fix changes what was
agreed. Put the review's unresolved notes in the project's README under "Known limits".
