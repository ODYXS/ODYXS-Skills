# odyxs-sound sfx: human ears, taste tests, masking model, describing model

Moved out of `../GUIDE.md` (step 6). Run the scripts from the skill folder.

**The only ears there are belong to a person; make them cheap.** `listen_page.py build FOLDER --moments FILM.mp4
--critique RESOLVED WAV` cuts the list's moments into 3-second pieces and builds a page: the critique's question
under each, a one-tap verdict (ok / loud / buried / harsh / extra / missing) and a note; `--ab LABEL v1.mp4 v2.mp4
[v3]` puts versions of one film under 1 and 2 in random order (bed or not, two bed levels, original or the skill),
switching on the fly; a pair can have its own question (`"label ## question"`), its own version names (`--labels` can
repeat: the set matching the number of versions is used), pieces shorter than 8 s loop, up to nine versions.
`listen_page.py serve FOLDER [--lan]` (with `--lan` the page also opens on a phone on the same network: that one time on
a speaker); answers are written to `verdicts.json` on every tap; `results FOLDER [--log]` unblinds them (what won,
which marks a version got) and with `--log` appends them to the skill's `listening_log.json`: data to check the
numbers against (the masking model below, the thresholds). Do not fit the answers to the numbers: the page shows the
question, not a number.
**Taste by category (`taste_test.py`)**: which sound is good for a click, a transition or a hit is decided by one
person, and the library holds hundreds of sounds per role. The test takes one and the same picture from the person's
films (a button, a wipe, a cut to a title, a notification; `hosts.json` names the moment) and puts ten different sounds
of one role on it: the three the picker would take first (so the skill's default is tested too) and the seven most
unlike each other in brightness, attack, length and weight. Each category has a repeat of one sound and one sound of
another role (controls: does one ear say the same thing twice, does the picture decide; marked in the results, the
person is told). A clip is the sound where `mix.py` would put it (role level, no normalization). Verdicts: love / ok /
not here (a good sound, but not for this picture: mark what it is better for) / never; reasons and "better for" as
chips. `taste_test.py plan OUT --hosts hosts.json`, `render OUT`, `page OUT`, then `listen_page.py serve OUT/page`;
`results OUT` prints by category the verdicts, the agreement of the repeat, what the picture said about the other
role, how the loved differ from the rejected (median brightness, attack, length) and how the picker's first three
were rated; `--apply` puts "love" into `taste.json` `love` (the picker prefers them), "never" into `ban` (never taken),
"not here" into `not_for` (ranked 1.2 lower in that role, not a ban), "better for" into `better_for`, the rest into
`notes`. Ratings accumulate in `taste_ratings.json` (a personal file, not packaged; one entry per role and sound: one
file can sit in several roles); `taste_test.py round OUT --hosts H.json --roles ...` makes the next round in one
command (rated sounds are not taken; `render --only ROLE` rebuilds one section). The `ambience` section is the bed: a
recording is laid under the picture with three identical "loved" sounds on top (`accompany` in hosts.json), and the
person judges the background; the controls there are a repeat and a "known" bad hum. `plan --reuse N` puts N
already rated sounds (best and worst) into a new picture: does the verdict belong to the sound or to the picture;
`ladder OUT --hosts H --sounds ...` lays one background recording at several levels and without it (blind, 1 / 2 / 3
...): the answer is a level, not a recording. An answer with chips only and no verdict is still an answer (the reasons
are counted). **Interface sounds: library or pack.** A host with `"kind": "uisfx"` puts one cue (`press`, `select`,
`success`) in all 12 uisfx packs next to two loved library sounds on one picture. taste.json gets `uisfx` ({cue:
{pack: verdict}}; "synthetic" without a verdict counts against the pack) and `ui_source` ({cue: "library" |
"uisfx"}, when the means differ by 0.5 or more). `from_cues.py` then takes a library sound for that cue (an explicit
`--ui uisfx` still forces the pack), and when it takes a pack, the best by taste (`taste_pack`; a tie keeps the
default); `notification` takes the verdict of `success` until it is tested separately. In the author's first test
(2026-10-15) the library won `press` and `success` (clicks 2 of 2 "love" against 1 of 12 packs, "synthetic" on 11 of
15), while for `select` the packs held (9 of 14 "love"). **Taste is not predicted from measured features or
embeddings** (checked on the answers: within a role the correlation is 0.1–0.2), so the lists are explicit, and sounds
nobody has heard yet are judged by a person, not a model. Until the person has answered, there is no taste: do not
make it up from file names.
**Tuning by ear and choosing a sound for a moment** (rounds 5 and 6, `adjust_test.py`, `moment_test.py`): two tests of
another kind, on a piece of a real film with its music and voice. `adjust_test.py` gives the person a level slider for
the new layer and accent variants, blind, with marks along the way ("loud", "harsh", "extra", "missing").
`moment_test.py` puts ONE sound from the candidates on a moment of the film, blind and at one loudness (the film's
current sound, the best by taste, ones far from them, ones named by hand, silence): the person says which sound
belongs to the moment. `listen_page.py` builds the pages (kinds `adjust` and `moment`); details at the top of each
script; they are not in the selftest (run by hand).
**The masking model** (`mix.py --masking`, needs the venv: `listen.py install --yes`; or `maskmodel.py RESOLVED CLIPS`
after `--export-clips`): each cue is a target, everything else at that moment (other cues, the bed, the native music
and voice) is a masker, over 24 Bark critical bands, with masking spreading to neighbouring bands, forward masking and
the absolute threshold of hearing; a sound is heard where its power over 192 ms stands above the threshold. It prints
how many sounds are clear (10 dB or more above the threshold), fine (3–10), borderline (0–3), masked; **how many dB of
headroom the bed takes from the sounds** and which sounds would be heard without it; the five least audible, with the
band and what covers them (bed / other cues / native sound). Masked sounds go on the listen list with the question "is
this heard at all". Layers, texture and background (ambience, vehicle) are not judged: they are meant to sit under the
rest. **This is a textbook model of tones and noise applied to transients:** it puts the places in order, the ear
checks the first ones; `--offset-db` tunes it to your verdicts from the page.
**A model that describes sound in words** (`hear.py`, optional, about 3.1 GB: `hear.py install --yes`):
MiDashengLM-0.6B on the CPU, offline, revision and code checked. `hear.py bench` on sounds with a known answer showed
that **it is no ear for this skill's questions**: "is there a hum under the sounds" gets "yes" to everything (6 of 12 =
chance), "how many clicks" gets "1" (0 of 6), "which is louder" gets "the first" (3 of 6); what the sound is
(category): 12 of 27, good for hits, glass and typing, bad for whooshes, paper and ambience. So it is NOT built into the
critique: what it cannot do is measured (the critique, the masking model); `hear.py describe FILE [--span T0 T1]
[--ask ...]` stays a rough second opinion on WHAT the sound is.
