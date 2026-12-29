"""The stock catalogue: what can actually be bought, with dated prices."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Offer:
    supplier: str
    price: float | None
    length: float | None = None  # boards: the length this price is for
    url: str = ""
    checked: str = ""  # ISO date the price was seen
    verified: bool = False  # True only if the product page itself was opened
    note: str = ""
    card_price: float | None = None  # price with the shop's free loyalty card, when it differs

    @property
    def with_card(self) -> float | None:
        return self.card_price if self.card_price is not None else self.price


@dataclass(frozen=True)
class Stock:
    key: str
    kind: str  # "lumber" | "sheet" | "hardware"
    names: dict[str, str]
    thickness: float = 0.0
    width: float | None = None  # lumber: section width
    sheet: tuple[float, float] | None = None  # sheets: (length, width)
    offers: tuple[Offer, ...] = ()
    outdoor: str = ""
    note: str = ""

    @property
    def label(self) -> str:
        return self.names.get("en", self.key)

    @property
    def lengths(self) -> list[float]:
        return self.lengths_from()

    @property
    def suppliers(self) -> list[str]:
        """Suppliers with an offer, in catalogue order."""
        return list(dict.fromkeys(o.supplier for o in self.offers))

    def lengths_from(self, supplier: str | None = None) -> list[float]:
        return sorted({o.length for o in self.offers if o.length and supplier in (None, o.supplier)})

    def best_offer(self, length: float | None = None, supplier: str | None = None) -> Offer | None:
        """Cheapest priced offer (for a given length, from a given supplier, when they matter); else any offer."""
        pool = [o for o in self.offers
                if (length is None or o.length == length) and supplier in (None, o.supplier)]
        priced = [o for o in pool if o.price is not None]
        if priced:
            return min(priced, key=lambda o: o.price)
        return pool[0] if pool else None


@dataclass
class Catalog:
    items: dict[str, Stock] = field(default_factory=dict)
    meta: dict = field(default_factory=dict)
    path: Path | None = None

    def get(self, key: str) -> Stock | None:
        return self.items.get(key)

    def __len__(self) -> int:
        return len(self.items)


class CatalogError(ValueError):
    pass


SECTIONS = {"lumber": "lumber", "sheets": "sheet", "hardware": "hardware"}


def load_catalog(path: Path) -> Catalog:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    cat = Catalog(meta=data.get("meta", {}), path=path)
    for section, kind in SECTIONS.items():
        for key, raw in (data.get(section) or {}).items():
            if key in cat.items:
                raise CatalogError(f"duplicate stock key {key!r}")
            try:
                cat.items[key] = _stock(key, kind, raw)
            except (KeyError, TypeError, ValueError) as exc:
                raise CatalogError(f"{path.name}: {section}.{key}: {exc}") from exc
    return cat


def _stock(key: str, kind: str, raw: dict) -> Stock:
    offers = tuple(
        Offer(
            supplier=o["supplier"],
            price=o.get("price"),
            length=float(o["length"]) if o.get("length") else None,
            url=o.get("url", ""),
            checked=str(o.get("checked", "")),
            verified=bool(o.get("verified", False)),
            note=o.get("note", ""),
            card_price=o.get("card_price"),
        )
        for o in raw.get("offers", [])
    )
    if kind == "lumber":
        if "thickness" not in raw or "width" not in raw:
            raise ValueError("lumber needs thickness and width")
        if not any(o.length for o in offers):
            raise ValueError("lumber needs at least one offer with a length")
    if kind == "sheet" and ("thickness" not in raw or "sheet" not in raw):
        raise ValueError("a sheet needs thickness and sheet: [length, width]")
    sheet = tuple(float(v) for v in raw["sheet"]) if raw.get("sheet") else None
    return Stock(
        key=key,
        kind=kind,
        names=raw.get("name", {}),
        thickness=float(raw.get("thickness", 0)),
        width=float(raw["width"]) if raw.get("width") else None,
        sheet=sheet,  # type: ignore[arg-type]
        offers=offers,
        outdoor=raw.get("outdoor", ""),
        note=raw.get("note", ""),
    )


def find_catalog(start: Path) -> Path:
    """Walk up from `start` to the repository's catalog/stock.yaml."""
    for folder in [start.resolve(), *start.resolve().parents]:
        candidate = folder / "catalog" / "stock.yaml"
        if candidate.is_file():
            return candidate
    raise CatalogError(f"no catalog/stock.yaml found above {start}")
