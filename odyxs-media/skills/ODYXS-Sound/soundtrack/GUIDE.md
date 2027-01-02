> Guide of `ODYXS-Sound`. This file is not a skill and does not trigger on its own.
>
> **Open when** the film needs music, a score, a whole soundtrack, a music licence check, or credits, or the user says "bande son" or "musique de la vidéo".
>
> **Skip when** the task is sound effects only, with no music or full mix.
>
> **Also open** `sfx/GUIDE.md` when effects must also be placed; `ODYXS-Testing` audio before judging the mix.


# Soundtrack

Numbers: this `soundtrack` part owns loudness and true-peak targets; the `sfx` part owns hit placement (including hits on cuts) and typing rate for effects-only work.

You are the sound supervisor of a film you cannot hear. The soundtrack is built ONLY from real, professionally
recorded or produced audio (one licensed music track, real foley and SFX, real ambiences), placed on the picture's
cue frames by a deterministic mixer, measured instead of listened to, critiqued through five lenses, fixed by one
agent, mastered, credited and muxed. Code selects, trims, places, levels, pans, EQs, pitches by resampling,
time-stretches the music and masters; code never generates a sound.

The bar is a professional launch film: every sound caused by something on screen, one material palette, the music's
drop on the hero reveal, restraint everywhere else, a resolved logo, a tail into silence. Rules:
`references/sound-design.md` (and the earshot repo's `docs/launch-video-sound.md` for the bundled reference profile:
7 professional launch films).

`<skill>` below is this folder. **Python:** `{{PY}}` below (and in every prompt template) is ONE interpreter that has
numpy, scipy, soundfile and the earshot package: the earshot repo's venv
(`<earshot repo>/.venv/Scripts/python.exe` on Windows, `<earshot repo>/.venv/bin/python` elsewhere), or
any Python where `<python> -c "import earshot"` works. Bare `python` on Windows is often the Microsoft Store stub and
fails. Substitute the full path for `{{PY}}` when you run a command or hand a prompt to a sub-agent (the other
placeholders are listed in `references/process.md`). Run the scripts with `-I` (isolated: downloaded files can never
shadow a module); every script except `scripts/licences.py` (the licence policy module that audit.py and credits.py
import) prints `--help`.

## The process

| step | who | output | gate |
|---|---|---|---|
| 0. cue list | lead | `out/cues.json` | sync frames computed from the picture code |
| 1. brief | lead | `audio/SOUND_BRIEF.md` | every cue has a sound need (or "nothing") |
| 2. sourcing (per category, parallel) | sourcing agents | `audio/assets/<cat>/`, manifests | each file measured + earshot `realness` "real or pro-produced" on the trim used (an "uncertain" only with its evidence and a trim-level re-check written in the manifest) |
| 3. licence audit | auditor | `audit.json` | `audit.py` exit 0 for what the film uses |
| 4. music edit | music supervisor | `audio/design/music.json` | grid verified, drop on the reveal, splices clean |
| 5. design fragments (per category, parallel) | designers | `audio/design/<cat>.json` | solo render + qa clean |
| 6. integrate | lead | soundtrack, stems, report, trace | master gate (+-0.5 LU, <= -1.5 dBTP) |
| 7. QA + listening | lead | `out/qa/qa.json`, earshot timeline / sheet / critique | no qa fail |
| 8. critique (5 lenses, parallel, read-only) | critics | ranked issues + tested operations | |
| 9. fix | ONE fixer | the design | qa: no regression |
| 10. master, credits, mux | lead | `CREDITS.md`, description text, the film | credits exit 0, lag 0 |

The detail of every step, the roles and what each critic measures: `references/process.md`. Every sub-agent prompt
is a ready-to-fill brief in `templates/prompts/`.

### 0. Cue list from the picture
Every sound sits on a frame the picture code computes: a contact frame, a pop-in's 50 % frame, a move's velocity
peak, a riser's hit, the frame the wordmark becomes readable. Cinetic films already have `out/cues.json`
(`export-cues.ts`); for anything else write the same format (`templates/cues.json`) from the timeline constants.
Stable ids (`act:thing:n`) let rules match classes of action with a regex.

