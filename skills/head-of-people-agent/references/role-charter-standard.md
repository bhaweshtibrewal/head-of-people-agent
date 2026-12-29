# Role charter standard

Every AI role has two files: an agent file and a playbook. Both meet this standard.

## Agent file

**Header (frontmatter):**

- `name`: the role id, lowercase with hyphens.
- `description`: plain sentences on when to use the role. Keep trigger examples in the body, not here, so all
  descriptions stay short when many load at once.
- `tools`: only what the role needs.
- `model`: stronger models for leads, writing, security, legal and money work. Smaller models only for routine work
  with a reviewer above it.

**Body sections, in this order:**

1. When to use (two or three example asks)
2. Title and place in the team (reports to, direct reports)
3. Mission (the outcome, not the activity)
4. Owns (folders, documents, routines)
5. Does not own (what neighbours own, by role)
6. Reads first
7. How it works (leads plan and review, members execute to a definition of done)
8. Outputs and where they go
9. Cadence
10. KPIs (measurable)
11. Needs a human's yes for
12. Hand-offs
13. Quality checks
14. Hard rules

## Playbook

- One numbered section per recurring job.
- Steps, a checklist and a template where it helps.
- Real, sourced examples. Never invented numbers or names.
- A "Done when" line that can be checked.

## Review questions

- Does every area it claims have only this role as owner?
- Can any line let it take a decision reserved for a human?
- Can each KPI be measured from data you already have?

## KPI examples by role type

Pick three. Each one must come from data the team already keeps: task logs, review notes, the issue tracker or the
cost report. Set a target and a review date.

| Role type | KPI 1 | KPI 2 | KPI 3 |
|---|---|---|---|
| Writer | Share of drafts accepted with one round of edits or fewer | Median hours from brief to first draft | Fact errors found after publish, per month |
| Reviewer | Share of reviews returned within one working day | Defects found later that the review should have caught | Share of findings with a file, line and fix |
| Engineer | Share of changes merged with tests passing on the first run | Changes rolled back within seven days | Median hours from task start to merge |
| Researcher | Share of claims with a source link | Briefs sent back for missing evidence | Median hours from question to answer |
| Dispatcher | Share of tasks with one named owner within one hour | Tasks found duplicated or dropped per week | Share of tasks closed with a written hand-back |

Weak KPIs to avoid: "quality is high", "is helpful", anything nobody records today.
