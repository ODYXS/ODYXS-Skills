# odyxs-ui-craft

Agent Skill (agentskills.io specification) for numeric, code-checkable UI craft: alignment rails, optical alignment, spacing rhythm, concentric radii, CSS patterns, hit targets and an AI-slop reject list. Works the same in Claude Code, Grok Build (Terminal and Agents Window) and OpenAI Codex.

## Install with the ODYXS-Skills pack

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-web@odyxs-skills --scope user
```

Claude Code then loads it as `odyxs-web:odyxs-ui-craft`.

## Install for all agents (canonical folder plus symlinks)

The repository-wide recipe for every pack, including Cursor, is in [`INSTALL.md`](../../../../INSTALL.md). The steps below install this skill alone (craft and landing parts together).

Keep one canonical copy in `~/.agents/skills/odyxs-ui-craft/`. Codex and both Grok Build surfaces read `~/.agents/skills/`. Claude Code does not, but it follows symlinks, and Grok Build Terminal also reads `~/.grok/skills/`.

macOS, Linux, Git Bash:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills ~/.grok/skills
cp -r odyxs-ui-craft ~/.agents/skills/odyxs-ui-craft
ln -s ~/.agents/skills/odyxs-ui-craft ~/.claude/skills/odyxs-ui-craft
ln -s ~/.agents/skills/odyxs-ui-craft ~/.grok/skills/odyxs-ui-craft
```

Windows PowerShell (symlinks need Developer Mode or an elevated shell):

```powershell
$canon = "$HOME\.agents\skills\odyxs-ui-craft"
New-Item -ItemType Directory -Force "$HOME\.agents\skills","$HOME\.claude\skills","$HOME\.grok\skills" | Out-Null
Copy-Item -Recurse -Force .\odyxs-ui-craft $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.claude\skills\odyxs-ui-craft" -Target $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.grok\skills\odyxs-ui-craft" -Target $canon
```

For one project instead of the user folder, use `.agents/skills/odyxs-ui-craft/` as the canonical folder and symlink `.claude/skills/odyxs-ui-craft` and `.grok/skills/odyxs-ui-craft` to it.

The folder name must stay `odyxs-ui-craft`: it has to match `name` in the frontmatter.

## Validate

If the reference validator is installed: `skills-ref validate ./odyxs-ui-craft`.
