"""Shopping list: how many boards of which length, how many sheets, which hardware."""

from __future__ import annotations

from dataclasses import dataclass, field

from .cutlist import CutRow
from .i18n import money, percent, say, stock_label, t
from .model import Design
from .stock import Catalog, Offer, Stock


@dataclass
class BoardPlan:
    stock: Stock
    buy_length: float
    boards: list[list[float]]  # pieces cut from each bought board
    offer: Offer | None

    @property
    def count(self) -> int:
        return len(self.boards)

    @property
    def used(self) -> float:
        return sum(sum(b) for b in self.boards)

    @property
    def waste_pct(self) -> float:
        return 100 * (1 - self.used / (self.count * self.buy_length))

    @property
    def cost(self) -> float | None:
        return None if not self.offer or self.offer.price is None else self.count * self.offer.price

    @property
    def card_cost(self) -> float | None:
        return None if self.cost is None else self.count * self.offer.with_card


@dataclass
class SheetPlan:
    stock: Stock
    sheets: int
    pieces: int
    area_used: float
    offer: Offer | None

    @property
    def waste_pct(self) -> float:
        total = self.sheets * self.stock.sheet[0] * self.stock.sheet[1]
        return 100 * (1 - self.area_used / total)

    @property
    def cost(self) -> float | None:
        return None if not self.offer or self.offer.price is None else self.sheets * self.offer.price

    @property
    def card_cost(self) -> float | None:
        return None if self.cost is None else self.sheets * self.offer.with_card


@dataclass
class HardwareLine:
    stock: Stock | None
    key: str
    qty: int
    note: str
    offer: Offer | None

    @property
    def cost(self) -> float | None:
        return None if not self.offer or self.offer.price is None else self.qty * self.offer.price


@dataclass
class WoodQuote:
    """All the boards and sheets of a design, bought from one supplier."""

    supplier: str
    boards: list[BoardPlan] = field(default_factory=list)
    sheets: list[SheetPlan] = field(default_factory=list)
    missing: list[Stock] = field(default_factory=list)  # no priced offer here, or no length long enough

    @property
    def lines(self):
        return [*self.boards, *self.sheets]

    @property
    def complete(self) -> bool:
        return not self.missing

    @property
    def total(self) -> float:
        return sum(line.cost or 0 for line in self.lines)

    @property
    def card_total(self) -> float:
        """The total with the shop's free loyalty card, where the catalogue has such a price."""
        return sum(line.card_cost or 0 for line in self.lines)

    @property
    def unverified(self) -> int:
        return sum(1 for line in self.lines if line.offer and not line.offer.verified)


@dataclass
class Bom:
    boards: list[BoardPlan] = field(default_factory=list)
    sheets: list[SheetPlan] = field(default_factory=list)
    hardware: list[HardwareLine] = field(default_factory=list)
    quotes: list[WoodQuote] = field(default_factory=list)  # the wood priced at each supplier
    wood_supplier: str | None = None  # the supplier the boards and sheets above are priced at

    @property
    def lines(self):
        return [*self.boards, *self.sheets, *self.hardware]

    @property
    def total(self) -> float:
        return sum(line.cost or 0 for line in self.lines)

    @property
    def unpriced(self) -> int:
        return sum(1 for line in self.lines if line.cost is None)

    @property
    def unverified(self) -> int:
        return sum(1 for line in self.lines if line.offer and line.cost is not None and not line.offer.verified)


def pack_lengths(pieces: list[float], stock_length: float, kerf: float, end_trim: float) -> list[list[float]] | None:
    """First-fit decreasing. Every cut after the first on a board costs one kerf.

    Returns the pieces per board, or None if a piece is longer than the usable length.
    """
    usable = stock_length - end_trim
    boards: list[list[float]] = []
    remaining: list[float] = []
    for piece in sorted(pieces, reverse=True):
        if piece > usable + 1e-6:
            return None
        for i, room in enumerate(remaining):
            if piece + kerf <= room + 1e-6:
                boards[i].append(piece)
                remaining[i] = room - piece - kerf
                break
        else:
            boards.append([piece])
            remaining.append(usable - piece)
    return boards


