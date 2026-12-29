from pathlib import Path

import pytest

from woodkit import Board, Design, Hardware, Hole, Notch, Panel, Text
from woodkit.bom import bom_md, build_bom, pack_lengths, pack_sheets, plan_boards
from woodkit.checks import run_checks
from woodkit.cutlist import build_cutlist, cutlist_csv, cutlist_md
from woodkit.i18n import FR, money, stock_label
from woodkit.model import ModelError, resolve
from woodkit.scad import emit_scad
from woodkit.stock import Catalog, Offer, Stock, find_catalog, load_catalog
from woodkit.svg import part_svg, view_svg

ROOT = Path(__file__).resolve().parents[3]


@pytest.fixture(scope="module")
def catalog():
    return load_catalog(find_catalog(ROOT))


def codes(findings, severity="error"):
    return [f.code for f in findings if f.severity == severity]


def test_catalog_loads_with_dated_offers(catalog):
    assert len(catalog) > 10
    for item in catalog.items.values():
        assert item.names.get("en") and item.names.get("nl") and item.names.get("fr"), item.key
        for offer in item.offers:
            assert offer.checked, f"{item.key}: offer without a date"


def test_board_takes_section_from_stock(catalog):
    design = Design("t", "t", [Board("rail", "vuren-44x94", 1000, at=(10, 20, 30))])
    (r,) = resolve(design, catalog)
    assert (r.length, r.width, r.thickness) == (1000, 94, 44)
    # default: along X, on edge -> 44 along Y, 94 along Z
    assert r.lo == (10, 20, 30) and r.hi == (1010, 64, 124)


def test_reversed_axis_keeps_min_corner_and_mirrors_features(catalog):
    leg = Board("leg", "vuren-44x94", 800, axis="z", wide="y", holes=[Hole(-25, 22, d=5)])
    front, back = resolve(Design("t", "t", [leg.placed(0, 0, 0), leg.placed(0, 500, 0, wide="-y")]), catalog)
    assert back.lo == (0, 500, 0) and back.hi == (44, 594, 800)
    x, y = front.hole_xy(leg.holes[0])
    assert (x, y) == (775, 22)
    assert front.to_world(x, y, 0)[1] == 22          # 22 mm from the front face
    assert back.to_world(x, y, 0)[1] == 594 - 22     # mirrored: 22 mm from the back face


def test_unknown_stock_is_a_model_error(catalog):
    with pytest.raises(ModelError):
        resolve(Design("t", "t", [Board("x", "no-such-stock", 100)]), catalog)


def test_touching_parts_are_fine_overlapping_parts_collide(catalog):
    a = Board("a", "vuren-44x94", 500)
    touching = Design("t", "t", [a.placed(0, 0, 0), a.placed(0, 44, 0)])
    assert "collision" not in codes(run_checks(touching, resolve(touching, catalog)))
    overlapping = Design("t", "t", [a.placed(0, 0, 0), a.placed(0, 20, 0)])
    assert "collision" in codes(run_checks(overlapping, resolve(overlapping, catalog)))


def test_a_notch_makes_room_for_another_part(catalog):
    leg = Board("leg", "vuren-44x94", 400, axis="z", wide="y")
    plain = Panel("shelf", "plywood-pine-18", (600, 300), at=(0, 0, 100))
    notched = Panel("shelf", "plywood-pine-18", (600, 300), at=(0, 0, 100), notches=[Notch(0, 44, 94)])
    bad = Design("t", "t", [leg, plain])
    good = Design("t", "t", [leg, notched])
    assert "collision" in codes(run_checks(bad, resolve(bad, catalog)))
    assert "collision" not in codes(run_checks(good, resolve(good, catalog)))


def test_envelope_and_stock_fit(catalog):
    too_long = Design("t", "t", [Board("beam", "vuren-44x94", 5000)], envelope=(1000, 1000, 1000))
    found = codes(run_checks(too_long, resolve(too_long, catalog)))
    assert "too-long" in found and "envelope" in found
    too_big = Design("t", "t", [Panel("top", "plywood-pine-18", (2500, 1300))])
    assert "too-big-for-sheet" in codes(run_checks(too_big, resolve(too_big, catalog)))


def test_hole_outside_part_is_reported(catalog):
    d = Design("t", "t", [Board("a", "vuren-44x94", 300, holes=[Hole(400, 20)])])
    assert "hole-outside" in codes(run_checks(d, resolve(d, catalog)))


