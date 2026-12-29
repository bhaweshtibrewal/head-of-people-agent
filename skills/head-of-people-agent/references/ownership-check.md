# Weekly ownership check

## Inputs

- The list of top-level work areas: folders, shared documents, dashboards, recurring routines.
- The roster, with the areas each role claims.
- The validation output for the role files (settings drift warnings).

## Steps

1. Build a table: area, claimed by, count.
2. Count 0 is a **gap**. Count 2 or more is an **overlap**.
3. Compare each role's model and tools in the roster with its file. A difference is **drift**.

## Report

```text
Ownership check, week of <date>

Gaps
  <area> | proposed owner or "archive, no owner needed" | why

Overlaps
  <area> | claimed by <role A>, <role B> | proposed owner, consulted role | why

Drift
  <role> | roster says <x>, file says <y> | which is right | fix owner

Decisions needed (role changes only)
  <one line each>
```

## Tips

- Old record folders often show as gaps. Marking them "archive" is a valid fix.
- When two roles overlap, the one whose mission names the work usually owns it. The other is consulted.
