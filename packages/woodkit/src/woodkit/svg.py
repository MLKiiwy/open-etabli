"""Dimensioned 2D drawings as SVG: assembly views and one sheet per part.

Parts are axis-aligned boxes, so an orthographic view is a set of rectangles. Drawing
them far-to-near with an opaque fill gives correct visible outlines without a CAD kernel.
"""

from __future__ import annotations

from html import escape

from .cutlist import CutRow
from .model import Design, Resolved, bounds

INK = "#1a1a1a"
DIM = "#1f5fa8"
BOARD_FILL = "#f6ead4"
PANEL_FILL = "#eef0ea"
FIXTURE_FILL = "#c9ced6"
HIDDEN = "#7a7a7a"
VIEW_MIN_HOLE = 8  # mm; smaller holes (screws) are left off the assembly views
FONT = "Helvetica, Arial, sans-serif"

# view name -> (horizontal axis, vertical axis, depth axis, which end of the depth axis is near)
VIEWS = {
    "front": (0, 2, 1, "low"),   # looking from the front: near = small Y
    "side": (1, 2, 0, "high"),   # looking from the right: near = large X
    "top": (0, 1, 2, "high"),    # looking down: near = large Z, front edge at the bottom
}
VIEW_TITLES = {"front": "Front view", "side": "Side view (from the right)", "top": "Top view"}
AXIS_NAMES = "xyz"


