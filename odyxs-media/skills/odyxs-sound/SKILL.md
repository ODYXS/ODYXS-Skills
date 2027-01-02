---
name: odyxs-sound
description: >-
  Producing sound for a video from real recordings. Open sfx when the film needs sound effects only. Open soundtrack when the film needs music, a full mix, a licence check, or credits. Skip for only judging existing audio (odyxs-testing).
---

# Sound

This skill is the only trigger. A guide below does not trigger on its own. Open a guide only when its row matches. Open both only when the film needs both effects and a full soundtrack.

| Open this guide only when | Read |
|---|---|
| The film needs sound effects only, and keeps its own music or voice, or is an SFX-only film | `sfx/GUIDE.md` |
| The film needs music, a score, a whole soundtrack, a music licence check, or credits | `soundtrack/GUIDE.md` |

"Sound design" with no music opens `sfx/GUIDE.md`. "Bande son" or "musique de la vidéo" opens `soundtrack/GUIDE.md`.

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- **Sound is never synthesized.** Sources are real licensed recordings. One exception, in `sfx` only: the uisfx CC0 interface sounds for interface moments (`--ui library` turns it off). No fitting sound: the moment stays quiet and is reported.
- **Licence gate.** Allowed: CC0, public domain, CC BY 2.0-4.0, Mixkit free licences, Pixabay. Forbidden: NC, ND, SA, Sampling+, personal, custom, disputed. Unverified = blocked. CC BY credits go in the video description. Never commit or publish downloaded recordings.
- You cannot hear: never say it sounds good. Say what was measured and what the user should listen to.
- Numbers: the `soundtrack` guide owns loudness and true-peak targets; the `sfx` guide owns hit placement and typing rate for effects-only work.
- Do not change the project or the skill folder in `sfx` work; use your own `work/` and `result/` folders. Run `soundtrack` scripts with `python -I`.
