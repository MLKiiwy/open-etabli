# Template project — sample frame

**English** · [Français](README.fr.md)

The starting point for a new project, and the smoke test for the toolchain. It is a small table: four
legs, rails, a notched lower shelf and an overhanging top. It shows how a design is written; it is not
a finished piece of furniture.

| File | Role |
|---|---|
| [spec.md](spec.md) | Empty spec to fill in with the `project-spec` skill |
| [model/design.py](model/design.py) | The sample design: parameters, parts, placement |
| [plans/](plans/README.md) | The generated plan pack for the sample |

Try it:

```sh
mise run build _template     # regenerate plans/
mise run preview _template   # PNG previews in build/_template/
```

Then change `WIDTH` or `HEIGHT` at the top of `model/design.py` and build again: the cut list, the
shopping list and every drawing follow.

To start a real project, use the `new-project` skill or copy this folder (without `plans/`).
