"""Shopping list: how many boards of which length, how many sheets, which hardware."""

from __future__ import annotations

from dataclasses import dataclass, field

from .cutlist import CutRow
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
class Bom:
    boards: list[BoardPlan] = field(default_factory=list)
    sheets: list[SheetPlan] = field(default_factory=list)
    hardware: list[HardwareLine] = field(default_factory=list)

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


def plan_boards(stock: Stock, pieces: list[float], kerf: float, end_trim: float) -> BoardPlan | None:
    """Pick the single stock length that is cheapest (or wastes least when unpriced)."""
    best: BoardPlan | None = None
    best_key = None
    for length in stock.lengths:
        boards = pack_lengths(pieces, length, kerf, end_trim)
        if boards is None:
            continue
        plan = BoardPlan(stock, length, boards, stock.best_offer(length))
        key = (plan.cost is None, plan.cost if plan.cost is not None else 0, plan.count * length)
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


def build_bom(design: Design, rows: list[CutRow], catalog: Catalog) -> Bom:
    bom = Bom()
    by_stock: dict[str, list[CutRow]] = {}
    for row in rows:
        by_stock.setdefault(row.stock, []).append(row)
    for key, group in by_stock.items():
        stock = catalog.get(key)
        if stock is None:
            continue
        if stock.kind == "lumber":
            pieces = [r.length for r in group for _ in range(r.qty)]
            plan = plan_boards(stock, pieces, design.kerf, design.end_trim)
            if plan:
                bom.boards.append(plan)
        elif stock.kind == "sheet" and stock.sheet:
            rects = [(r.length, r.width) for r in group for _ in range(r.qty)]
            count = pack_sheets(rects, stock.sheet, design.kerf)
            if count:
                bom.sheets.append(SheetPlan(stock, count, len(rects), sum(a * b for a, b in rects), stock.best_offer()))
    for h in design.hardware:
        stock = catalog.get(h.key)
        bom.hardware.append(HardwareLine(stock, h.key, h.qty, h.note, stock.best_offer() if stock else None))
    return bom


def _money(value: float | None) -> str:
    return "—" if value is None else f"€{value:,.2f}"


def _source(offer: Offer | None) -> str:
    if offer is None:
        return "no offer in catalogue"
    name = f"[{offer.supplier}]({offer.url})" if offer.url else offer.supplier
    flag = "" if offer.verified else " (unverified)"
    return f"{name}, {offer.checked or 'undated'}{flag}"


def bom_md(bom: Bom, design: Design) -> str:
    out = [
        f"# Shopping list — {design.title}",
        "",
        "Generated from `model/design.py` and `catalog/stock.yaml`; do not edit.",
        f"Board lengths allow {design.kerf:g} mm per saw cut and {design.end_trim:g} mm per board for squaring an end.",
        "",
    ]
    if bom.boards:
        out += [
            "## Boards",
            "",
            "| Stock | Buy | Each | Cost | Waste | Price source |",
            "|---|---|---:|---:|---:|---|",
        ]
        for p in bom.boards:
            out.append(
                f"| {p.stock.label} (`{p.stock.key}`) | {p.count} × {p.buy_length:g} mm "
                f"| {_money(p.offer.price if p.offer else None)} | {_money(p.cost)} "
                f"| {p.waste_pct:.0f}% | {_source(p.offer)} |"
            )
        out += ["", "How to cut each board:", ""]
        for p in bom.boards:
            for i, pieces in enumerate(p.boards, 1):
                out.append(f"- `{p.stock.key}` board {i} ({p.buy_length:g} mm): "
                           + " + ".join(f"{x:g}" for x in pieces))
        out.append("")
    if bom.sheets:
        out += [
            "## Sheets",
            "",
            "| Stock | Buy | Each | Cost | Waste | Price source |",
            "|---|---|---:|---:|---:|---|",
        ]
        for s in bom.sheets:
            out.append(
                f"| {s.stock.label} (`{s.stock.key}`) | {s.sheets} × {s.stock.sheet[0]:g} × {s.stock.sheet[1]:g} mm "
                f"({s.pieces} pieces) | {_money(s.offer.price if s.offer else None)} | {_money(s.cost)} "
                f"| {s.waste_pct:.0f}% | {_source(s.offer)} |"
            )
        out.append("")
    if bom.hardware:
        out += [
            "## Hardware",
            "",
            "| Item | Qty | Each | Cost | Price source |",
            "|---|---:|---:|---:|---|",
        ]
        for h in bom.hardware:
            label = f"{h.stock.label} (`{h.key}`)" if h.stock else f"`{h.key}` — not in catalogue"
            if h.note:
                label += f" — {h.note}"
            out.append(f"| {label} | {h.qty} | {_money(h.offer.price if h.offer else None)} "
                       f"| {_money(h.cost)} | {_source(h.offer)} |")
        out.append("")
    out.append(f"**Total of priced lines: {_money(bom.total)}**")
    caveats = []
    if bom.unpriced:
        caveats.append(f"{bom.unpriced} line(s) have no price and are not in the total")
    if bom.unverified:
        caveats.append(f"{bom.unverified} price(s) are unverified")
    if caveats:
        out += ["", "Note: " + "; ".join(caveats) + ". Check prices in the shop before buying."]
    out.append("")
    return "\n".join(out)
