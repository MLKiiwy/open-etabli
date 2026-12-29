"""Design checks. They return findings and never raise: a failed check is data."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .i18n import has
from .model import Design, Resolved, bounds

TOL = 0.5  # mm; overlaps or overruns smaller than this are ignored


@dataclass(frozen=True)
class Finding:
    severity: str  # "error" | "warn" | "info"
    code: str
    message: str
    parts: tuple[str, ...] = ()

    def as_dict(self) -> dict:
        return asdict(self)


def run_checks(design: Design, parts: list[Resolved]) -> list[Finding]:
    out: list[Finding] = []
    out += check_stock_fit(design, parts)
    out += check_features(parts)
    out += check_collisions(parts)
    out += check_envelope(design, parts)
    out += check_translations(design)
    return out


def check_translations(design: Design) -> list[Finding]:
    """Every text of the design that the French plan pack prints needs a French version."""
    texts = [design.title, *design.notes]
    for part in design.parts:
        texts += [part.name, part.note]
    texts += [h.note for h in design.hardware]
    missing = list(dict.fromkeys(str(x) for x in texts if x and not has(x, "fr")))
    return [Finding("warn", "untranslated",
                    f'no French text for "{text}": write it as Text("…", fr="…") in design.py')
            for text in missing]


def check_stock_fit(design: Design, parts: list[Resolved]) -> list[Finding]:
    out = []
    for r in parts:
        s = r.stock
        if s.kind == "lumber":
            longest = max(s.lengths) - design.end_trim
            if r.length > longest + TOL:
                out.append(Finding(
                    "error", "too-long",
                    f"{r.part.name}: {r.length:g} mm is longer than the longest {s.key} sold "
                    f"({max(s.lengths):g} mm, minus {design.end_trim:g} mm end trim)",
                    (r.part.name,),
                ))
            if r.part.width is not None and abs(r.part.width - (s.width or 0)) > TOL:
                out.append(Finding(
                    "warn", "ripped-board",
                    f"{r.part.name}: width {r.part.width:g} mm differs from the stock width "
                    f"{s.width:g} mm, so the board must be ripped lengthwise",
                    (r.part.name,),
                ))
        elif s.kind == "sheet" and s.sheet:
            long_side, short_side = max(r.length, r.width), min(r.length, r.width)
            if long_side > max(s.sheet) + TOL or short_side > min(s.sheet) + TOL:
                out.append(Finding(
                    "error", "too-big-for-sheet",
                    f"{r.part.name}: {r.length:g} × {r.width:g} mm does not fit a "
                    f"{s.sheet[0]:g} × {s.sheet[1]:g} mm sheet of {s.key}",
                    (r.part.name,),
                ))
    return out


def check_features(parts: list[Resolved]) -> list[Finding]:
    out = []
    for r in parts:
        for h in r.part.holes:
            x, y = r.hole_xy(h)
            across = r.width if h.face == "face" else r.thickness
            through = r.thickness if h.face == "face" else r.width
            if not (h.d / 2 <= x <= r.length - h.d / 2 and h.d / 2 <= y <= across - h.d / 2):
                out.append(Finding(
                    "error", "hole-outside",
                    f"{r.part.name}: Ø{h.d:g} hole at ({x:g}, {y:g}) breaks out of the part",
                    (r.part.name,),
                ))
            if h.depth is not None and h.depth > through + TOL:
                out.append(Finding(
                    "error", "hole-too-deep",
                    f"{r.part.name}: blind hole depth {h.depth:g} mm exceeds {through:g} mm",
                    (r.part.name,),
                ))
        for n in r.part.notches:
            x0, x1 = r.notch_span(n)
            if x0 < -TOL or x1 > r.length + TOL or n.depth > r.width + TOL or n.depth <= 0:
                out.append(Finding(
                    "error", "notch-outside",
                    f"{r.part.name}: notch {n.length:g} × {n.depth:g} at {x0:g} mm is outside the part",
                    (r.part.name,),
                ))
        for c in r.part.cutouts:
            if (c.length <= 0 or c.width <= 0 or c.x <= TOL or c.y <= TOL
                    or c.x + c.length >= r.length - TOL or c.y + c.width >= r.width - TOL):
                out.append(Finding(
                    "error", "cutout-outside",
                    f"{r.part.name}: cut-out {c.length:g} × {c.width:g} at ({c.x:g}, {c.y:g}) "
                    f"is not inside the part",
                    (r.part.name,),
                ))
    return out


def _overlap(a_lo, a_hi, b_lo, b_hi):
    lo = tuple(max(a_lo[i], b_lo[i]) for i in range(3))
    hi = tuple(min(a_hi[i], b_hi[i]) for i in range(3))
    if all(hi[i] - lo[i] > TOL for i in range(3)):
        return lo, hi
    return None


def _inside(inner, outer) -> bool:
    (ilo, ihi), (olo, ohi) = inner, outer
    return all(ilo[i] >= olo[i] - TOL and ihi[i] <= ohi[i] + TOL for i in range(3))


def check_collisions(parts: list[Resolved]) -> list[Finding]:
    """Two parts may touch but not occupy the same space, unless a notch makes room."""
    out = []
    for i, a in enumerate(parts):
        for b in parts[i + 1:]:
            ov = _overlap(a.lo, a.hi, b.lo, b.hi)
            if ov is None:
                continue
            if any(_inside(ov, box) for box in a.notch_boxes() + b.notch_boxes()):
                continue
            size = tuple(round(ov[1][k] - ov[0][k], 1) for k in range(3))
            out.append(Finding(
                "error", "collision",
                f"{a.part.name} (#{a.index + 1}) and {b.part.name} (#{b.index + 1}) overlap by "
                f"{size[0]:g} × {size[1]:g} × {size[2]:g} mm at "
                f"({ov[0][0]:g}, {ov[0][1]:g}, {ov[0][2]:g})",
                (a.part.name, b.part.name),
            ))
    return out


def check_envelope(design: Design, parts: list[Resolved]) -> list[Finding]:
    if not parts:
        return [Finding("error", "empty", "the design has no parts")]
    lo, hi = bounds(parts)
    if design.ground is not None:
        lo = (lo[0], lo[1], min(lo[2], design.ground))
    size = tuple(hi[i] - lo[i] for i in range(3))
    basis = "height from the floor" if design.ground is not None else "wood only"
    out = [Finding(
        "info", "overall-size",
        f"overall size {size[0]:g} × {size[1]:g} × {size[2]:g} mm (width × depth × height, {basis})",
    )]
    if design.envelope:
        for i, name in enumerate(("width", "depth", "height")):
            if size[i] > design.envelope[i] + TOL:
                out.append(Finding(
                    "error", "envelope",
                    f"{name} {size[i]:g} mm exceeds the allowed {design.envelope[i]:g} mm",
                ))
    return out
