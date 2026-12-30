# ADE · Agent Development Environment

Shared skills, runtime-specific roles and pinned OpenCode plugins.
Editing a checkout has no effect on installed copies.

## Install

Requires Node.js 22+ and Git. One command with GitHub CLI from any directory:

```sh
gh api repos/iDemetr/ade-hub/contents/tools/ade.mjs -H "Accept: application/vnd.github.raw+json" | node --input-type=module - install ai-native-project
```

For a standalone command, run once from the clone and repeat to upgrade the CLI:

```sh
npm pack --ignore-scripts
npm install -g --ignore-scripts ./ade-hub-1.0.0.tgz
```

Use `ade` from anywhere or `node tools/ade.mjs` from the clone:

```sh
ade list
ade install role:creator role:doc-gardener
ade install verification --project .
ade install plugin:vitals
ade status
ade update ai-native-project
ade update
```

| Selector | Default destination | With `--project DIR` |
| --- | --- | --- |
| Skill directory name | `~/.agents/skills/` | `DIR/.agents/skills/` |
| `role:<name>` | `~/.codex/agents/` | `DIR/.codex/agents/` |
| `plugin:<name>` | `~/.config/opencode/` | Global only |

The gardener role also installs its required skill. Restart the affected runtime to refresh discovery.
Use the same project argument for status and updates. Only managed items in that scope are updated.
To reproduce or roll back a snapshot, pass `--ref <full-hub-commit>` to install or update.
To pin the CLI too, pack it from a checkout at that SHA.

The CLI fetches committed Git objects from GitHub, even when run from a clone.
Receipts and Git caches live in `~/.ade/`. Status compares local contents with receipts offline.
Unknown files at a destination, local edits, missing files and links block replacement.
Save customizations elsewhere and restore the installed contents before updating.

## Develop

Change [skills](skills) or [Codex roles](agents), run `npm test`, then commit and push.
A normal clone works without plugin access. Initialize only the plugin you need.

```sh
git submodule update --init -- plugins/vitals
git -C plugins/vitals switch main
git -C plugins/vitals pull --ff-only
git add plugins/vitals
git commit -m "Update vitals pin"
git push
```

Push plugin changes in their own repository before advancing the hub pin.
[Vitals](https://github.com/iDemetr/opencode-vitals) is public.
The two session plugins require authorized Git access. Their names and commit IDs are public.
