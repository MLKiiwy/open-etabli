#!/usr/bin/env bash
# Checks that the toolchain works. Exit code 0 = everything required is fine.
# Run through mise so the pinned tools are on PATH:  mise run doctor

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail=0
ok()   { printf '  ok    %-12s %s\n' "$1" "$2"; }
bad()  { printf '  FAIL  %-12s %s\n' "$1" "$2"; fail=1; }
warn() { printf '  warn  %-12s %s\n' "$1" "$2"; }

version() { # version <name> <command...>   (required tool)
  local name="$1"; shift
  if command -v "$1" >/dev/null 2>&1; then
    ok "$name" "$("$@" 2>&1 | head -1)"
  else
    bad "$name" "not found — run scripts/install.sh"
  fi
}

echo "Tools"
version python   python3 --version
version uv       uv --version
version openscad openscad --version
version resvg    resvg --version
version typst    typst --version
if command -v pdftoppm >/dev/null 2>&1; then
  ok pdftoppm "$(pdftoppm -v 2>&1 | head -1)"
else
  warn pdftoppm "not found (only needed to read reference PDFs)"
fi

echo "Python package"
if v="$(uv run --quiet python -c "import woodkit; print(woodkit.__version__)" 2>/dev/null)"; then
  ok woodkit "$v"
else
  bad woodkit "cannot import — run: uv sync"
fi

echo "Stock catalogue"
if uv run --quiet python -m woodkit stock >/dev/null 2>&1; then
  ok stock.yaml "$(uv run --quiet python -m woodkit stock | tail -1)"
else
  bad stock.yaml "catalog/stock.yaml does not load"
fi

echo "OpenSCAD headless render"
tmp="$(mktemp -d)"
echo 'cube([40, 20, 10]);' > "$tmp/t.scad"
if command -v openscad >/dev/null 2>&1 \
   && openscad -o "$tmp/t.png" --imgsize=200,150 "$tmp/t.scad" >/dev/null 2>&1 \
   && [[ -s "$tmp/t.png" ]]; then
  ok render "PNG written"
else
  bad render "openscad could not write a PNG"
fi
rm -rf "$tmp"

echo "Skill links"
for dir in .agents/skills/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  name="$(basename "$dir")"
  if [[ -f ".claude/skills/$name/SKILL.md" ]]; then
    ok "$name" "linked"
  else
    bad "$name" ".claude/skills/$name missing — run scripts/install.sh"
  fi
done

echo "Publishing safety"
if git ls-files --error-unmatch 'examples/*.pdf' >/dev/null 2>&1 || [[ -n "$(git ls-files 'examples/*.pdf' 2>/dev/null)" ]]; then
  bad examples "a PDF in examples/ is tracked by git"
else
  ok examples "no reference PDF is tracked"
fi
if git ls-files --error-unmatch CLAUDE.local.md >/dev/null 2>&1; then
  bad local-notes "CLAUDE.local.md is tracked by git"
else
  ok local-notes "CLAUDE.local.md is not tracked"
fi

echo
if (( fail )); then echo "Doctor found problems."; else echo "All good."; fi
exit "$fail"
