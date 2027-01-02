> Guide of `ODYXS-Testing`. This file is not a skill and does not trigger on its own.
>
> **Open when** the task is to run tests, write or update a test, prove a behavior change, or report a test result.
>
> **Skip when** the only job is a visual page check, a Playwright suite design, or a review you were not asked to run.
>
> **Also open** `code/debugging/GUIDE.md` when a test is failing; `code/refactor/GUIDE.md` when the change is a behavior-preserving refactor.


# Testing

## Find the runner first
- [ ] Read the project CLAUDE.md "Commands". Then `package.json` scripts, then `tests/`.
- [ ] No documented runner and no tests: say so, do a manual check (open the page, widths 360, 390, 1280) and report it as a manual check, not a test.
- [ ] Never claim "tests pass" without running them in this turn.

The full width matrix belongs to `ODYXS-Testing`: run it before calling UI work done. The widths named here are the minimum for a tiny copy change.

## Which project
| | Revision Hub | Financial Hub (`ODYXS/ODYXS`) |
|---|---|---|
| Check before "done" | `python build_site.py`, then `python tests/run_all.py` | `npm run check` (typecheck, Vitest, build; prints `ALL GREEN`) |
| One suite | `python tests/run_all.py <word>` | `npx vitest run tests/<name>.test.ts` |
| Tests | `tests/*_test.py`, `tests/*_test.js` | `tests/*.test.ts`, `tests/*.test.tsx` (Vitest) |

The sections on running, placing and writing tests below, and the French-line rule, are Revision Hub. In the Financial Hub, copy the style of the neighbouring Vitest file.

## revision-hub-source: how to run
Build first, always, since tests run against `website/revision-hub/`.
```
python build_site.py                   # build
python tests/run_all.py                # everything, about 7 min, prints ALL GREEN
python tests/run_all.py macro french   # only suites whose name contains a word
python tests/run_all.py -j1            # one suite at a time (RH_JOBS=n for n side by side)
node tests/bs_adapt_test.js            # one node suite
node tests/fullcase_data_test.js       # after editing cases: must print ALL OK
```
- [ ] While iterating run the filtered suite. Before "done" run the full `run_all.py`.
- [ ] Needs `npm install`, `pip install playwright`, `python -m playwright install chromium` once.
- [ ] Dev server: `node dev/devserver.mjs` on port 8766. Suites start their own servers.

## Where tests live
- [ ] `tests/*_test.py`: Playwright async browser suites (UI flows, phone widths, French).
- [ ] `tests/*_test.js`: node suites for pure logic (adaptive score, question banks, case data).
- [ ] New suites must be added to the `SUITES` or `NODE_SUITES` list in `tests/run_all.py`.

## How to write one
- [ ] Docstring or header comment first: what the suite proves, in one or two lines, plus the run command.
- [ ] Use the local helper: `ok(cond, message)` printing `PASS`/`FAIL`. Node: a `pass`/`bad` counter and `ok`.
- [ ] Messages say what was expected and the value seen: `ok(tabs == [...], f'five tabs {tabs}')`.
- [ ] Browser suites read `BASE = os.environ.get('BASE', 'http://localhost:8766/')`, collect `pageerror`, check 1280 and the phone widths 360 and 390.
- [ ] Assert on values (`data-o`, `select.value`), never on translated text.
- [ ] Deterministic data: pass a seed (`ADAPT.start('exam', 42)`), no timing guesses without a wait.
- [ ] Screenshots go to `tests/shots/` (ignored by git).

<!-- Next four items adapted from obra/superpowers by Jesse Vincent, MIT: see NOTICE.md -->
- [ ] Write expected values as hand-checked literals, never computed by the code under test.
- [ ] Assert on what the real code does, not on a mock being there. No test-only method in production code.
- [ ] A regression test counts once it has failed with the fix taken out and passed with it back.
- [ ] A subagent's "success" is a claim: read its diff and re-run the check.

## Minimum expectation (no coverage tool in the repo, so this is behavior-based)
- [ ] Bug fix: a failing check first, passing after. It stays as a regression check.
- [ ] New non-trivial logic (branch, loop, parser, scoring, money, security): at least one assertion.
- [ ] New user-visible tab or view: a smoke assertion that it opens with no page error.
- [ ] New English UI text: its French line exists (`node i18n/validate.cjs`, then `python tests/run_all.py`).
- [ ] Trivial edits (copy, CSS value, rename with no behavior change): existing suite green is enough.

## Reporting
- [ ] State the exact command run and its result line (`ALL GREEN`, or the failing `FAIL` lines).
- [ ] If tests were not run (too long, missing dependency), say so; never imply they passed.
