---
name: patch-notes
description: >
  Writes Revision Hub release notes in English and French in the site's patch-notes tree: big
  updates x.y and small patches x.y.z, from git history and diffs. Use when releasing, writing a
  changelog, updating patch notes, and for "patch notes", "notes de version", "mise à jour",
  "Updates".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Patch notes

Boundaries: French lines follow `i18n-fr-en`.

## Where things live (Revision Hub)
- The card `#patchNotes` is in `hub_template.html` between `<!--PN-START-->` and `<!--PN-END-->`; view `#patches`; course pages show the same card in a dialog built from `patches.html`. Styles `.pn*` in `hub/hub.css`.
- Structure: each **big update** (x.y, `.pn.big`: version pill, "Big update" tag, title, bullets) is a box; its **small patches** (x.y.z, `.pn.small`: one short line) hang under it in `ol.pn-kids`, all inside one `li.pn-g`. A new big update is a new `li.pn-g`.
- Dates come from the `datetime` attribute, written by `hub.js`.
- French lines go in `i18n/fr/10_core.txt`.
- Latest known: 2.1 (23 Dec 2026, study tools: the dock and Say it All). Read the card for the current latest.

## Workflow
1. Read the current card and copy its markup exactly.
2. Read `git log` since the last noted release and the diff. Verify each claim in the diff, not only in commit messages.
3. Propose the version: x.y for a big update, x.y.z for a small patch. Never invent it silently.
4. Write the draft in EN and FR; insert only on request.

## Rules
- [ ] **MUST** Short, plain user language: no file names, variables, hashes, build or provider details.
- [ ] **MUST** Only shipped, visible changes. Skip refactors and tests. Describe security fixes without detail.
- [ ] **MUST** Same items in English and French, register "tu".
- [ ] **NEVER** Trigger a push notification, publish, commit or push.

## Check
`python build_site.py`, open `/#patches` and the Updates dialog on a course page, EN and FR, 390 and 1280, Night and Day; `python tests/run_all.py`.
