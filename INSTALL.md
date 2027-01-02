# Install

One skill tree, three hosts. Install every pack. Folder names are unique, so a flat install does not collide.

| Host | Way in | Slash name |
|---|---|---|
| Claude Code | plugin marketplace | `/odyxs-core:ODYXS-Testing` |
| Cursor | plugin marketplace, or skill folders | `/ODYXS-Testing` |
| Grok Build Terminal | reads the Claude Code install, or skill folders | `/ODYXS-Testing` |
| Grok Build Agents Window | Cursor plugins, or `~/.agents/skills/` | `/ODYXS-Testing` |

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

- Sound effects: `python setup.py init --uisfx` in `ODYXS-Sound/sfx/scripts/` fetches the UI sounds (needs Node.js).
- Blender checks: copy the two scripts of `ODYXS-Mechanical/checks/scripts/` into your project.

## prompt-refiner on Cursor and Grok Build

Only the `ODYXS-Prompt-Engineer` skill works there. Use `/ODYXS-Prompt-Engineer --for cursor <prompt>` or `--for grok`. The always-on rewrite hook, the chip, the Haiku/Sonnet routing and `/refiner` are Claude Code only.

## Updating from the old names

Skills were renamed on 2027-01-01 ([map](docs/rename-2027-01.md)). Remove old copies or links (`viewport-qa`, `ui-craft`, ...) so the same skill is not loaded twice.

Related skills were merged on 2027-01-02 ([map](docs/rename-2027-01.md#merged-on-2027-01-02)): remove links or copies whose folder no longer exists, then run the link loop again.
