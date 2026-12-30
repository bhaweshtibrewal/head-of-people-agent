# Worked example: weekly ownership check at Company A

Invented company, invented numbers. It shows the full run from inputs to the decision item.

## Inputs

Company A runs 8 AI roles and 1 human lead. The roster and the work areas list show 9 areas:

| Area | Claimed by | Count |
|---|---|---|
| docs/ | technical writer role, support role | 2 |
| release notes | technical writer role | 1 |
| test reports/ | QA role, release role | 2 |
| support follow-ups (routine) | none | 0 |
| research briefs/ | research role | 1 |
| weekly metrics dashboard | analyst role | 1 |
| task board | dispatcher role | 1 |
| brand assets/ | design role | 1 |
| incident log | release role | 1 |

The validator also flags one difference: the roster lists the research role on a small model, but its file names a
larger one.

## Findings

1. **Gap:** support follow-ups. 11 follow-ups were missed in the last 30 days (from the support log).
2. **Overlap:** docs/. The writer's mission names documentation. The support role only adds help answers.
3. **Overlap:** test reports/. The QA mission names test evidence. The release role only reads it.
4. **Drift:** research role model. The file changed 3 weeks ago after a quality review. The file is right.

## Report

```text
Ownership check, week of 2026-03-09

Gaps
  support follow-ups | support role | it already handles first replies; 11 misses in 30 days

Overlaps
  docs/ | claimed by technical writer role, support role | owner: technical writer, consulted: support | mission names docs
  test reports/ | claimed by QA role, release role | owner: QA, consulted: release | release only reads it

Drift
  research role | roster says small model, file says larger model | file is right (review on 2026-02-16) | roster owner

Decisions needed (role changes only)
  1. Add "Runs support follow-ups daily" to the support role charter. Cost of doing nothing: about 11 misses a month.
```

## Decision item for the named human

One decision bundles the change: the support role charter gains the follow-up routine, the writer and QA charters
gain "Owns" lines, the support and release charters gain "Consulted on" lines. The talent operations agent writes the
edits and attaches the validator output. The roster fix for the research role is not a role change, so it goes to
the roster owner as a note.

## Two weeks later

The support role's new KPI ("share of follow-ups sent within one working day") reads 94 percent. One follow-up
was missed in these two weeks, against 11 in the 30 days before. Keep.
