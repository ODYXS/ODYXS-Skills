# odyxs-sound sfx: small-sound layer and bed

Moved out of `../GUIDE.md` (step 4), with the measurements behind them. Only for a film whose sound is SFX and nothing
else; run the scripts from the skill folder.

**Small-sound layer (`texture.py`): only for a film whose sound is one thing, SFX and nothing else.** In nine finished
SFX reels the pause between gestures is 0.5–1.2 s (median 0.7), the longest hole 1.4–5.8 s (median 2.5). Six films voiced
by the skill, measured the same way, had pauses of 0.7–1.5 s and holes up to 1.3–6.5 s (four of them with music, which
fills the holes there): small moves (a settle, a small appearance, a tremble) were left quiet on purpose, and in a film
without music nothing but sound can fill them. `texture.py SHEET --moments M.json` voices such moves of the PICTURE that
have no cue and lie in holes (longest hole first) with a short real drop or bubble from the main library (`water`, `pop`,
otherwise `click`; at most 0.3 s; never synthesis), 2–6 dB under the role's level, and only up to the pace of the
references, **in gestures per 10 s** (`--target`, default 9.0: the low edge of the middle of the nine references; no more
than 4 sounds per 10 s). What it does NOT do: it never touches your cues (it only adds `"texture": true`; running it again
replaces the layer, `--remove` removes it); it does not put a sound on a strong move or a cut without sound (that is a
hole, it lists them: voice them for real); it does not work under the film's own music or voice (`--even-with-audio`
overrides the refusal); it does not put a sound on a still picture. `--dry` only shows. Run `mix.py` again after it; the
critique counts such sounds as half an event and does not judge variety or balance against the author by them, nor put
them on the listen list. **Listen to the film with the layer and without it** (`--remove`): the script cannot hear
whether the small stuff gets in the way. Running `from_cues.py` again wipes the layer: run `texture.py` after it.

**Bed (`bed.py`): also only for a film whose sound is SFX and nothing else.** In finished SFX reels the sound never
drops out between events: the quietest tenth of the film sits on average 24 dB under the loudest 250 ms (median of nine;
middle −26…−21), there is 0 % digital silence (250 ms windows quieter than −70 dBFS) in seven of nine (2 % and 15 % in
two); films voiced by the skill had 4–67 %.
A person hears a room, a hum, wind, a pad; a film with clean silence between sounds sounds bare. `bed.py SHEET` takes ONE
long, dark (centroid up to 900 Hz), steady real recording from the library (`role: ambience`; voice, animals, songs,
water, fire, steps are dropped by tags and by name; steadiness is measured: `ripple`, the spread of 50 ms levels over a
second, at most 4 dB, and `swing` at most 12; `--list` shows the candidates with numbers, `--id N` or `--query` choose by
hand) and lays it under the whole film in pieces with an even overlap (`fade_curve: qsin`, no loop seam; three DIFFERENT
recordings in turn if the film is longer than one). **The level is absolute: −54 dBFS** (`--level`, the median of 250 ms
windows in the finished master; `mix.py` renders the film without the bed itself and runs it through the limiter and the
master, the `bed:` line in the output). This is a person's answer, not the references': three blind ladders of one
recording at −56 / −50 / −44 / −36 dBFS, −56 chosen every time, −50 called "all good", −44 and louder "loud", the version
without a bed called "empty" (so a bed is needed, but at the edge of hearing); the old rule of −24 dB under the loudest
place of a dense film gave about −34 and was "the hum gets in the way". `--floor DB` is the old relative rule (that many
dB under the loudest). The recording the person called an "all good" bed (wind, grass) passes the tag and brightness
filters and wins the ranking. What it does NOT do: it never touches your cues (it adds `"bed": true`; running it again
replaces it, `--remove` removes it); the critique does not count the bed as an event (no gesture, hook, variety or
hierarchy), and `verify.py` and `critique.py` judge the sounds on the track **without the bed**
(`*_sfx_track_nobed.wav`, written by `mix.py`): a bed fills any window, and a sound lost by the render would otherwise go
unnoticed; under the film's own music or voice it refuses (`--even-with-audio`). The `--style` table shows its effect in
the rows `the quietest tenth under the loudest` and `digital silence`. The bed does not touch the film's sounds: the track
without it equals the render without a bed to the sample, including when matching the loudness of the replaced layer
(measured without the bed). Running `from_cues.py` again wipes the bed: run `bed.py` after it. **Listen to the film with
the bed and without it** (`--remove`): the script cannot hear whether the hum gets in the way or sounds like "noise".
Human ears already corrected the choice once: on four films the "Ambient Noise" recording (clean lows up to 400–600 Hz,
the level moving by 5–8 dB about twice a second) was called "the hum gets in the way" in three of four, while steady
recordings measure 2–3 dB. So `bed.py` does not take moving recordings, and `bed.py --scan` measures the whole library
once (cache `ambience_steady.json`; the picker reads it too for `role: ambience`, and a moving recording drops in rank).
A bed is optional: if the person hears the film better without it, there is none (`--remove`).
