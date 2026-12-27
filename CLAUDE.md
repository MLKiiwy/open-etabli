@AGENTS.md

## Claude Code

- Skills live in `.agents/skills/`; `.claude/skills/<name>` are symlinks created by `scripts/install.sh`.
  Edit the files under `.agents/skills/`.
- To look at a drawing, run `mise run preview <project>` and read the PNG files in `build/<project>/`.
  To read a reference PDF from `examples/`, convert pages with `pdftoppm -png -r 80` into `build/`.
- Project MCP servers are declared in `.mcp.json`. Others that were reviewed, and why they are not
  wired, are in `docs/references/ai-tooling.md`.
