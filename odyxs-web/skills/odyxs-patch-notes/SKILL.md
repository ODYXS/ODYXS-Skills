---
name: odyxs-patch-notes
description: >
  Writes release notes from git history and diffs in the project's own format: the Revision Hub
  odyxs-patch-notes tree in English and French, or the ODYXS "What's new" page (/updates). Big updates
  x.y or N.0 and small patches x.y.z or N.x. Use when releasing, writing a changelog, updating
  patch notes or the Updates page, and for "patch notes", "notes de version", "mise à jour",
  "Updates", "What's new".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Patch notes

Boundaries: Revision Hub French lines follow `odyxs-i18n-fr-en`.

## Which project
| Revision Hub | Financial Hub (`ODYXS/ODYXS`) |
|---|---|
| Patch-notes card, English and French | `/updates` page, English only |

Everything below up to the last section is Revision Hub; the Financial Hub has its own section at the end (the version-proposal and plain-language rules apply to both).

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

The full width matrix belongs to `odyxs-viewport-qa`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Financial Hub (`ODYXS/ODYXS`)
- Data: `src/features/updates/updatesData.ts`, `RELEASES: Release[]`, newest first. A `Release` has `version` (N.0), `date`, `title`, `notes[]` (2 to 4) and `patches[]` of `{ version: N.x, date, text }`, also newest first.
- Page `src/features/updates/UpdatesPage.tsx`, styles `src/theme/updates.css`, test `tests/updates.test.ts`.
- [ ] **MUST** English only. Plain language: no file names, hashes or provider details. Only shipped, visible changes.
- [ ] **MUST** There are no version tags: propose the version to the author, never choose it silently. Latest at the time of writing: 6.0 (28 Dec 2026); read the data file for the current one.
- [ ] **MUST** A date is a day with commits. The test keeps a `COMMIT_DAYS` list: add a new day there. No em dashes in the data.
- Check: `npm run check`, open `/updates` at 390 and 1440, Day and Night; the major card header (version, tag, date) stays on one line on phone.
