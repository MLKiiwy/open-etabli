"""Command line: python -m woodkit <build|check|preview|stock> [project]"""

from __future__ import annotations

import argparse
import json
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

from .bom import bom_md, build_bom
from .checks import Finding, run_checks
from .cutlist import build_cutlist, cutlist_csv, cutlist_md
from .i18n import LANGS, say, suffix, t
from .model import Design, ModelError, bounds, resolve
from .scad import emit_scad, render_png
from .stock import CatalogError, find_catalog, load_catalog
from .svg import VIEWS, part_svg, view_svg


def _repo_root() -> Path:
    return find_catalog(Path.cwd()).parent.parent


def _project_dir(arg: str) -> Path:
    direct = Path(arg)
    if (direct / "model" / "design.py").is_file():
        return direct.resolve()
    named = _repo_root() / "projects" / arg
    if (named / "model" / "design.py").is_file():
        return named
    raise SystemExit(f"no project found for {arg!r} (expected projects/{arg}/model/design.py)")


def _load(project: Path) -> Design:
    scope = runpy.run_path(str(project / "model" / "design.py"))
    design = scope.get("design")
    if not isinstance(design, Design):
        raise SystemExit(f"{project}/model/design.py must define `design = Design(...)`")
    return design


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _print_findings(findings: list[Finding]) -> None:
    for f in findings:
        print(f"  {f.severity.upper():5} {f.code}: {f.message}")


def _prepare(arg: str):
    project = _project_dir(arg)
    catalog = load_catalog(find_catalog(project))
    design = _load(project)
    parts = resolve(design, catalog)
    findings = run_checks(design, parts)
    return project, catalog, design, parts, findings


def cmd_check(args) -> int:
    project, _, design, parts, findings = _prepare(args.project)
    print(f"{design.title}: {len(parts)} parts")
    _print_findings(findings)
    return 1 if any(f.severity == "error" for f in findings) else 0