def test_cutlist_groups_identical_parts(catalog):
    leg = Board("leg", "vuren-44x94", 800, axis="z")
    rail = Board("rail", "vuren-44x94", 600)
    d = Design("t", "t", [leg.placed(0, 0, 0), leg.placed(500, 0, 0), rail.placed(44, 0, 700),
                          Board("rail", "vuren-44x94", 650, at=(44, 300, 700))])
    rows = build_cutlist(resolve(d, catalog))
    assert [(r.ref, r.name, r.qty, r.length) for r in rows] == [(1, "leg", 2, 800), (2, "rail", 1, 600), (3, "rail", 1, 650)]
    assert sum(r.qty for r in rows) == len(d.parts)
    assert cutlist_csv(rows).splitlines()[1] == "1,leg,2,800,94,44,vuren-44x94,"


def test_pack_lengths_counts_kerf_and_end_trim():
    # 2700 board, 10 trim -> 2690 usable. Two 1343.5 pieces need 2687 + one 3 mm kerf = 2690: fits exactly.
    assert pack_lengths([1343.5, 1343.5], 2700, kerf=3, end_trim=10) == [[1343.5, 1343.5]]
    # one millimetre more and the second piece needs another board
    assert len(pack_lengths([1344.5, 1343.5], 2700, kerf=3, end_trim=10)) == 2
    assert pack_lengths([2695], 2700, kerf=3, end_trim=10) is None


def test_plan_boards_prefers_cheapest_plan(catalog):
    stock = catalog.get("vuren-44x69")
    plan = plan_boards(stock, [1300, 1300, 1300, 1300], kerf=3, end_trim=10)
    # 2700 @ 4.85 takes two pieces per board -> 2 boards = 9.70; 3000 @ 5.40 also 2 boards = 10.80
    assert (plan.buy_length, plan.count) == (2700, 2)
    assert plan.cost == pytest.approx(9.70)
    # 44×94 costs the same per metre at every length: 8 × 2700 and 6 × 3600 tie, and the shorter board wins
    frame = [1400] * 4 + [1000] * 4 + [750] * 2 + [689] * 4 + [595] * 4 + [562] * 3 + [474] * 4 + [250] * 2
    tie = plan_boards(catalog.get("vuren-44x94"), frame, kerf=3, end_trim=10, supplier="hornbach")
    assert (tie.buy_length, tie.count) == (2700, 8)


def test_pack_sheets_counts_sheets():
    sheet = (2440, 1220)
    assert pack_sheets([(1200, 600)] * 4, sheet, kerf=3) == 1
    assert pack_sheets([(2440, 1220), (300, 300)], sheet, kerf=3) == 2
    # 1280×680 beside a 1200×600 turned on end: only found when rotation is tried
    assert pack_sheets([(1280, 680), (1200, 600)], sheet, kerf=3) == 1
    assert pack_sheets([(2500, 600)], sheet, kerf=3) is None


def test_bom_totals_only_priced_lines(catalog):
    d = Design("t", "t", [Board("rail", "vuren-44x94", 1200), Panel("top", "plywood-pine-18", (1200, 600))],
               hardware=[Hardware("caster-100-brake-150kg", 4), Hardware("screw-4x30", 1)])
    bom = build_bom(d, build_cutlist(resolve(d, catalog)), catalog)
    # a 1200 mm rail comes out of the shortest board, 2100 mm at 5.60
    assert bom.total == pytest.approx(5.60 + 31.45 + 4 * 18.15)
    assert bom.unpriced == 1


def test_drawings_and_scad_are_generated(catalog):
    leg = Board("leg", "vuren-44x94", 800, axis="z", wide="y", holes=[Hole(-25, 22, d=5), Hole(100, 20, d=6, face="edge")])
    shelf = Panel("shelf", "plywood-pine-18", (600, 300), at=(0, 0, 100), notches=[Notch(0, 44, 94)])
    d = Design("t", "Test", [leg, shelf])
    parts = resolve(d, catalog)
    rows = build_cutlist(parts)
    front = view_svg(d, parts, "front")
    assert front.startswith("<svg") and ">600<" in front and ">800<" in front
    sheet = part_svg(rows[0], d)
    assert "Edge view" in sheet and ">775<" in sheet and "Ø5" in sheet
    shelf_sheet = part_svg(rows[1], d)
    # the notched corner is cut away: the outline starts at the notch, not at the corner
    assert 'points="0,206 44,206 44,300 600,300 600,0 0,0"' in shelf_sheet
    scad = emit_scad(d, parts, rows, "x/design.py")
    assert "module part_1()" in scad and "multmatrix" in scad and scad.count("part_2();") == 1


