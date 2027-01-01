---
name: odyxs-sound
description: >-
  Sound for videos from real recordings, never synthesized: sound effects placed on the exact frame, or a full licensed soundtrack with music, mix, master and credits. Use for "add sound effects", SFX, whoosh/click/typing sounds, sound design, music, score, licence check, "ajoute des bruitages", "bande son", "musique de la vidéo", "озвучь", "добавь звуки". Not for only judging audio (odyxs-earshot).
---

# Sound

Read the guide for the task before you act; read more than one when the task spans them.

| Task | Read |
|---|---|
| Sound effects only, on a film that keeps its own music or voice, or an SFX-only film | `sfx/GUIDE.md` |
| A whole soundtrack: music, foley, ambience, mix, master, music licence check, credits | `soundtrack/GUIDE.md` |

Paths inside a guide (`scripts/`, `references/`, `<this skill>`, `<skill>`) are relative to that part folder, not to this one.

## Always, even if no guide is read
- **Sound is never synthesized.** Sources are real licensed recordings. One exception, in `sfx` only: the uisfx CC0 interface sounds for interface moments (`--ui library` turns it off). No fitting sound: the moment stays quiet and is reported.
- **Licence gate.** Allowed: CC0, public domain, CC BY 2.0-4.0, Mixkit free licences, Pixabay. Forbidden: NC, ND, SA, Sampling+, personal, custom, disputed. Unverified = blocked. CC BY credits go in the video description. Never commit or publish downloaded recordings.
- You cannot hear: never say it sounds good. Say what was measured and what the user should listen to.
- Numbers: the `soundtrack` guide owns loudness and true-peak targets; the `sfx` guide owns hit placement and typing rate for effects-only work.
- Do not change the project or the skill folder in `sfx` work; use your own `work/` and `result/` folders. Run `soundtrack` scripts with `python -I`.