def cmd_build(args) -> int:
    project, catalog, design, parts, findings = _prepare(args.project)
    root = find_catalog(project).parent.parent
    plans = project / "plans"
    plans.mkdir(exist_ok=True)
    errors = [f for f in findings if f.severity == "error"]
    lo, hi = bounds(parts)
    if design.ground is not None:
        lo = (lo[0], lo[1], min(lo[2], design.ground))
    report = {
        "design": design.name,
        "title": design.title,
        "parts": len(parts),
        "overall_size_mm": [round(hi[i] - lo[i], 1) for i in range(3)],
        "height_measured_from": "floor" if design.ground is not None else "lowest wood",
        "status": "failed" if errors else "ok",
        "findings": [f.as_dict() for f in findings],
    }
    print(f"{design.title}: {len(parts)} parts")
    if errors:
        _print_findings(findings)
        (plans / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print("Build stopped: fix the errors above. Only plans/report.json was written.")
        return 1

    rows = build_cutlist(parts)
    bom = build_bom(design, rows, catalog)
    source = str((project / "model" / "design.py").relative_to(root))

    (plans / "cutlist.csv").write_text(cutlist_csv(rows), encoding="utf-8")
    for lang in LANGS:
        (plans / f"cutlist{suffix(lang)}.md").write_text(cutlist_md(rows, design.title, lang), encoding="utf-8")
        (plans / f"bom{suffix(lang)}.md").write_text(bom_md(bom, design, lang), encoding="utf-8")
    scad = plans / "model.scad"
    scad.write_text(emit_scad(design, parts, rows, source), encoding="utf-8")

    for folder in ("views", "parts"):
        shutil.rmtree(plans / folder, ignore_errors=True)
        (plans / folder).mkdir()
    for view in VIEWS:
        (plans / "views" / f"{view}.svg").write_text(view_svg(design, parts, view), encoding="utf-8")
    part_files = []
    for row in rows:
        name = f"{row.ref:02d}-{_slug(row.name)}.svg"
        (plans / "parts" / name).write_text(part_svg(row, design), encoding="utf-8")
        part_files.append((row, name))

    renders = {}
    if args.no_render:
        renders = {"hero.png": "skipped", "exploded.png": "skipped"}
    else:
        for name, explode in (("hero.png", 0.0), ("exploded.png", 1.0)):
            error = render_png(scad, plans / name, explode=explode)
            renders[name] = "ok" if error is None else error
            if error:
                findings.append(Finding("warn", "render", f"{name}: {error}"))
    report["findings"] = [f.as_dict() for f in findings]
    report["renders"] = renders
    report["cut_list"] = {"pieces": sum(r.qty for r in rows), "different_parts": len(rows)}
    report["shopping"] = {
        "total_priced_eur": round(bom.total, 2),
        "lines_without_price": bom.unpriced,
        "unverified_prices": bom.unverified,
        "wood_supplier": bom.wood_supplier,
        "wood_by_supplier": {q.supplier: round(q.total, 2) if q.complete else None for q in bom.quotes},
    }
    (plans / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for lang in LANGS:
        (plans / f"README{suffix(lang)}.md").write_text(
            _index_md(design, rows, part_files, report, lang), encoding="utf-8")

    _print_findings(findings)
    print(f"Wrote {plans.relative_to(root)}/ — {report['cut_list']['pieces']} pieces, "
          f"priced total €{bom.total:.2f}"
          + (f" ({bom.unpriced} line(s) without price)" if bom.unpriced else ""))
    return 0


def _index_md(design: Design, rows, part_files, report, lang: str = "en") -> str:
    w, d, h = report["overall_size_mm"]
    x = suffix(lang)
    basis = t("height from the floor" if design.ground is not None else "wood only", lang)
    out = [
        "# " + t("Plan pack — {title}", lang, title=say(design.title, lang)),
        "",
        t("**English** · [Français]({name}.fr.md)", lang, name="README"),
        "",
        t("Generated by `mise run build`. Do not edit these files; change `../model/design.py` and rebuild.", lang),
        "",
        t("Overall size ({basis}): **{w:g} × {d:g} × {h:g} mm** (width × depth × height).", lang,
          basis=basis, w=w, d=d, h=h),
        "",
    ]
    if report["renders"].get("hero.png") == "ok":
        out += [f"![{t('Assembled', lang)}](hero.png)", ""]
    if report["renders"].get("exploded.png") == "ok":
        out += [f"![{t('Exploded', lang)}](exploded.png)", ""]
    out += [
        "## " + t("Views", lang),
        "",
        f"![{t('Front view', lang)}](views/front.svg)",
        "",
        f"![{t('Side view', lang)}](views/side.svg)",
        "",
        f"![{t('Top view', lang)}](views/top.svg)",
        "",
        "## " + t("Lists", lang),
        "",
        f"- [{t('Cut list', lang)}](cutlist{x}.md) ([CSV](cutlist.csv))",
        f"- [{t('Shopping list', lang)}](bom{x}.md)",
        f"- [{t('3D model for OpenSCAD', lang)}](model.scad) — "
        + t("open it and use the Customizer to explode the model", lang),
        f"- [{t('Check report', lang)}](report.json)",
        "",
        t("The drawings, the CSV cut list, the 3D model and the check report exist once, in English; "
          "part numbers are the same in both languages.", lang),
        "",
        "## " + t("Parts", lang),
        "",
        "| " + " | ".join(t(c, lang) for c in ("No.", "Part", "Qty", "Drawing")) + " |",
        "|---:|---|---:|---|",
    ]
    for row, name in part_files:
        out.append(f"| {row.ref} | {say(row.name, lang)} | {row.qty} | [parts/{name}](parts/{name}) |")
    if design.notes:
        out += ["", "## " + t("Notes", lang), ""] + [f"- {say(n, lang)}" for n in design.notes]
    out.append("")
    return "\n".join(out)


def cmd_preview(args) -> int:
    project = _project_dir(args.project)
    root = find_catalog(project).parent.parent
    if shutil.which("resvg") is None:
        print("resvg not found on PATH (run scripts/install.sh, then use `mise run preview`)")
        return 1
    out = root / "build" / project.name
    out.mkdir(parents=True, exist_ok=True)
    svgs = sorted((project / "plans").rglob("*.svg"))
    if not svgs:
        print("no SVG files found; run the build first")
        return 1
    for svg in svgs:
        png = out / (svg.relative_to(project / "plans").as_posix().replace("/", "-")[:-4] + ".png")
        done = subprocess.run(["resvg", "--width", "1600", str(svg), str(png)], capture_output=True, text=True)
        if done.returncode != 0:
            print(f"resvg failed on {svg.name}: {done.stderr.strip()}")
            return 1
        print(png.relative_to(root))
    return 0


def cmd_stock(args) -> int:
    catalog = load_catalog(find_catalog(Path.cwd()))
    kinds = {"lumber": 0, "sheet": 0, "hardware": 0}
    unverified = unpriced = 0
    for item in catalog.items.values():
        kinds[item.kind] += 1
        for offer in item.offers:
            unpriced += offer.price is None
            unverified += offer.price is not None and not offer.verified
    for item in catalog.items.values():
        offer = item.best_offer()
        price = "no price" if not offer or offer.price is None else f"€{offer.price:.2f}"
        print(f"  {item.key:28} {item.kind:9} {item.label} — {price}")
    print(f"{len(catalog)} items: {kinds['lumber']} lumber, {kinds['sheet']} sheets, {kinds['hardware']} hardware; "
          f"{unverified} unverified price(s), {unpriced} offer(s) without price")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="woodkit", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="validate a project and write its plan pack")
    b.add_argument("project")
    b.add_argument("--no-render", action="store_true", help="skip the OpenSCAD PNG renders")
    b.set_defaults(func=cmd_build)
    c = sub.add_parser("check", help="validate a project without writing files")
    c.add_argument("project")
    c.set_defaults(func=cmd_check)
    p = sub.add_parser("preview", help="render a project's SVG drawings to PNG in build/")
    p.add_argument("project")
    p.set_defaults(func=cmd_preview)
    s = sub.add_parser("stock", help="list the stock catalogue")
    s.set_defaults(func=cmd_stock)
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ModelError, CatalogError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