def test_cutout_is_checked_drawn_and_cut(catalog):
    from woodkit import Cutout
    top = Panel("top", "plywood-pine-18", (800, 500), cutouts=[Cutout(100, 150, 300, 200)])
    plain = Panel("top", "plywood-pine-18", (800, 500), at=(0, 0, 18))
    d = Design("t", "Test", [top, plain])
    parts = resolve(d, catalog)
    assert codes(run_checks(d, parts)) == []
    rows = build_cutlist(parts)
    assert [r.qty for r in rows] == [1, 1]  # an opening makes it a different piece
    assert "1 cut-out" in cutlist_csv(rows)
    assert "cut-out 300 × 200" in part_svg(rows[0], d)
    assert "cube([300, 200," in emit_scad(d, parts, rows, "x/design.py")
    # a part standing in the opening is not a collision; one beside it is
    post = Board("post", "vuren-44x94", 200, axis="z", at=(150, 200, -50))
    d2 = Design("t", "Test", [top, post])
    assert codes(run_checks(d2, resolve(d2, catalog))) == []
    d3 = Design("t", "Test", [top, post.placed(500, 200, -50)])
    assert codes(run_checks(d3, resolve(d3, catalog))) == ["collision"]
    bad = Panel("top", "plywood-pine-18", (800, 500), cutouts=[Cutout(600, 150, 300, 200)])
    d4 = Design("t", "Test", [bad])
    assert codes(run_checks(d4, resolve(d4, catalog))) == ["cutout-outside"]


def test_ground_counts_the_gap_under_the_wood(catalog):
    leg = Board("leg", "vuren-44x94", 700, axis="z", at=(0, 0, 128))
    d = Design("t", "Test", [leg], envelope=(100, 100, 800), ground=0)
    parts = resolve(d, catalog)
    findings = run_checks(d, parts)
    assert codes(findings) == ["envelope"]  # 128 + 700 > 800
    assert "828" in [f for f in findings if f.code == "overall-size"][0].message
    front = view_svg(d, parts, "front")
    assert ">floor<" in front and ">828<" in front


def test_fixtures_are_drawn_but_not_cut_or_checked(catalog):
    from woodkit import Fixture
    leg = Board("leg", "vuren-44x94", 700, axis="z", at=(0, 0, 128))
    caster = Fixture("caster", at=(0, 0, 0), size=(44, 94, 128))
    clash = Fixture("clash", at=(0, 0, 200), size=(44, 94, 50))
    d = Design("t", "Test", [leg], ground=0, fixtures=[caster, clash])
    parts = resolve(d, catalog)
    assert codes(run_checks(d, parts)) == []
    rows = build_cutlist(parts)
    assert len(rows) == 1
    assert "#c9ced6" in view_svg(d, parts, "front")
    assert 'cube([44, 94, 128]);  // caster' in emit_scad(d, parts, rows, "x/design.py")


def test_side_view_from_the_right_has_the_front_on_the_right(catalog):
    front_leg = Board("leg", "vuren-44x94", 500, axis="z", at=(0, 0, 0))
    back_post = Board("post", "vuren-44x44", 300, axis="z", at=(0, 500, 0))
    d = Design("t", "Test", [front_leg, back_post])
    side = view_svg(d, resolve(d, catalog), "side")
    # overall depth 544: the front leg (94 deep) is drawn at the right, the back post at the left
    assert 'x="450" y="0" width="94" height="500"' in side
    assert 'x="0" y="200" width="44" height="300"' in side


def test_text_is_its_english_string_and_carries_the_french(catalog):
    leg = Board(Text("leg", fr="pied"), "vuren-44x94", 800, axis="z", holes=[Hole(50, 20)],
                note=Text("glued", fr="collé"))
    d = Design("t", Text("Table", fr="Table basse"), [leg, leg.placed(500, 0, 0), Board("leg", "vuren-44x94", 700, at=(0, 500, 0))])
    rows = build_cutlist(resolve(d, catalog))
    assert [(r.name, r.qty) for r in rows] == [("leg", 2), ("leg", 1)]
    english, french = cutlist_md(rows, d.title), cutlist_md(rows, d.title, "fr")
    assert "# Cut list — Table\n" in english and "| leg | 2 |" in english and "1 hole, glued" in english
    assert "# Fiche de débit — Table basse\n" in french and "| pied | 2 |" in french and "1 trou, collé" in french
    assert "[Français](cutlist.fr.md)" in english and "[English](cutlist.md)" in french
    assert "pied" not in cutlist_csv(rows)  # the CSV exists once, in English


