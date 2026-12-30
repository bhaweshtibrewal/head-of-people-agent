# Worked example: a founder who wants to hire for support

Invented company, invented numbers. Company A is one founder in the US, 60,000 in the bank, 4,000 a month more out than
in. She wants "a full-time support person". Her log of two weeks says something else:

| Work | Hours a week | Mark |
|---|---|---|
| the same twelve questions | 12 | same |
| angry or money questions | 5 | judge |
| calls with trial customers | 3 | you |

## The sum

`python3 -I scripts/hire_cost.py --hours 20 --cash 60000 --burn 4000 --salary 42000 --rate 38 --country us --agent-month 150 --agent-share 0.6`

```text
The job: 20 hours a week. Today your cash lasts 15.0 months
EMPLOYEE       22,648 a year, 27 for a useful hour, cash lasts 10.2 months. Takes 4 hours a week from you
CONTRACTOR     34,960 a year, 39 for a useful hour, cash lasts 8.7 months. Takes 2 hours a week from you
AGENT           1,800 a year, 3 for a useful hour, cash lasts 14.5 months. Takes 3 hours a week from you, and 8 hours a week stay with you
EVEN AT     28 hours a week a contractor costs as much as a full-time person. You are below that: by the hour is cheaper
CHEAPEST    agent for a useful hour. To keep the cash you have now it must bring or save 150 a month
```

The share of 0.6 is her log: 12 of the 20 hours are the same twelve questions.

## The decision

| Option | For | Against |
|---|---|---|
| employee, 20 hours | cheapest person by the hour | cash from 15 months to about 10, for work that is 60 percent repetition |
| contractor, 20 hours | ends when it has to | cash under 9 months |
| **agent first, then 5 hours of a contractor** | cash lasts about 12 months | she checks the answers herself for a month |

The third line in numbers: 150 a month and 5 hours at 38 for 46 weeks, 8,740 a year or 728 a month. Together 878 a
month. 60,000 / 4,878 = 12.3 months.

**What she wrote down on day one:** the agent drafts, it never sends. After 30 days, if fewer than 8 in 10 drafts go
out unchanged, it stops. If the contractor's hours pass 10 a week for two months, the question of a person comes back.

She used task 1 of `work-samples.md` for the contractor. Two of three people answered message D with "I have updated the
bank details". She did not have to interview them.
