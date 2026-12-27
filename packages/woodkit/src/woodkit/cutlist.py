"""Cut list: identical parts are grouped under one number."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field

from .model import Resolved


@dataclass
class CutRow:
    ref: int
    name: str
    qty: int
    length: float
    width: float
    thickness: float
    stock: str
    kind: str
    holes: int
    notches: int
    note: str
    cutouts: int = 0
    instances: list[Resolved] = field(default_factory=list)

    @property
    def sample(self) -> Resolved:
        return self.instances[0]


def build_cutlist(parts: list[Resolved]) -> list[CutRow]:
    """Group parts that are the same piece of wood. Numbers follow declaration order."""
    rows: dict[tuple, CutRow] = {}
    for r in parts:
        p = r.part
        key = (p.name, p.stock, r.length, r.width, r.thickness, p.holes, p.notches, p.cutouts)
        if key not in rows:
            rows[key] = CutRow(
                ref=len(rows) + 1, name=p.name, qty=0,
                length=r.length, width=r.width, thickness=r.thickness,
                stock=p.stock, kind=p.kind,
                holes=len(p.holes), notches=len(p.notches), note=p.note, cutouts=len(p.cutouts),
            )
        rows[key].qty += 1
        rows[key].instances.append(r)
    return list(rows.values())


def ref_of(rows: list[CutRow]) -> dict[int, int]:
    """Map a part's index in the design to its cut-list number."""
    return {inst.index: row.ref for row in rows for inst in row.instances}


def _features(row: CutRow) -> str:
    bits = []
    if row.holes:
        bits.append(f"{row.holes} hole{'s' if row.holes > 1 else ''}")
    if row.notches:
        bits.append(f"{row.notches} notch{'es' if row.notches > 1 else ''}")
    if row.cutouts:
        bits.append(f"{row.cutouts} cut-out{'s' if row.cutouts > 1 else ''}")
    if row.note:
        bits.append(row.note)
    return ", ".join(bits)


def cutlist_csv(rows: list[CutRow]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["no", "name", "qty", "length_mm", "width_mm", "thickness_mm", "stock", "features"])
    for r in rows:
        w.writerow([r.ref, r.name, r.qty, f"{r.length:g}", f"{r.width:g}", f"{r.thickness:g}",
                    r.stock, _features(r)])
    return buf.getvalue()


def cutlist_md(rows: list[CutRow], title: str) -> str:
    lines = [
        f"# Cut list — {title}",
        "",
        "All dimensions in millimetres. Generated from `model/design.py`; do not edit.",
        "",
        "| No. | Part | Qty | Length | Width | Thickness | Stock | Features |",
        "|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r.ref} | {r.name} | {r.qty} | {r.length:g} | {r.width:g} | {r.thickness:g} "
            f"| `{r.stock}` | {_features(r)} |"
        )
    lines += ["", f"{sum(r.qty for r in rows)} pieces, {len(rows)} different parts.", ""]
    return "\n".join(lines)
