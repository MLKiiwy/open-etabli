#!/usr/bin/env bash
# One-command setup for this repository. Idempotent: run it again any time.
#
#   scripts/install.sh            install everything
#   scripts/install.sh --check    only report what is missing, change nothing
#
# What it does:
#   1. makes sure mise is available, then installs the tools pinned in mise.toml
#      (python, uv, resvg, typst)
#   2. installs what mise cannot provide: OpenSCAD (3D renders) and poppler (reading PDFs)
#   3. creates the Python environment with uv
#   4. links .agents/skills/* into .claude/skills/
#   5. runs scripts/doctor.sh
#
# It never uses sudo and never edits your shell or global mise configuration.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

CHECK_ONLY=0
[[ "${1:-}" == "--check" ]] && CHECK_ONLY=1

OS="$(uname -s)"
missing=()

say()  { printf '\n==> %s\n' "$*"; }
note() { printf '    %s\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }

brew_install() { # brew_install <formula|--cask name> <command it provides>
  local cmd="${!#}"
  if have "$cmd"; then note "$cmd already installed"; return 0; fi
  if (( CHECK_ONLY )); then missing+=("$cmd"); return 0; fi
  if ! have brew; then
    missing+=("$cmd")
    note "Homebrew not found; install $cmd yourself (https://brew.sh)"
    return 0
  fi
  note "brew install ${*:1:$#-1}"
  brew install "${@:1:$#-1}"
}

linux_hint() { # linux_hint <command> <hint>
  if have "$1"; then note "$1 already installed"; else missing+=("$1"); note "$1 missing: $2"; fi
}

# 1. mise ---------------------------------------------------------------------
say "mise"
if ! have mise; then
  if (( CHECK_ONLY )); then
    missing+=("mise")
  elif [[ "$OS" == "Darwin" ]] && have brew; then
    note "brew install mise"
    brew install mise
  else
    echo "mise is required and was not found. Install it from https://mise.jdx.dev/getting-started.html" >&2
    echo "then run this script again." >&2
    exit 1
  fi
fi

if have mise; then
  note "$(mise --version 2>/dev/null | head -1)"
  if (( ! CHECK_ONLY )); then
    mise trust --quiet "$ROOT/mise.toml"
    mise install
  fi
fi

# 2. tools outside mise -------------------------------------------------------
say "OpenSCAD and poppler"
if [[ "$OS" == "Darwin" ]]; then
  # The plain `openscad` cask is the 2021 release and no longer passes Gatekeeper.
  brew_install --cask openscad@snapshot openscad
  brew_install poppler pdftoppm
else
  linux_hint openscad "install a recent build, e.g. the AppImage from https://openscad.org/downloads.html#snapshots or your distro package"
  linux_hint pdftoppm "install poppler-utils (apt) / poppler-utils (dnf) / poppler (pacman)"
fi

# 3. Python environment -------------------------------------------------------
say "Python environment"
if have mise && (( ! CHECK_ONLY )); then
  mise exec -- uv sync
else
  note "skipped"
fi

# 4. skill links --------------------------------------------------------------
say "Skill links (.claude/skills -> .agents/skills)"
mkdir -p .claude/skills
for dir in .agents/skills/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  name="$(basename "$dir")"
  link=".claude/skills/$name"
  target="../../.agents/skills/$name"
  if [[ -L "$link" && "$(readlink "$link")" == "$target" ]]; then
    note "$name ok"
  elif (( CHECK_ONLY )); then
    missing+=("skill link $name")
  elif [[ -e "$link" && ! -L "$link" ]]; then
    note "$link exists and is not a link; left untouched"
    missing+=("skill link $name")
  else
    ln -sfn "$target" "$link"
    note "$name linked"
  fi
done

# 5. verify -------------------------------------------------------------------
if (( ${#missing[@]} )); then
  say "Still missing"
  for m in "${missing[@]}"; do note "$m"; done
fi

if (( CHECK_ONLY )); then
  (( ${#missing[@]} == 0 )) && say "Nothing missing"
  exit $(( ${#missing[@]} > 0 ))
fi

say "Doctor"
if have mise; then
  mise exec -- scripts/doctor.sh
else
  scripts/doctor.sh
fi
