---
name: new-project
description: Scaffold a new woodworking project folder under projects/ from the template. Use when the owner wants to start a new piece (a shelf, a table, a planter) or asks to add a project to the repository.
---

# New project

1. Pick a short lowercase name with hyphens (`garden-bench`). Check `projects/` for a clash.
2. Copy the template, without its generated plans:

   ```sh
   mkdir -p projects/<name>/model
   cp projects/_template/spec.md projects/<name>/spec.md
   cp projects/_template/spec.fr.md projects/<name>/spec.fr.md
   cp projects/_template/model/design.py projects/<name>/model/design.py
   ```

3. In `spec.md`: set the title, set `Status: draft`, and clear the example answers. Do the same in
   `spec.fr.md`.
4. In `model/design.py`: set `Design(name="<name>", title=Text("…", fr="…"))`. Leave the sample parts
   until the spec is approved — do not start modelling yet.
5. Write `projects/<name>/README.md`: one paragraph on what the piece is, its status, and links to
   `spec.md` and (later) `plans/README.md`. Write its translation `README.fr.md`, linking to the
   `.fr.md` files.
6. Add a row to the project table in the root `README.md` and in `README.fr.md`.
7. Stamp the French files and run the check (`docs/conventions.md`, section Languages):

   ```sh
   mise run translations --stamp projects/<name>/spec.fr.md projects/<name>/README.fr.md README.fr.md
   mise run translations
   ```

8. Hand over to the `project-spec` skill. Nothing is drawn before the spec is approved.

Do not commit unless asked.
