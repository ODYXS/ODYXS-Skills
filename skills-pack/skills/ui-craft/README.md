# ui-craft

Agent Skill (agentskills.io specification) for numeric, code-checkable UI craft: alignment rails, optical alignment, spacing rhythm, concentric radii, CSS patterns, hit targets and an AI-slop reject list. Works the same in Claude Code, Grok Build (Terminal and Agents Window) and OpenAI Codex.

## Install with the ODYXS-Skills pack

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install skills-pack@odyxs-skills --scope user
```

Claude Code then loads it as `skills-pack:ui-craft`.

## Install for all agents (canonical folder plus symlinks)

Keep one canonical copy in `~/.agents/skills/ui-craft/`. Codex and both Grok Build surfaces read `~/.agents/skills/`. Claude Code does not, but it follows symlinks, and Grok Build Terminal also reads `~/.grok/skills/`.

macOS, Linux, Git Bash:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills ~/.grok/skills
cp -r ui-craft ~/.agents/skills/ui-craft
ln -s ~/.agents/skills/ui-craft ~/.claude/skills/ui-craft
ln -s ~/.agents/skills/ui-craft ~/.grok/skills/ui-craft
```

Windows PowerShell (symlinks need Developer Mode or an elevated shell):

```powershell
$canon = "$HOME\.agents\skills\ui-craft"
New-Item -ItemType Directory -Force "$HOME\.agents\skills","$HOME\.claude\skills","$HOME\.grok\skills" | Out-Null
Copy-Item -Recurse -Force .\ui-craft $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.claude\skills\ui-craft" -Target $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.grok\skills\ui-craft" -Target $canon
```

For one project instead of the user folder, use `.agents/skills/ui-craft/` as the canonical folder and symlink `.claude/skills/ui-craft` and `.grok/skills/ui-craft` to it.

The folder name must stay `ui-craft`: it has to match `name` in the frontmatter.

## Validate

If the reference validator is installed: `skills-ref validate ./ui-craft`.