def plan_boards(stock: Stock, pieces: list[float], kerf: float, end_trim: float,
                supplier: str | None = None) -> BoardPlan | None:
    """Pick the single stock length that is cheapest (or wastes least when unpriced); ties go to the shorter board.

    With a supplier, only the lengths that supplier sells are considered.
    """
    best: BoardPlan | None = None
    best_key = None
    for length in stock.lengths_from(supplier):
        boards = pack_lengths(pieces, length, kerf, end_trim)
        if boards is None:
            continue
        plan = BoardPlan(stock, length, boards, stock.best_offer(length, supplier))
        # equal cost: least wood bought, then the shorter board, which is easier to carry home
        key = (plan.cost is None, round(plan.cost, 2) if plan.cost is not None else 0, plan.count * length, length)
        if best_key is None or key < best_key:
            best, best_key = plan, key
    return best


def _shelf_pack(items: list[tuple[float, float]], sheet_l: float, sheet_w: float, kerf: float) -> int:
    """items are (length along the sheet, height across it), already oriented."""
    items = sorted(items, key=lambda r: (r[1], r[0]), reverse=True)  # tallest shelves first
    sheets: list[list[list[float]]] = []  # per sheet: shelves as [height, used_length]
    for length, height in items:
        placed = False
        for shelves in sheets:
            for shelf in shelves:
                if height <= shelf[0] + 1e-6 and shelf[1] + kerf + length <= sheet_l + 1e-6:
                    shelf[1] += kerf + length
                    placed = True
                    break
            if placed:
                break
            used_w = sum(s[0] for s in shelves) + kerf * len(shelves)
            if used_w + height <= sheet_w + 1e-6:
                shelves.append([height, length])
                placed = True
                break
        if not placed:
            sheets.append([[height, length]])
    return len(sheets)


def pack_sheets(rects: list[tuple[float, float]], sheet: tuple[float, float], kerf: float) -> int | None:
    """Shelf packing (always cuttable with straight full-width cuts). Returns the sheet count.

    Pieces may be rotated: both "long side along the sheet" and "long side across the
    sheet where it fits" are tried and the better result kept. This is a count for the
    shopping list, not a cutting diagram, and it is not guaranteed to be the minimum.
    """
    sheet_l, sheet_w = max(sheet), min(sheet)
    along, across = [], []
    for a, b in rects:
        long_side, short_side = max(a, b), min(a, b)
        if long_side > sheet_l + 1e-6 or short_side > sheet_w + 1e-6:
            return None
        along.append((long_side, short_side))
        across.append((short_side, long_side) if long_side <= sheet_w + 1e-6 else (long_side, short_side))
    return min(_shelf_pack(along, sheet_l, sheet_w, kerf), _shelf_pack(across, sheet_l, sheet_w, kerf))


def _wood(design: Design, by_stock: dict[str, list[CutRow]], catalog: Catalog,
          supplier: str | None) -> WoodQuote:
    """Plan every board and sheet with one supplier's offers (any supplier when None)."""
    quote = WoodQuote(supplier or "")
    for key, group in by_stock.items():
        stock = catalog.get(key)
        if stock is None:
            continue
        if stock.kind == "lumber":
            pieces = [r.length for r in group for _ in range(r.qty)]
            plan = plan_boards(stock, pieces, design.kerf, design.end_trim, supplier)
            if plan and (supplier is None or plan.cost is not None):
                quote.boards.append(plan)
            else:
                quote.missing.append(stock)
        elif stock.kind == "sheet" and stock.sheet:
            rects = [(r.length, r.width) for r in group for _ in range(r.qty)]
            count = pack_sheets(rects, stock.sheet, design.kerf)
            offer = stock.best_offer(supplier=supplier)
            if count and (supplier is None or (offer and offer.price is not None)):
                quote.sheets.append(SheetPlan(stock, count, len(rects), sum(a * b for a, b in rects), offer))
            elif count:
                quote.missing.append(stock)
    return quote