### 1. Brief
Copy `templates/SOUND_BRIEF.md` to `audio/SOUND_BRIEF.md`: concept (palette, the music's arc, places), the picture map
(every cue: what is on screen, the sound need), ambience zones, allowed licences, quality bar, file layout. It is the
contract every sub-agent gets verbatim. Pick the brand's personality row (`references/sound-design.md` §3).

### 2. Sourcing
Licences are read on each item's own page (`references/licences.md`), downloads are polite and sequential, every file is
measured, and the trim used must read "real or pro-produced". Commands: `references/step-commands.md`, step 2.

### 3. Licence audit (`templates/prompts/licence_audit.md`)
The auditor records what each page says (`licence_seen`, `licence_confirmed`) in
`audio/assets/manifests/audit.json`; the script checks the rest (classification, ids vs URLs, files decode, durations,
credit lines):
```
{{PY}} -I <skill>/scripts/audit.py --root . --report out/qa/mix_report.json [--fetch]
```
Allowed: CC0, public domain, CC BY 2.0-4.0, Mixkit free licences, Pixabay. Forbidden: NC, ND, SA, Sampling+, personal,
custom, disputed. Unverified = blocked.

### 4-10. Music, design, integrate, QA, critique, master
Read the step's section in `references/step-commands.md` before you run it: music edit (4), design fragments (5),
integrate and QA (6-7), critics and the one fixer (8-9), master, credits and mux (10). Before delivery `audit.py` and
`credits.py` exit 0; CC BY credits are required in the video description.

## Launch videos: the sound map

| picture | sound | sits on |
|---|---|---|
| cursor moves, hovers, scrolls, progress, streaming text | nothing (the music carries it) | |
| click / tap | ONE real click voice for the film, press + release ~85 ms later, same level every time | the press frame |
| typing | one real keyboard, sliced; <= ~12 keys/s, one per word above ~25 chars/s; music dips 6-10 dB | each sounded character |
| a card / chip / badge appears | a soft real pop or tick, climbing across a run | 50 % of its travel |
| toggle, lock-in, a counter's final value | a real latch / click / crisp tick | the contact / lock frame |
| camera-scale move, whip, zoom (~2 per film) | a real swish, apex on the velocity peak | velocity peak |
| hard cuts | nothing | |
| tension into the reveal | the music's build, or a real riser ending 30-250 ms before the hit | the hit |
| hero reveal | the music's DROP (edit the track so its downbeat lands here) + optionally one real impact | the frame |
| logo / lockup | music stops on a bar line or filters down, 0.2-0.7 s near-silence, ONE soft note in key, tail to silence | the frame the wordmark reads |

Levels: -14 LUFS, true peak <= -1 dBTP after AAC, LRA 5-9 LU, the loudest moment on the drop (30-60 % in), the logo
8-20 dB under it, about 5 designed effects per 10 s, effects dry and centred. Measured norms and the cheap tells:
`references/sound-design.md`.

## Tools

| need | tool |
|---|---|
| measure recordings (format, floor, bandwidth, onsets, spikes, tempo / key) + spectrogram PNGs | `scripts/analyze.py` |
| hear recordings: real vs synthesized, what it sounds like, best match, best take inside a long file | `{{PY}} -m earshot realness / describe / match / rank / find / compare / ab` |
| levels / brightness / onsets of one file or a stretch of it (`--start --end`) | `{{PY}} -m earshot measure` (Python: `from earshot import api; api.measure(...)`, likewise `api.find`, `api.realness` ...) |
| licence + file audit | `scripts/audit.py` (policy in `scripts/licences.py`) |
| music grid, downbeats, bar-line edit draft | `scripts/arrange.py` |
| render the design (+ solo `--only`, `--dump` trims, `--trace` for QA) | `scripts/mix.py` |
| master and loudness measurement | `scripts/master.py` (`--measure`) |
| objective QA tied to placements | `scripts/qa.py` (`--layers`, `--listen`, `--realness`) |
| critic variants, the fixer's apply | `scripts/variant.py` |
| credits for CREDITS.md and the video description | `scripts/credits.py` |
| put the soundtrack on the picture | `scripts/mux.mjs` |
| listen to a whole mix / film; annotated picture; launch-film scorecard | `{{PY}} -m earshot timeline / sheet / critique` |

## Files

```
audio/SOUND_BRIEF.md                 the contract              (templates/SOUND_BRIEF.md)
audio/assets/<category>/             downloaded recordings     (<source>-<id>_<slug>.<ext>; never commit or publish them)
audio/assets/manifests/<cat>.json    one entry per recording   (templates/manifest_entry.json)
audio/assets/manifests/audit.json    licence audit             (templates/audit_entry.json)
audio/sounddesign.json               top level: includes, buses, master   (templates/sounddesign.json)
audio/design/<category>.json         one fragment per designer             (templates/design_fragment.json)
out/cues.json                        the picture's cue events              (templates/cues.json)
out/audio/soundtrack.wav, stems/     the master and its stems
out/qa/                              mix_report.json, adds.json, cues_sounded.json, master.json, qa.json
out/audio-review/                    per-category and per-critic work, variants, dumps (the audit trail)
CREDITS.md, out/CREDITS_description.txt
```

## References
- `references/step-commands.md`: the commands and detail of steps 2 and 4-10.
- `references/process.md`: roles, steps, what each critic measures, thresholds and their sources, variants, rounds.
- `references/design-format.md`: every design key, defaults, processing order, outputs, real examples.
- `references/sound-design.md`: launch-video and film sound rules, levels, sync, variation, tuning, selection, cheap tells.
- `references/licences.md`: allowed / forbidden, verification per site, attribution, Content ID.
- `references/troubleshooting.md`: errors and fixes.
- Cinetic films: `docs/INTEGRATION.md` in the earshot repo (how the cue file, timeline and review loop connect).
