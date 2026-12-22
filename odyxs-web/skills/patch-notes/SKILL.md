---
name: patch-notes
description: >
  Turns git diffs and commit history into user-facing release notes in French
  and English, grouped New, Improved, Fixed. Use when releasing, writing a
  changelog or updating an Updates / patch notes dialog.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Patch notes

## Workflow
1. Find the existing notes (dialog markup, CHANGELOG) and copy their format and version scheme.
2. Read `git log <last release>..HEAD` and the diff. Verify each claim in the diff, not only in the commit message.
3. Write; show the draft; insert only on request.

## Rules
- [ ] **MUST** Groups **New**, **Improved**, **Fixed**, unless the existing format differs: then keep it.
- [ ] **MUST** Plain user language: no file names, variables, hashes or internal tools.
- [ ] **MUST** Only shipped, visible changes. Skip refactors and tests. Describe security fixes without exploit detail.
- [ ] **MUST** English and French, same items (`i18n-fr-en`).
- [ ] **MUST** Version: follow the scheme (for example x.y for a big update, x.y.z for a patch). Do not invent a number: propose it and say why.
- [ ] **NEVER** Trigger a push notification or publish.