def build_bom(design: Design, rows: list[CutRow], catalog: Catalog) -> Bom:
    """Boards and sheets are priced at one supplier, so the wood is a single order.

    That supplier is `design.wood_supplier`, else the cheapest one that sells every board and
    sheet of the design. Lines it cannot supply fall back to the cheapest offer anywhere.
    """
    bom = Bom()
    by_stock: dict[str, list[CutRow]] = {}
    for row in rows:
        by_stock.setdefault(row.stock, []).append(row)
    anywhere = _wood(design, by_stock, catalog, None)
    wood = [line.stock for line in anywhere.lines]
    suppliers = list(dict.fromkeys(s for stock in wood for s in stock.suppliers))
    bom.quotes = [_wood(design, by_stock, catalog, s) for s in suppliers]
    chosen = next((q for q in bom.quotes if q.supplier == design.wood_supplier), None)
    if chosen is None:
        complete = [q for q in bom.quotes if q.complete]
        chosen = min(complete, key=lambda q: q.total) if complete else None
    if chosen is None:
        bom.boards, bom.sheets = anywhere.boards, anywhere.sheets
    else:
        bom.wood_supplier = chosen.supplier
        own = {line.stock.key: line for line in chosen.lines}
        bom.boards = [own.get(p.stock.key, p) for p in anywhere.boards]
        bom.sheets = [own.get(s.stock.key, s) for s in anywhere.sheets]
    for h in design.hardware:
        stock = catalog.get(h.key)
        bom.hardware.append(HardwareLine(stock, h.key, h.qty, h.note, stock.best_offer() if stock else None))
    return bom


def _source(offer: Offer | None, lang: str) -> str:
    if offer is None:
        return t("no offer in catalogue", lang)
    name = f"[{offer.supplier}]({offer.url})" if offer.url else offer.supplier
    flag = "" if offer.verified else f" ({t('unverified', lang)})"
    return f"{name}, {offer.checked or t('undated', lang)}{flag}"


