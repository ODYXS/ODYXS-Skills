# ODYXS-Sound soundtrack: steps and commands

Moved out of `../GUIDE.md`, which holds the step table, the licence gate and the interpreter rule: `<skill>` is the skill
folder (the parent of this one) and `{{PY}}` the interpreter described there. Read the section of the step you are on.

### 2. Sourcing, per category (`../templates/prompts/sourcing.md`)
Typical launch-film categories: `ui` (clicks, taps, toggles, pops), `keyboard`, `motion` (whooshes, risers),
`impacts` (reveal hits, the logo), `ambience`, `music`; a character film adds `foley`, its worlds, its objects.
Freesound (CC0 / CC BY; HQ preview `cdn.freesound.org/previews/<id//1000>/<id>_<user>-hq.ogg`), Mixkit (WAV
`assets.mixkit.co/active_storage/sfx/<id>/<id>.wav`), composer libraries for music; licences read on each item's own
page (`licences.md`); polite sequential downloads; every file measured:
```
{{PY}} -I <skill>/scripts/analyze.py audio/assets/ui/* --png out/audio-review/ui --out out/audio-review/ui.json
{{PY}} -m earshot realness audio/assets/ui/                  # gate: "real or pro-produced" (re-check trims: --start --end)
{{PY}} -m earshot rank "a single crisp trackpad click" audio/assets/ui/ --top 5
{{PY}} -m earshot match <file> "a soft cork pop" --alts "a gunshot" "a balloon burst"
{{PY}} -m earshot find <long take> "a single mechanical key press" --top 8   # trims; skip any marked head cut / tail cut
```

### 4. Music (`../templates/prompts/music_supervisor.md`)
One licensed track whose structure fits the film. Write the arc per film bar (`../templates/arc.json`), then:
```
{{PY}} -I <skill>/scripts/arrange.py audio/assets/music/<track> --film-bpm 120 --arc audio/arc.json --out out/audio-review/music/arrange.json
```
It fits the tempo, moves the grid onto the measured attacks (beat trackers lag 20-50 ms), proposes the downbeat
phase, anchors the drop film bar on the strongest drop candidate and drafts segments at bar lines (a ready-to-paste
`music` block). The downbeat is the weak spot: when it prints LOW confidence (on one of the two tracks it was tested on
it was half a bar off), decide between the two printed grids from the first note, the section entrances and the chord
changes in the bar table, and re-run with `--phase N`. Then edit by judgement: harmony continues across each splice,
the drop's downbeat on the hero frame, the final chord on the logo, `tail_fade` into the end.

### 5. Design fragments, per category (`../templates/prompts/designer.md`)
`audio/design/<category>.json` with samples (trims), slices (cut a take of many hits into single hits), pools, rules
on cue events, free placements, ambience beds, the music block. Reference with every key and real examples:
`design-format.md`; a complete launch-video example: `../templates/design_fragment.json` (its file names are
placeholders such as `mk-0000_mouse-click.wav`: it renders once each one is replaced by a real recording from your
manifests; mix.py stops and lists the missing files until then).
Verify alone:
```
{{PY}} -I <skill>/scripts/mix.py --only ui --dump out/audio-review/ui/dump        # every trim as WAV + numbers
{{PY}} -I <skill>/scripts/mix.py --only ui --trace out/audio-review/ui/adds.json --out out/audio-review/ui/solo.wav
{{PY}} -I <skill>/scripts/qa.py --only ui --report out/audio-review/ui/solo_report.json --stems out/audio-review/ui/solo_stems --trace out/audio-review/ui/adds.json --out out/audio-review/ui/qa.json
{{PY}} -m earshot timeline out/audio-review/ui/solo.wav --cues out/cues.json
```

### 6-7. Integrate, QA, listen
```
{{PY}} -I <skill>/scripts/mix.py --root . --design audio/sounddesign.json --cues out/cues.json --trace out/qa/adds.json
{{PY}} -I <skill>/scripts/qa.py --layers                      # clicks, edges, audibility, harshness, loudness, coverage, sync, density
{{PY}} -I <skill>/scripts/qa.py --listen --realness --video out/film.mp4   # + earshot timeline, sheet, critique, realness
{{PY}} -m earshot critique out/audio/soundtrack.wav --video out/film.mp4    # scorecard vs professional launch films
{{PY}} -m earshot sheet out/audio/soundtrack.wav -o out/qa/sheet.png --video out/film.mp4 --cues out/qa/cues_sounded.json
```
`qa.py` ties every finding to the rule and sample that caused it (the trace). It is usable without the models;
`--listen` adds earshot's transcript (`out/qa/qa_timeline.txt`), annotated sheet and scorecard.

### 8-9. Critique and fix
Five read-only critics in parallel, each with its prompt: `../templates/prompts/critic_sync.md`, `../templates/prompts/critic_edges.md`, `../templates/prompts/critic_masking.md`,
`../templates/prompts/critic_tonal.md`, `../templates/prompts/critic_director.md`. Each tests its fixes as a variant in its own folder:
```
{{PY}} -I <skill>/scripts/variant.py --ops out/audio-review/critic_tonal/ops_v1.json --out out/audio-review/critic_tonal/v1 --render --qa
```
and returns ranked issues with exact operations and before -> after numbers. Then ONE fixer (`../templates/prompts/fixer.md`) merges the
operations, resolves conflicts, checks the merged variant against the previous qa.json, and applies it
(`variant.py --apply`, originals backed up). Acknowledge confirmed deliberate exceptions with `"qa_ok": "<reason>"`.
At least one round; a second when levels or the music edit changed.

### 10. Master, credits, mux
`mix.py` masters with `master.py` (-14 LUFS, true-peak limiter, ceiling 0.77 linear; gate +-0.5 LU and <= -1.5 dBTP).
```
{{PY}} -I <skill>/scripts/audit.py --root . --report out/qa/mix_report.json            # exit 0
{{PY}} -I <skill>/scripts/credits.py --root . --design audio/sounddesign.json --audit audio/assets/manifests/audit.json
node <skill>/scripts/mux.mjs --video out/film.mp4 --audio out/audio/soundtrack.wav --out out/film_sound.mp4
{{PY}} -m earshot timeline out/film_sound.mp4 --cues out/qa/cues_sounded.json          # the finished file, heard
```
`CREDITS.md` + `out/CREDITS_description.txt` (paste into the video description: CC BY credits are required there).
`mux.mjs` stream-copies the picture and cuts the AAC audio to the picture's duration.
