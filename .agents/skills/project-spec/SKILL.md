---
name: project-spec
description: Write or revise a project's spec.md with the owner — what the piece must do, its constraints, which tools it must work with, and open questions. Use before any modelling, when requirements change, or when the owner asks what a project should include.
---

# Project spec

The spec is the agreement on **what** is being built. Nothing is modelled until its status is
`approved`. A good spec lets a different person produce the same design decisions.

## Before asking anything

Read, in this order: the project's current `spec.md`, `docs/workshop/space.md`,
`docs/workshop/tools.md`, `docs/workshop/tool-guide.md`, `docs/materials/lumber-and-sheets.md`, and
`docs/references/plan-sources.md` for comparable designs. Do not ask the owner for something those
files already answer.

## Mandatory brief

A spec cannot be approved while any of these is unknown. Ask for the missing ones first.

| Field | Why it cannot be guessed |
|---|---|
| Purpose and main uses, in order of frequency | Drives every trade-off |
| Envelope: maximum width, depth, height, and where it lives | Hard limit |
| Indoors, outdoors, or covered outdoors | Material and finish |
| Loads: what sits on it, heaviest item, anything clamped or hammered | Section sizes |
| Must it move? How far, over what floor? | Casters, weight, stiffness |
| Tools it must host or work with, with their real sizes | Bays, heights, openings |
| Tools available to build it | What joints and cuts are possible |
| Budget ceiling, if any | Material grade |

## Interview rules

- Ask at most four questions at a time, each with concrete options and a recommendation.
- Prefer "which of these" over "what do you want". Show the consequence of each option in a phrase.
- When the owner asks whether something is worth having, answer from `tool-guide.md` with how often
  it would really be used, then let them decide.
- Record decisions in the spec as they are made, with the reason in one line.
- Never record personal details: no body measurements (record the resulting bench height instead), no
  address, no names.
- If a requested feature removes a guard or uses a tool against its manual, say so plainly, explain
  the risk, and put the safer alternative next to it. The owner decides; the spec records both.

## Structure of spec.md

1. **Status** — `draft`, `in review` or `approved`, with the date.
2. **Purpose** — two or three sentences.
3. **Constraints** — a table of hard limits with their source.
4. **Functions** — a numbered table: function, priority (must / should / could / won't), how it will
   be met, status (decided / proposed / open).
5. **Tools and the piece** — for each tool: how it is used with the piece, how often, and the verdict
   (core / optional / later).
6. **Proposals** — dimensions and construction choices proposed, each with its reason and source.
7. **Open questions** — numbered, each with options and a recommendation. Remove them as they close.
8. **Decisions** — dated one-liners.
9. **Out of scope.**

Priorities follow MoSCoW. Keep "must" short: every must-have costs material, time and complexity.

## The French file

`spec.fr.md` is the translation of `spec.md` and changes with it, in the same edit: same sections,
same tables, same numbers, same decision lines. Write the English first, then the French, then run
`mise run translations --stamp projects/<name>/spec.fr.md`. The `Status:` line is identical in both
files. When the interview is held in French, the spec is still written in English first. Tools,
materials and hardware carry their French and Dutch terms beside the name
(`docs/conventions.md`, section Languages).

## Design lock

When no open question is left that changes the structure, ask the owner to approve. On approval set
`Status: approved (YYYY-MM-DD)`. After that, changes to the spec are deliberate edits with a new
decision line — not silent adjustments made while modelling.

## Buildability check before approval

Walk through how each must-have would be made with the tools marked `owned`. If one cannot be, the
spec must say how it will be done instead (shop cutting service, a jig, or a tool to buy), or the
function drops to "could".
