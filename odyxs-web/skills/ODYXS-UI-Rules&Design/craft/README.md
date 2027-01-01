# ODYXS-UI-Rules&Design

Agent Skill (agentskills.io specification) for numeric, code-checkable UI craft: alignment rails, optical alignment, spacing rhythm, concentric radii, CSS patterns, hit targets and an AI-slop reject list. Works the same in Claude Code, Grok Build (Terminal and Agents Window) and OpenAI Codex.

## Install with the ODYXS-Skills pack

```
claude plugin marketplace add ODYXS/ODYXS-Skills
claude plugin install odyxs-web@odyxs-skills --scope user
```

Claude Code then loads it as `odyxs-web:ODYXS-UI-Rules&Design`.

## Install for all agents (canonical folder plus symlinks)

The repository-wide recipe for every pack, including Cursor, is in [`INSTALL.md`](../../../../INSTALL.md). The steps below install this skill alone (craft and landing parts together).

Keep one canonical copy in `~/.agents/skills/ODYXS-UI-Rules&Design/`. Codex and both Grok Build surfaces read `~/.agents/skills/`. Claude Code does not, but it follows symlinks, and Grok Build Terminal also reads `~/.grok/skills/`.

macOS, Linux, Git Bash:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills ~/.grok/skills
cp -r ODYXS-UI-Rules&Design ~/.agents/skills/ODYXS-UI-Rules&Design
ln -s ~/.agents/skills/ODYXS-UI-Rules&Design ~/.claude/skills/ODYXS-UI-Rules&Design
ln -s ~/.agents/skills/ODYXS-UI-Rules&Design ~/.grok/skills/ODYXS-UI-Rules&Design
```

Windows PowerShell (symlinks need Developer Mode or an elevated shell):

```powershell
$canon = "$HOME\.agents\skills\ODYXS-UI-Rules&Design"
New-Item -ItemType Directory -Force "$HOME\.agents\skills","$HOME\.claude\skills","$HOME\.grok\skills" | Out-Null
Copy-Item -Recurse -Force .\ODYXS-UI-Rules&Design $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.claude\skills\ODYXS-UI-Rules&Design" -Target $canon
New-Item -ItemType SymbolicLink -Path "$HOME\.grok\skills\ODYXS-UI-Rules&Design" -Target $canon
```

For one project instead of the user folder, use `.agents/skills/ODYXS-UI-Rules&Design/` as the canonical folder and symlink `.claude/skills/ODYXS-UI-Rules&Design` and `.grok/skills/ODYXS-UI-Rules&Design` to it.

The folder name must stay `ODYXS-UI-Rules&Design`: it has to match `name` in the frontmatter.

## Validate

If the reference validator is installed: `skills-ref validate ./ODYXS-UI-Rules&Design`.