def test_a_text_without_french_is_reported_once(catalog):
    d = Design("t", Text("Table", fr="Table"),
               [Board("rail", "vuren-44x94", 500), Board("rail", "vuren-44x94", 500, at=(0, 100, 0))],
               hardware=[Hardware("screw-4x40", 1, "some")], notes=[Text("Glue it.", fr="Coller.")])
    findings = [f for f in run_checks(d, resolve(d, catalog)) if f.code == "untranslated"]
    assert [f.severity for f in findings] == ["warn", "warn"]
    assert '"rail"' in findings[0].message and '"some"' in findings[1].message


def test_shopping_list_names_stock_in_three_languages(catalog):
    d = Design("t", "t", [Board("rail", "vuren-44x94", 1200), Panel("top", "plywood-pine-18", (1200, 600))],
               hardware=[Hardware("caster-100-brake-150kg", 4), Hardware("screw-4x30", 1), Hardware("no-such-key", 1)])
    bom = build_bom(d, build_cutlist(resolve(d, catalog)), catalog)
    spruce = catalog.get("vuren-44x94")
    assert stock_label(spruce, "en") == "planed spruce 44×94 (FR: épicéa raboté 44×94 · NL: vuren geschaafd 44×94)"
    assert stock_label(spruce, "fr") == "épicéa raboté 44×94 (EN: planed spruce 44×94 · NL: vuren geschaafd 44×94)"
    english, french = bom_md(bom, d), bom_md(bom, d, "fr")
    assert stock_label(spruce, "en") in english and stock_label(spruce, "fr") in french
    assert "€5.60" in english and "5,60 €" in french
    assert money(1234.5, "fr") == "1 234,50 €" and money(None, "fr") == "—"
    # same tables in both languages, and no English sentence left in the French file
    assert english.count("\n|") == french.count("\n|")
    for sentence in ("Check prices", "not in catalogue", "unverified", "Price source", "How to cut"):
        assert sentence in english and sentence not in french
    assert all(FR.values())


def test_wood_is_priced_at_one_supplier():
    def offers(*rows):
        return tuple(Offer(supplier, price, length, checked="2026-01-01", verified=supplier != "b") for supplier, price, length in rows)

    names = {"en": "x", "fr": "x", "nl": "x"}
    cat = Catalog({
        # a sells boards cheaply and sheets dearly; b the reverse; c has no sheet
        "board": Stock("board", "lumber", names, 44, 94, offers=offers(("a", 5.0, 2700), ("b", 9.0, 2400), ("c", 1.0, 2700))),
        "sheet": Stock("sheet", "sheet", names, 18, sheet=(2440, 1220), offers=offers(("a", 40.0, None), ("b", 30.0, None))),
    })
    d = Design("t", "t", [Board("rail", "board", 1300), Board("rail", "board", 1300, at=(0, 100, 0)),
                          Panel("top", "sheet", (1200, 600), at=(0, 0, 200))])
    rows = build_cutlist(resolve(d, cat))
    bom = build_bom(d, rows, cat)
    quotes = {q.supplier: q for q in bom.quotes}
    # a: one 2700 board takes both rails = 5 + 40; b: 2400 takes one rail per board = 18 + 30; c cannot supply the sheet
    assert quotes["a"].total == pytest.approx(45) and quotes["b"].total == pytest.approx(48)
    assert not quotes["c"].complete and [s.key for s in quotes["c"].missing] == ["sheet"]
    # the cheapest line by line would be c's board and b's sheet; one order means a for both
    assert bom.wood_supplier == "a" and {line.offer.supplier for line in [*bom.boards, *bom.sheets]} == {"a"}
    assert bom.total == pytest.approx(45)
    # the design can name its supplier
    d.wood_supplier = "b"
    pinned = build_bom(d, rows, cat)
    assert pinned.wood_supplier == "b" and pinned.total == pytest.approx(48) and pinned.boards[0].count == 2
    english, french = bom_md(pinned, d), bom_md(pinned, d, "fr")
    assert "All the wood from one supplier" in english and "Tout le bois chez un seul fournisseur" in french
    assert english.count("\n|") == french.count("\n|")
    # a loyalty-card price is shown beside the list price and does not decide the supplier
    carded = Catalog({**cat.items, "board": Stock("board", "lumber", names, 44, 94, offers=(
        Offer("a", 5.0, 2700, checked="2026-01-01"), Offer("b", 9.0, 2400, checked="2026-01-01", card_price=2.0)))})
    d.wood_supplier = None
    quoted = build_bom(d, rows, carded)
    b = next(q for q in quoted.quotes if q.supplier == "b")
    assert (b.total, b.card_total) == (pytest.approx(48), pytest.approx(34)) and quoted.wood_supplier == "a"
    assert "€34.00" in bom_md(quoted, d) and "34,00 €" in bom_md(quoted, d, "fr")
