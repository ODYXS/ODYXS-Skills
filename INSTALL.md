# Install

One skill tree, four hosts. Install every pack. Folder names are unique, so a flat install does not collide.

This branch is the Codex set. Each skill folder and `name` is lowercase letters, digits and hyphens, and the two match. `odyxs-ui-rules-design` is the old `ODYXS-UI-Rules&Design`.

| Host | Way in | How to call a skill |
|---|---|---|
| Claude Code | plugin marketplace | `/odyxs-core:odyxs-testing` |
| Cursor | plugin marketplace, or skill folders | `/odyxs-testing` |
| Grok Build Terminal | reads the Claude Code install, or skill folders | `/odyxs-testing` |
| Grok Build Agents Window | Cursor plugins, or `~/.agents/skills/` | `/odyxs-testing` |
| Codex | Codex plugin marketplace, or `~/.agents/skills/` | `$odyxs-testing` |

Use **one** way per host. A plugin install plus linked folders lists every skill twice.

## Claude Code

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-core@odyxs-skills --scope user
claude plugin install odyxs-web@odyxs-skills --scope user
claude plugin install odyxs-media@odyxs-skills --scope user
claude plugin install odyxs-extras@odyxs-skills --scope user
claude plugin install odyxs-engineering@odyxs-skills --scope user
claude plugin install prompt-refiner@odyxs-skills --scope user
```

Restart or run `/reload-plugins`.

## Cursor

In Customize, choose **From GitHub Repository** (or `/add-plugin`), give `ODYXS/ODYXS-Skills`, then install all six plugins at user scope. The marketplace is `.cursor-plugin/marketplace.json`.

## Grok Build Terminal

It reads Claude Code marketplaces, plugins and skills, so the Claude Code install is enough.

## Codex

```
codex plugin marketplace add ODYXS/ODYXS-Skills --ref cursor/codex-skill-names-9c62
```

Then install all six plugins. The marketplace is `.agents/plugins/marketplace.json`. Each pack also has a root `plugin.json` and a `.codex-plugin/plugin.json`.

Codex also reads `~/.agents/skills/`, so the skill-folder loop below works when you do not install the plugins. Mention a skill with `$odyxs-testing`.

Codex CLI 0.176.0 and later omit skill descriptions from the first skill list, and pick a skill when its name matches the task. To put the descriptions back, set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` and restart Codex.

## Skill folders (fallback, and Grok Build Agents Window)

`~/.agents/skills/` is the one user folder that both Grok Build surfaces read. Claude Code reads `~/.claude/skills/`, Grok Build Terminal also `~/.grok/skills/`, Cursor also `~/.cursor/skills/`.

Link or copy whole folders, never only `SKILL.md`: scripts, references and assets travel with the skill. Link only the hosts you did not install as plugins.

macOS, Linux (clone first, run from the repository root):

```bash
mkdir -p ~/.agents/skills
for d in odyxs-*/skills/* prompt-refiner/skills/*; do
  ln -sfn "$PWD/$d" ~/.agents/skills/"$(basename "$d")"
done
# same loop with ~/.claude/skills, ~/.grok/skills or ~/.cursor/skills if that host has no plugin install
```

Windows PowerShell (junctions need no elevation):

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Get-ChildItem -Directory odyxs-*\skills\*, prompt-refiner\skills\* | ForEach-Object {
  $target = Join-Path "$HOME\.agents\skills" $_.Name
  if (-not (Test-Path $target)) { New-Item -ItemType Junction -Path $target -Target $_.FullName | Out-Null }
}
```

The engineering skills also read two shared files (`../../references/` from a skill folder, `../../../references/` from a part folder). In a flat install, link that folder too: `odyxs-engineering/references` to `~/.agents/references` (same level as `skills/`; likewise under `~/.claude`, `~/.grok` or `~/.cursor` if you link there).

## After installing

- Sound effects: `python setup.py init --uisfx` in `odyxs-sound/sfx/scripts/` fetches the UI sounds (needs Node.js).
- Blender checks: copy the two scripts of `odyxs-mechanical/checks/scripts/` into your project.

## prompt-refiner on Cursor, Grok Build and Codex

Only the `odyxs-prompt-engineer` skill works there. Use `/odyxs-prompt-engineer --for cursor <prompt>`, `--for grok`, or `--for codex`. In Codex, mention it as `$odyxs-prompt-engineer`. The always-on rewrite hook, the chip, the Haiku/Sonnet routing and `/refiner` are Claude Code only.

## Updating from the old names

Skills were renamed on 2027-01-01 ([map](docs/rename-2027-01.md)). Remove old copies or links (`viewport-qa`, `ui-craft`, ...) so the same skill is not loaded twice.

Related skills were merged on 2027-01-02 ([map](docs/rename-2027-01.md#merged-on-2027-01-02)): remove links or copies whose folder no longer exists, then run the link loop again.

This branch then lowercased the merged names ([map](docs/rename-2027-01.md#lowercase-for-codex)). Remove links or copies that still use the capitalised folder names.
