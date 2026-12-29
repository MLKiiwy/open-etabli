"""Data model: what the author of a design writes, and its resolved geometry."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stock import Catalog, Stock

Vec = tuple[float, float, float]
AXIS_INDEX = {"x": 0, "y": 1, "z": 2}


@dataclass(frozen=True)
class Hole:
    """A round hole.

    x: position along the part's length, from its start. Negative = from the far end.
    y: position across, from the reference edge. None = centred.
    face: "face" drills through the thickness (y is across the width);
          "edge" drills through the width (y is across the thickness).
    depth: None = through. Otherwise a blind hole of that depth, started from the
           `side` face ("top" = the face pointing towards + on that axis).
    """

    x: float
    y: float | None = None
    d: float = 4.0
    face: str = "face"
    depth: float | None = None
    side: str = "top"
    note: str = ""


@dataclass(frozen=True)
class Notch:
    """A rectangular cut-out taken from a long edge, through the full thickness.

    x: start along the length. Negative = measured back from the far end.
    length: size along the part's length.
    depth: how far it goes into the width.
    side: "near" = the edge at width 0, "far" = the opposite edge.
    """

    x: float
    length: float
    depth: float
    side: str = "near"
    note: str = ""


@dataclass(frozen=True)
class Cutout:
    """A rectangular opening inside a part, through the full thickness.

    x, y: its corner nearest the part's start, along the length and across the width.
    length, width: its size along the part's length and width.
    """

    x: float
    y: float
    length: float
    width: float
    note: str = ""


@dataclass(frozen=True)
class Part:
    """One piece of wood, placed in the assembly.

    length runs along `axis`, width along `wide`, thickness along the remaining axis.
    `axis` and `wide` are "x", "y" or "z", optionally prefixed with "-" to turn the
    part around (its local start is then at the high end of that axis). `at` is always
    the minimum corner of the box, whatever the signs.
    """

    name: str
    stock: str
    length: float
    width: float | None = None  # None = the stock's own width (boards)
    at: Vec = (0.0, 0.0, 0.0)
    axis: str = "x"
    wide: str | None = None
    holes: tuple[Hole, ...] = ()
    notches: tuple[Notch, ...] = ()
    cutouts: tuple[Cutout, ...] = ()
    kind: str = "board"
    step: int = 1
    explode: Vec | None = None
    note: str = ""

    def placed(self, x: float, y: float, z: float, **changes) -> Part:
        """A copy of this part at another position (and optionally other settings)."""
        return replace(self, at=(x, y, z), **changes)


def Board(name: str, stock: str, length: float, **kw) -> Part:
    """A piece cut to length from a board section. Width and thickness come from the stock.

    Default orientation: lying along X, standing on edge (wide="z"). A vertical board
    (axis="z") defaults to wide="y".
    """
    return Part(name=name, stock=stock, length=length, kind="board", **_tupled(kw))


def Panel(name: str, stock: str, size: tuple[float, float], **kw) -> Part:
    """A rectangle cut from a sheet. size = (length, width); thickness comes from the stock.

    Default orientation: lying flat (length along X, width along Y).
    """
    kw.setdefault("wide", "y" if _bare(kw.get("axis", "x")) != "y" else "x")
    return Part(name=name, stock=stock, length=size[0], width=size[1], kind="panel", **_tupled(kw))


def _tupled(kw: dict) -> dict:
    for key in ("holes", "notches", "cutouts"):
        if key in kw:
            kw[key] = tuple(kw[key])
    if "at" in kw:
        kw["at"] = tuple(float(v) for v in kw["at"])
    return kw


def _bare(axis: str) -> str:
    return axis.lstrip("-")


@dataclass(frozen=True)
class Hardware:
    """A bought item that is not cut: casters, screws, a vise."""

    key: str
    qty: int = 1
    note: str = ""


@dataclass(frozen=True)
class Fixture:
    """A bought item shown in the drawings and renders as a plain grey box: a caster, a vise.

    It is there to be seen. It is not cut, not counted, and not checked for collisions.
    at: its minimum corner. size: its extent along X, Y and Z.
    """

    name: str
    at: Vec
    size: Vec
    step: int = 1

    @property
    def lo(self) -> Vec:
        return tuple(float(v) for v in self.at)  # type: ignore[return-value]

    @property
    def hi(self) -> Vec:
        return tuple(float(a) + float(s) for a, s in zip(self.at, self.size))  # type: ignore[return-value]


@dataclass(frozen=True)
class Dim:
    """An extra dimension on an assembly view.

    view: "front", "side" or "top". axis: the model axis it measures ("x", "y" or "z").
    a, b: the two coordinates on that axis. row: 1 is closest to the drawing.
    """

    view: str
    axis: str
    a: float
    b: float
    row: int = 1
    label: str | None = None


@dataclass
class Design:
    name: str
    title: str
    parts: list[Part]
    hardware: list[Hardware] = field(default_factory=list)
    envelope: Vec | None = None  # maximum outer size (x, y, z); checked, not enforced
    ground: float | None = None  # Z of the floor, when the wood starts above it (casters, feet)
    kerf: float = 3.0  # saw blade width lost at every cut
    end_trim: float = 10.0  # allowance per bought board for squaring a rough end
    wood_supplier: str | None = None  # buy all boards and sheets here; None = the cheapest that sells them all
    dims: list[Dim] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    fixtures: list[Fixture] = field(default_factory=list)


# --- resolved geometry -------------------------------------------------------


@dataclass(frozen=True)
class Resolved:
    """A part with its stock looked up and its box worked out."""

    part: Part
    stock: Stock
    index: int  # position in design.parts
    length: float
    width: float
    thickness: float
    lo: Vec
    hi: Vec
    e_l: Vec  # world direction of the local length axis (signed unit vector)
    e_w: Vec
    e_t: Vec
    origin: Vec  # world position of the local (0, 0, 0) corner

    @property
    def size(self) -> Vec:
        return tuple(h - l for l, h in zip(self.lo, self.hi))  # type: ignore[return-value]

    @property
    def centre(self) -> Vec:
        return tuple((l + h) / 2 for l, h in zip(self.lo, self.hi))  # type: ignore[return-value]

    def to_world(self, l: float, w: float, t: float) -> Vec:
        return tuple(
            self.origin[i] + l * self.e_l[i] + w * self.e_w[i] + t * self.e_t[i] for i in range(3)
        )  # type: ignore[return-value]

    def hole_xy(self, hole: Hole) -> tuple[float, float]:
        """Local (along length, across) position of a hole, with defaults applied."""
        across = self.width if hole.face == "face" else self.thickness
        x = hole.x if hole.x >= 0 else self.length + hole.x
        y = across / 2 if hole.y is None else (hole.y if hole.y >= 0 else across + hole.y)
        return x, y

    def notch_span(self, notch: Notch) -> tuple[float, float]:
        start = notch.x if notch.x >= 0 else self.length + notch.x
        return start, start + notch.length

    def outline(self) -> list[tuple[float, float]]:
        """The face as a polygon in local (along length, across width) coordinates, notches cut away."""
        near = [(self.notch_span(n), n.depth) for n in self.part.notches if n.side == "near"]
        far = [(self.notch_span(n), n.depth) for n in self.part.notches if n.side == "far"]
        pts = _edge_profile(near, self.length, 0.0, 1.0)
        pts += list(reversed(_edge_profile(far, self.length, self.width, -1.0)))
        cleaned: list[tuple[float, float]] = []
        for pt in pts:
            if not cleaned or cleaned[-1] != pt:
                cleaned.append(pt)
        if len(cleaned) > 1 and cleaned[0] == cleaned[-1]:
            cleaned.pop()
        return cleaned

    def notch_boxes(self) -> list[tuple[Vec, Vec]]:
        """World-space boxes removed by the notches and cut-outs."""
        boxes = []
        for c in self.part.cutouts:
            a = self.to_world(c.x, c.y, 0.0)
            b = self.to_world(c.x + c.length, c.y + c.width, self.thickness)
            boxes.append((tuple(map(min, a, b)), tuple(map(max, a, b))))
        for n in self.part.notches:
            x0, x1 = self.notch_span(n)
            w0, w1 = (0.0, n.depth) if n.side == "near" else (self.width - n.depth, self.width)
            a = self.to_world(x0, w0, 0.0)
            b = self.to_world(x1, w1, self.thickness)
            boxes.append((tuple(map(min, a, b)), tuple(map(max, a, b))))
        return boxes


def _edge_profile(notches, length: float, base: float, sign: float) -> list[tuple[float, float]]:
    """One long edge as a stepped line: `base`, moved by `sign * depth` inside each notch."""
    pts: list[tuple[float, float]] = []
    x = 0.0
    for (x0, x1), depth in sorted(notches):
        x0, x1 = max(x0, 0.0), min(x1, length)
        if x0 > x:
            pts += [(x, base), (x0, base)]
        pts += [(x0, base + sign * depth), (x1, base + sign * depth)]
        x = x1
    if x < length:
        pts += [(x, base), (length, base)]
    return pts


class ModelError(ValueError):
    """The design cannot be resolved at all (as opposed to a check finding)."""


def _unit(axis: str) -> tuple[Vec, int, int]:
    sign = -1 if axis.startswith("-") else 1
    name = _bare(axis)
    if name not in AXIS_INDEX:
        raise ModelError(f"unknown axis {axis!r}; use x, y or z (optionally with a leading -)")
    i = AXIS_INDEX[name]
    v = [0.0, 0.0, 0.0]
    v[i] = float(sign)
    return (v[0], v[1], v[2]), i, sign


def resolve(design: Design, catalog: Catalog) -> list[Resolved]:
    """Look up every part's stock and compute its box. Unknown stock raises ModelError."""
    out: list[Resolved] = []
    for index, p in enumerate(design.parts):
        stock = catalog.get(p.stock)
        if stock is None:
            raise ModelError(f"part {p.name!r}: stock {p.stock!r} is not in the catalogue")
        if stock.kind == "hardware":
            raise ModelError(f"part {p.name!r}: {p.stock!r} is hardware, not wood")
        width = p.width if p.width is not None else stock.width
        if width is None:
            raise ModelError(f"part {p.name!r}: a panel needs an explicit size")
        wide = p.wide or ("y" if _bare(p.axis) == "z" else "z")
        if _bare(wide) == _bare(p.axis):
            raise ModelError(f"part {p.name!r}: axis and wide are both {_bare(wide)!r}")
        e_l, il, sl = _unit(p.axis)
        e_w, iw, sw = _unit(wide)
        it = 3 - il - iw
        e_t = tuple(1.0 if i == it else 0.0 for i in range(3))
        size = [0.0, 0.0, 0.0]
        size[il], size[iw], size[it] = float(p.length), float(width), float(stock.thickness)
        lo = tuple(float(v) for v in p.at)
        hi = tuple(lo[i] + size[i] for i in range(3))
        origin = list(lo)
        if sl < 0:
            origin[il] = hi[il]
        if sw < 0:
            origin[iw] = hi[iw]
        out.append(
            Resolved(
                part=p, stock=stock, index=index,
                length=float(p.length), width=float(width), thickness=float(stock.thickness),
                lo=lo, hi=hi, e_l=e_l, e_w=e_w, e_t=e_t, origin=(origin[0], origin[1], origin[2]),
            )
        )
    return out


def bounds(parts: list[Resolved]) -> tuple[Vec, Vec]:
    lo = tuple(min(p.lo[i] for p in parts) for i in range(3))
    hi = tuple(max(p.hi[i] for p in parts) for i in range(3))
    return lo, hi  # type: ignore[return-value]