def _f(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") or "0"


def _label(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Sketch:
    """Collects SVG elements in drawing coordinates (mm, y down) and tracks their extent."""

    def __init__(self, unit: float):
        self.u = unit
        self.items: list[str] = []
        self.x0 = self.y0 = float("inf")
        self.x1 = self.y1 = float("-inf")

    def _grow(self, x: float, y: float) -> None:
        self.x0, self.y0 = min(self.x0, x), min(self.y0, y)
        self.x1, self.y1 = max(self.x1, x), max(self.y1, y)

    def rect(self, x, y, w, h, fill="none", stroke=INK, width=0.35, dash=None):
        self._grow(x, y); self._grow(x + w, y + h)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{_f(width * self.u)}"{d}/>')

    def polygon(self, pts, fill="none", stroke=INK, width=0.35):
        for x, y in pts:
            self._grow(x, y)
        s = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        self.items.append(
            f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{_f(width * self.u)}" stroke-linejoin="round"/>')

    def line(self, xa, ya, xb, yb, stroke=INK, width=0.2, dash=None):
        self._grow(xa, ya); self._grow(xb, yb)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{_f(xa)}" y1="{_f(ya)}" x2="{_f(xb)}" y2="{_f(yb)}" stroke="{stroke}" '
            f'stroke-width="{_f(width * self.u)}"{d}/>')

    def circle(self, x, y, r, fill="#ffffff", stroke=INK, width=0.3):
        self._grow(x - r, y - r); self._grow(x + r, y + r)
        self.items.append(
            f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{_f(width * self.u)}"/>')

    def text(self, x, y, s, size=2.6, anchor="middle", fill=INK, weight="normal", rotate=None):
        px = size * self.u
        half = 0.3 * px * len(s)
        if rotate:
            self._grow(x - px, y - half); self._grow(x + px * 0.4, y + half)
        elif anchor == "middle":
            self._grow(x - half, y - px); self._grow(x + half, y + px * 0.3)
        elif anchor == "start":
            self._grow(x, y - px); self._grow(x + 2 * half, y + px * 0.3)
        else:
            self._grow(x - 2 * half, y - px); self._grow(x, y + px * 0.3)
        rot = f' transform="rotate({rotate} {_f(x)} {_f(y)})"' if rotate else ""
        self.items.append(
            f'<text x="{_f(x)}" y="{_f(y)}" font-size="{_f(px)}" text-anchor="{anchor}" '
            f'fill="{fill}" font-weight="{weight}"{rot}>{escape(s)}</text>')

    # --- dimensions ---------------------------------------------------------

    GAP = 3.0   # from geometry to the start of an extension line, in units
    STEP = 7.0  # distance between dimension rows, in units

    def _arrow(self, x, y, dx, dy):
        a, b = 2.0 * self.u, 0.55 * self.u
        pts = [(x, y), (x + dx * a - dy * b, y + dy * a + dx * b), (x + dx * a + dy * b, y + dy * a - dx * b)]
        self.items.append(f'<polygon points="{" ".join(f"{_f(px)},{_f(py)}" for px, py in pts)}" fill="{DIM}"/>')

    def _cramped(self, text: str, span: float) -> bool:
        """True when a label is about as wide as the span it measures."""
        return 0.6 * 2.6 * self.u * len(text) + 3.0 * self.u > span

    def _ends(self, xa, ya, xb, yb, horizontal):
        span = abs(xb - xa) if horizontal else abs(yb - ya)
        if span >= 6 * self.u:
            if horizontal:
                self._arrow(xa, ya, 1, 0); self._arrow(xb, yb, -1, 0)
            else:
                self._arrow(xa, ya, 0, 1); self._arrow(xb, yb, 0, -1)
        else:  # too short for arrows: slashes
            t = 0.9 * self.u
            for x, y in ((xa, ya), (xb, yb)):
                self.line(x - t, y + t, x + t, y - t, stroke=DIM, width=0.3)

    def dim_h(self, xa, xb, y_edge, row, label=None, below=False):
        """Horizontal dimension below a geometry edge at y_edge.

        below: put a cramped label under the dimension line instead of above it.
        """
        u = self.u
        y = y_edge + (self.GAP + self.STEP * row) * u
        for x in (xa, xb):
            self.line(x, y_edge + self.GAP * 0.4 * u, x, y + 1.2 * u, stroke=DIM, width=0.15)
        self.line(xa, y, xb, y, stroke=DIM, width=0.2)
        self._ends(min(xa, xb), y, max(xa, xb), y, True)
        text = label or _label(abs(xb - xa))
        cramped = self._cramped(text, abs(xb - xa))
        if cramped and below:
            self.text((xa + xb) / 2, y + 3.5 * u, text, fill=DIM)
        else:
            self.text((xa + xb) / 2, y - (3.0 * u if cramped else 0.9 * u), text, fill=DIM)

    def dim_v(self, ya, yb, x_edge, row, label=None):
        """Vertical dimension to the left of a geometry edge at x_edge."""
        u = self.u
        x = x_edge - (self.GAP + self.STEP * row) * u
        for y in (ya, yb):
            self.line(x_edge - self.GAP * 0.4 * u, y, x - 1.2 * u, y, stroke=DIM, width=0.15)
        self.line(x, ya, x, yb, stroke=DIM, width=0.2)
        self._ends(x, min(ya, yb), x, max(ya, yb), False)
        text = label or _label(abs(yb - ya))
        lift = 3.0 * u if self._cramped(text, abs(yb - ya)) else 0.9 * u
        self.text(x - lift, (ya + yb) / 2, text, fill=DIM, rotate=-90)

    def chain_h(self, stations, y_edge, row):
        # Neighbouring short spans get their labels alternately above and below the line.
        below = False
        for a, b in zip(stations, stations[1:]):
            cramped = self._cramped(_label(abs(b - a)), abs(b - a))
            below = cramped and not below
            self.dim_h(a, b, y_edge, row, below=below)

    def chain_v(self, stations, x_edge, row):
        for a, b in zip(stations, stations[1:]):
            self.dim_v(a, b, x_edge, row)

    # --- output -------------------------------------------------------------

    def render(self, px_width: int = 1400) -> str:
        m = 4 * self.u
        x, y = self.x0 - m, self.y0 - m
        w, h = (self.x1 - self.x0) + 2 * m, (self.y1 - self.y0) + 2 * m
        px_height = round(px_width * h / w)
        return "\n".join([
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{px_width}" height="{px_height}" '
            f'viewBox="{_f(x)} {_f(y)} {_f(w)} {_f(h)}" font-family="{FONT}">',
            f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" fill="#ffffff"/>',
            *self.items,
            "</svg>",
            "",
        ])


def _stations(values, lo: float, hi: float) -> list[float]:
    """Sorted unique positions for a chain dimension, always including both ends."""
    pts = sorted({round(v, 2) for v in values if lo < v < hi} | {lo, hi})
    return pts


# --- assembly views ----------------------------------------------------------


def view_svg(design: Design, parts: list[Resolved], view: str) -> str:
    ih, iv, idepth, near = VIEWS[view]
    lo, hi = bounds(parts)
    floor = design.ground if (iv == 2 and design.ground is not None) else None
    if floor is not None:
        lo = (lo[0], lo[1], min(lo[2], floor))
    width, height = hi[ih] - lo[ih], hi[iv] - lo[iv]
    sk = Sketch(unit=max(width, height) / 90)
    u = sk.u

    # Seen from the right, the front of the piece (small Y) is on the right of the drawing.
    flip = view == "side"

    def X(h):  # model -> drawing
        return hi[ih] - h if flip else h - lo[ih]

    def XL(a, b):  # left edge of a span given in model coordinates
        return min(X(a), X(b))

    def Y(v):
        return hi[iv] - v

    boxes = [(r.lo, r.hi, PANEL_FILL if r.part.kind == "panel" else BOARD_FILL, r) for r in parts]
    boxes += [(f.lo, f.hi, FIXTURE_FILL, None) for f in design.fixtures]
    boxes.sort(key=(lambda b: -b[0][idepth]) if near == "low" else (lambda b: b[1][idepth]))
    for b_lo, b_hi, fill, r in boxes:
        sk.rect(XL(b_lo[ih], b_hi[ih]), Y(b_hi[iv]), b_hi[ih] - b_lo[ih], b_hi[iv] - b_lo[iv], fill=fill)
        if r is None or r.e_t[idepth] == 0:
            continue
        # A part seen face-on shows its openings and its larger holes; nearer parts paint over them.
        for c in r.part.cutouts:
            a, b = r.to_world(c.x, c.y, 0), r.to_world(c.x + c.length, c.y + c.width, 0)
            sk.rect(XL(a[ih], b[ih]), Y(max(a[iv], b[iv])), abs(b[ih] - a[ih]), abs(b[iv] - a[iv]),
                    fill="#ffffff", width=0.25)
        for h in r.part.holes:
            if h.face == "face" and h.d >= VIEW_MIN_HOLE:
                w = r.to_world(*r.hole_xy(h), 0)
                sk.circle(X(w[ih]), Y(w[iv]), h.d / 2, width=0.2)
    if view == "top":
        # What is underneath, as dashed outlines: the plan of the frame under the top.
        dash = f"{_f(1.6 * u)} {_f(1.2 * u)}"
        for b_lo, b_hi, _, r in boxes:
            sk.rect(XL(b_lo[ih], b_hi[ih]), Y(b_hi[iv]), b_hi[ih] - b_lo[ih], b_hi[iv] - b_lo[iv],
                    stroke=HIDDEN, width=0.15, dash=dash)

    if floor is not None:
        sk.line(-6 * u, hi[iv] - floor, width + 6 * u, hi[iv] - floor, width=0.6)
        sk.text(width + 6 * u, hi[iv] - floor - 1.2 * u, "floor", size=2.4, anchor="end", fill="#555555")

    custom = [d for d in design.dims if d.view == view]
    rows_h = max([d.row for d in custom if AXIS_NAMES.index(d.axis) == ih], default=0)
    rows_v = max([d.row for d in custom if AXIS_NAMES.index(d.axis) == iv], default=0)
    for d in custom:
        axis = AXIS_NAMES.index(d.axis)
        if axis == ih:
            sk.dim_h(X(d.a), X(d.b), height, d.row, d.label)
        elif axis == iv:
            sk.dim_v(Y(d.a), Y(d.b), 0, d.row, d.label)
    sk.dim_h(0, width, height, rows_h + 1)
    sk.dim_v(0, height, 0, rows_v + 1)

    top = -(sk.GAP + 3) * u
    sk.text(0, top - 4.2 * u, f"{design.title} — {VIEW_TITLES[view]}", size=3.6, anchor="start", weight="bold")
    sk.text(0, top, "Dimensions in mm. Generated drawing; do not scale.", size=2.4, anchor="start", fill="#555555")
    return sk.render()


# --- part sheets -------------------------------------------------------------


def _outline(r: Resolved) -> list[tuple[float, float]]:
    """Face outline with notches, in drawing coordinates (width 0 at the bottom)."""
    return [(x, r.width - w) for x, w in r.outline()]


def _hole_summary(r: Resolved) -> list[str]:
    groups: dict[tuple, int] = {}
    for h in r.part.holes:
        key = (h.d, h.face, h.depth, h.note)
        groups[key] = groups.get(key, 0) + 1
    lines = []
    for (d, face, depth, note), count in groups.items():
        how = "through" if depth is None else f"{_label(depth)} deep"
        where = "the face" if face == "face" else "the edge"
        lines.append(f"{count}× Ø{_label(d)} {how}, in {where}" + (f" — {note}" if note else ""))
    return lines


def _hole_view(sk: Sketch, oy: float, length: float, across: float, holes, r: Resolved):
    """Draw holes and their chain dimensions on a rectangle whose top-left is (0, oy)."""
    for h in holes:
        x, y = r.hole_xy(h)
        cy = oy + across - y
        sk.circle(x, cy, h.d / 2)
        c = max(h.d * 0.8, 1.2 * sk.u)
        sk.line(x - c, cy, x + c, cy, width=0.12)
        sk.line(x, cy - c, x, cy + c, width=0.12)


def part_svg(row: CutRow, design: Design) -> str:
    r = row.sample
    L, W, T = r.length, r.width, r.thickness
    sk = Sketch(unit=max(max(L, W) / 100, 3.0))
    sk.STEP = 10.0  # wider rows than on the views: short spans carry labels above and below the line
    u = sk.u
    face_holes = [h for h in r.part.holes if h.face == "face"]
    edge_holes = [h for h in r.part.holes if h.face == "edge"]

    # face view
    fill = PANEL_FILL if r.part.kind == "panel" else BOARD_FILL
    sk.polygon(_outline(r), fill=fill)
    for c in r.part.cutouts:
        sk.rect(c.x, W - c.y - c.width, c.length, c.width, fill="#ffffff")
        sk.line(c.x, W - c.y - c.width, c.x + c.length, W - c.y, width=0.12)
        sk.line(c.x, W - c.y, c.x + c.length, W - c.y - c.width, width=0.12)
    _hole_view(sk, 0, L, W, face_holes, r)

    # One chain of dimensions per kind of feature, so screw holes, dog holes and openings
    # do not share (and crowd) a single row. The outline comes first, then holes by size.
    groups: list[tuple[str, list[float], list[float]]] = []
    xs: list[float] = []
    ys: list[float] = []
    for n in r.part.notches:
        xs += list(r.notch_span(n))
        ys.append(n.depth if n.side == "near" else W - n.depth)
    for c in r.part.cutouts:
        xs += [c.x, c.x + c.length]
        ys += [c.y, c.y + c.width]
    if xs or ys:
        groups.append(("", xs, ys))
    for d in sorted({h.d for h in face_holes}, reverse=True):
        same = [h for h in face_holes if h.d == d]
        groups.append((f"Ø{_label(d)}", [r.hole_xy(h)[0] for h in same], [r.hole_xy(h)[1] for h in same]))
    labelled = len(groups) > 1
    narrow = W < 14 * u      # a long board drawn thin: no room for a chain across its width
    across_notes: list[str] = []
    row_x = row_y = 1
    for label, gx, gy in groups:
        st_x = _stations(gx, 0.0, L)
        st_y = _stations(gy, 0.0, W)
        if len(st_x) > 2:
            sk.chain_h(st_x, W, row_x)
            if labelled and label:
                sk.text(L + 2.5 * u, W + (sk.GAP + sk.STEP * row_x) * u + 0.9 * u, label,
                        size=2.2, anchor="start", fill=DIM)
            row_x += 1
        if len(st_y) > 2 and narrow:
            what = label or "outline"
            across_notes.append(f"{what}: at " + ", ".join(_label(y) for y in st_y[1:-1])
                                + " mm from the lower edge of the drawing")
        elif len(st_y) > 2:
            sk.chain_v([W - y for y in st_y], 0, row_y)
            if labelled and label:
                sk.text(-(sk.GAP + sk.STEP * row_y) * u, W + 3.2 * u, label, size=2.2, fill=DIM)
            row_y += 1
    sk.dim_h(0, L, W, row_x)
    sk.dim_v(0, W, 0, row_y)
    bottom = W + (sk.GAP + sk.STEP * row_x + 2) * u

    # edge view, only when something is drilled into the edge
    if edge_holes:
        oy = bottom + 8 * u
        sk.text(0, oy - 2.5 * u, "Edge view", size=2.6, anchor="start", fill="#555555")
        sk.rect(0, oy, L, T, fill=fill)
        _hole_view(sk, oy, L, T, edge_holes, r)
        st_ex = _stations([r.hole_xy(h)[0] for h in edge_holes], 0.0, L)
        st_ey = _stations([r.hole_xy(h)[1] for h in edge_holes], 0.0, T)
        if len(st_ex) > 2:
            sk.chain_h(st_ex, oy + T, 1)
        if len(st_ey) > 2:
            sk.chain_v([oy + T - y for y in st_ey], 0, 1)
            sk.dim_v(oy, oy + T, 0, 2)
        else:
            sk.dim_v(oy, oy + T, 0, 1)

    # title block above the drawing
    lines = [
        f"{_label(L)} × {_label(W)} × {_label(T)} mm — cut from {r.stock.label} ({row.stock})",
        *_hole_summary(r),
    ]
    notch_groups: dict[tuple, int] = {}
    for n in r.part.notches:
        key = (n.length, n.depth, n.side, n.note)
        notch_groups[key] = notch_groups.get(key, 0) + 1
    for (n_len, n_depth, n_side, n_note), count in notch_groups.items():
        lines.append(f"{count}× notch {_label(n_len)} × {_label(n_depth)} on the {n_side} edge"
                     + (f" — {n_note}" if n_note else ""))
    lines += across_notes
    for c in r.part.cutouts:
        lines.append(f"cut-out {_label(c.length)} × {_label(c.width)}, through"
                     + (f" — {c.note}" if c.note else ""))
    if row.note:
        lines.append(row.note)
    lines.append(f"Thickness {_label(T)} mm. Dimensions in mm.")
    y = -(sk.GAP + 2) * u
    for line in reversed(lines):
        sk.text(0, y, line, size=2.5, anchor="start", fill="#444444")
        y -= 3.6 * u
    sk.text(0, y - 1.0 * u, f"Part {row.ref} — {row.name} (×{row.qty})", size=4.2, anchor="start", weight="bold")
    return sk.render()
