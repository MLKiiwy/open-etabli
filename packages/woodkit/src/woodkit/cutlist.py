"""Cut list: identical parts are grouped under one number."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field

from .i18n import counted, say, t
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


def _features(row: CutRow, lang: str = "en") -> str:
    bits = []
    if row.holes:
        bits.append(counted(row.holes, "hole", lang))
    if row.notches:
        bits.append(counted(row.notches, "notch", lang))
    if row.cutouts:
        bits.append(counted(row.cutouts, "cut-out", lang))
    if row.note:
        bits.append(say(row.note, lang))
    return ", ".join(bits)


def cutlist_csv(rows: list[CutRow]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["no", "name", "qty", "length_mm", "width_mm", "thickness_mm", "stock", "features"])
    for r in rows:
        w.writerow([r.ref, r.name, r.qty, f"{r.length:g}", f"{r.width:g}", f"{r.thickness:g}",
                    r.stock, _features(r)])
    return buf.getvalue()


def cutlist_md(rows: list[CutRow], title: str, lang: str = "en") -> str:
    head = ["No.", "Part", "Qty", "Length", "Width", "Thickness", "Stock", "Features"]
    lines = [
        "# " + t("Cut list — {title}", lang, title=say(title, lang)),
        "",
        t("**English** · [Français]({name}.fr.md)", lang, name="cutlist"),
        "",
        t("All dimensions in millimetres. Generated from `model/design.py`; do not edit.", lang),
        "",
        "| " + " | ".join(t(h, lang) for h in head) + " |",
        "|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r.ref} | {say(r.name, lang)} | {r.qty} | {r.length:g} | {r.width:g} | {r.thickness:g} "
            f"| `{r.stock}` | {_features(r, lang)} |"
        )
    lines += ["", t("{pieces} pieces, {parts} different parts.", lang,
                    pieces=sum(r.qty for r in rows), parts=len(rows)), ""]
    return "\n".join(lines)
