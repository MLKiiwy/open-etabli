---
name: source-materials
description: Map a design's parts to stock that local shops actually sell, add or refresh items and dated prices in catalog/stock.yaml, and produce the purchase list. Use when choosing sections or sheets, when a price or availability needs checking, when the owner asks where to buy something or what a project costs.
---

# Sourcing materials

Every part references a key in `catalog/stock.yaml`. This skill keeps that file true.

## Rules

- **Buy what exists.** Choose sections, lengths and sheets from the catalogue. If the design wants
  something else, look for the nearest stocked size and change the design, not the catalogue.
- **A price needs a date and a source.** Each offer has `supplier`, `url`, `checked` (ISO date) and
  `verified`. Set `verified: true` only when the product or catalogue page itself was opened and
  read. A figure from a search-result snippet is `verified: false`.
- **One supplier for the wood.** The owner buys all the boards and sheets of a project from one
  supplier. The shopping list does this by itself: it prices the wood at `Design.wood_supplier`, or
  at the cheapest supplier that sells every board and sheet, and compares the suppliers. So an
  offer only helps if that supplier also has offers for the other wood of the design: when adding
  a supplier, add its offer for each stock key the project uses. Hardware can come from elsewhere.
- **Loyalty-card prices** go in `card_price`, beside the list `price`. Temporary promotions go in
  the offer's `note`, not in a price field.
- **Never invent a price.** Unknown is `price: null`; the shopping list then shows the line as
  unpriced and leaves it out of the total.
- **Location privacy.** The sourcing area is "greater Amsterdam". The exact reference point for
  distance is in the gitignored `CLAUDE.local.md`; do not write distances from it, or the place
  itself as the owner's location, into tracked files.
- **Three language names.** Every catalogue item has `name.en`, `name.nl` and `name.fr`. The Dutch
  name is the one on the shop label; take it from the shop page.

## Adding or refreshing an item

1. Find the product on a supplier listed in `docs/materials/suppliers.md`. Several chains refuse
   automated access; when a page cannot be opened, say so and mark the offer unverified rather than
   guessing.
2. Record the finished section in millimetres (Dutch labels state real sizes), each length offered,
   and the price per piece including VAT.
3. Add the item under `lumber`, `sheets` or `hardware`. Key format: `material-TxW` for boards,
   `material-T` for sheets.
4. Run `uv run python -m woodkit stock` to confirm the file loads, and `mise run test`.
5. If the item is a new kind of material, add a row to `docs/materials/lumber-and-sheets.md` or
   `hardware.md`, and any new term to `docs/glossary.md`.

Refresh prices when they are older than about three months or before a real purchase.

## Choosing stock for a design

- Design around widths that are sold, so nothing needs ripping: 44×69, 44×94, 44×144 and 38×89 for
  frames; 18 mm sheets for panels.
- Check outdoor suitability in the item's `outdoor` field before using a sheet material on a piece
  that lives outside.
- Compare the board plan in `bom.md` across lengths: a slightly shorter part can drop a whole board.
- Sheet parts: note which cuts the shop's cutting service can make (straight, full-length cuts only)
  and which remain to be done at home.

## The purchase list

`mise run build <project>` writes `plans/bom.md`: boards per length with a cutting order, sheets,
hardware, each with price, source and date. Before the owner goes shopping, add by hand what the
generator does not know yet — glue, finish, sandpaper, drill bits — as a short list in the reply, not
in the generated file.

State the total as "priced lines only", and name the unpriced and unverified lines. When comparing
suppliers, say that delivery and cutting fees are not in the totals, and give them where known.