def bom_md(bom: Bom, design: Design, lang: str = "en") -> str:
    def price(offer: Offer | None) -> str:
        return money(offer.price if offer else None, lang)

    colon = " :" if lang == "fr" else ":"

    def head(*columns: str) -> str:
        return "| " + " | ".join(t(c, lang) for c in columns) + " |"

    out = [
        "# " + t("Shopping list — {title}", lang, title=say(design.title, lang)),
        "",
        t("**English** · [Français]({name}.fr.md)", lang, name="bom"),
        "",
        t("Generated from `model/design.py` and `catalog/stock.yaml`; do not edit.", lang),
        t("Board lengths allow {kerf:g} mm per saw cut and {trim:g} mm per board for squaring an end.",
          lang, kerf=design.kerf, trim=design.end_trim),
        "",
    ]
    if bom.boards:
        out += [
            "## " + t("Boards", lang),
            "",
            head("Stock", "Buy", "Each", "Cost", "Waste", "Price source"),
            "|---|---|---:|---:|---:|---|",
        ]
        for p in bom.boards:
            out.append(
                f"| {stock_label(p.stock, lang)} (`{p.stock.key}`) | {p.count} × {p.buy_length:g} mm "
                f"| {price(p.offer)} | {money(p.cost, lang)} "
                f"| {percent(p.waste_pct, lang)} | {_source(p.offer, lang)} |"
            )
        out += ["", t("How to cut each board:", lang), ""]
        for p in bom.boards:
            for i, pieces in enumerate(p.boards, 1):
                out.append(f"- `{p.stock.key}` {t('board', lang)} {i} ({p.buy_length:g} mm){colon} "
                           + " + ".join(f"{x:g}" for x in pieces))
        out.append("")
    if bom.sheets:
        out += [
            "## " + t("Sheets", lang),
            "",
            head("Stock", "Buy", "Each", "Cost", "Waste", "Price source"),
            "|---|---|---:|---:|---:|---|",
        ]
        for s in bom.sheets:
            out.append(
                f"| {stock_label(s.stock, lang)} (`{s.stock.key}`) "
                f"| {s.sheets} × {s.stock.sheet[0]:g} × {s.stock.sheet[1]:g} mm "
                f"({s.pieces} {t('pieces', lang)}) | {price(s.offer)} | {money(s.cost, lang)} "
                f"| {percent(s.waste_pct, lang)} | {_source(s.offer, lang)} |"
            )
        out.append("")
    if len(bom.quotes) > 1 or (bom.quotes and not bom.wood_supplier):
        out += ["## " + t("All the wood from one supplier", lang), ""]
        if bom.wood_supplier:
            out.append(t("The boards and sheets above are priced at {supplier}, so the wood is a single "
                         "order. The same list at each supplier in the catalogue:", lang,
                         supplier=bom.wood_supplier))
        else:
            out.append(t("No supplier in the catalogue sells every board and sheet, so each line above "
                         "takes the cheapest offer. What each supplier covers:", lang))
        out += ["", head("Supplier", "Boards", "Sheets", "Wood total", "With the shop's free card", "Remarks"),
                "|---|---|---|---:|---:|---|"]
        for q in sorted(bom.quotes, key=lambda q: (not q.complete, q.total)):
            remarks = []
            if q.supplier == bom.wood_supplier:
                remarks.append(t("used above", lang))
            if q.missing:
                remarks.append(t("no price for", lang) + colon + " "
                               + ", ".join(s.names.get(lang, s.label) for s in q.missing))
            if q.unverified:
                remarks.append(t("{n} price(s) are unverified", lang, n=q.unverified))
            boards = ", ".join(f"{p.count} × {p.stock.thickness:g}×{p.stock.width:g} × {p.buy_length:g} mm"
                               for p in q.boards) or "—"
            sheets = ", ".join(f"{s.sheets} × {s.stock.thickness:g} mm" for s in q.sheets) or "—"
            card = money(q.card_total, lang) if q.complete and abs(q.card_total - q.total) > 0.005 else "—"
            out.append(f"| {q.supplier} | {boards} | {sheets} "
                       f"| {money(q.total, lang) if q.complete else '—'} | {card} "
                       f"| {('; ' if lang == 'en' else ' ; ').join(remarks)} |")
        out += ["", t("Delivery and cutting fees are not in these totals. The supplier is chosen on the "
                      "list price; set `wood_supplier` in `design.py` to name another.", lang), ""]
    if bom.hardware:
        out += [
            "## " + t("Hardware", lang),
            "",
            head("Item", "Qty", "Each", "Cost", "Price source"),
            "|---|---:|---:|---:|---|",
        ]
        for h in bom.hardware:
            label = (f"{stock_label(h.stock, lang)} (`{h.key}`)" if h.stock
                     else f"`{h.key}` — {t('not in catalogue', lang)}")
            if h.note:
                label += f" — {say(h.note, lang)}"
            out.append(f"| {label} | {h.qty} | {price(h.offer)} "
                       f"| {money(h.cost, lang)} | {_source(h.offer, lang)} |")
        out.append("")
    out.append("**" + t("Total of priced lines: {total}", lang, total=money(bom.total, lang)) + "**")
    caveats = []
    if bom.unpriced:
        caveats.append(t("{n} line(s) have no price and are not in the total", lang, n=bom.unpriced))
    if bom.unverified:
        caveats.append(t("{n} price(s) are unverified", lang, n=bom.unverified))
    if caveats:
        out += ["", t("Note: {caveats}. Check prices in the shop before buying.", lang,
                      caveats="; ".join(caveats) if lang == "en" else " ; ".join(caveats))]
    out.append("")
    return "\n".join(out)
