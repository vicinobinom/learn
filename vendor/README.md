# Vendored code

## understand-anything-plugin

- Source: <https://github.com/KnowifyLab/Understand-Anything>
- Commit: `c52a8315e7e6df3c56cac6313a3d3dd9cbd7900a` (plugin version 2.10.8)
- License: MIT, see `understand-anything-plugin/LICENSE`
- Local changes: `pnpm-lock.yaml` was regenerated because the upstream copy of
  the plugin lockfile did not match its `package.json` files.

The skills are linked from `.claude/skills/` and the agents from
`.claude/agents/`, so they load without installing a plugin.

Run `scripts/setup-understand-anything.sh` once in each new cloud session before
using them.

The plugin's hooks (update check and automatic graph update) are not enabled.
`understand-publish` sends the knowledge graph to an external service: use it
only when the user explicitly asks.
