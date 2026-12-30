# The first hire: person, contractor or agent

General information, not employment, tax or legal advice. The rules differ by country and by state. An accountant or
an employment lawyer checks your case before anybody signs.

## 1. Is there a job? (before any advert)

Write down for two weeks what you did, in half hours. Then mark each line:

| Mark | Meaning | Goes to |
|---|---|---|
| same | the same steps each time and you can check the result in a minute | an agent or a script |
| judge | needs judgement, or somebody has to answer for it | a person |
| once | a project with an end | a contractor |
| you | customers buy because it is you | nobody yet |

Rules of thumb, not studies:

- Under 10 hours a week of one mark: no job yet. Pay by the task.
- 10 to 25 hours: a contractor or part-time.
- Over 25 hours, the same work for three months already: a person.
- "I am tired" is not a job. Neither is "sales": if you have not sold it yourself, you cannot brief or judge anybody.

## 2. What it costs

```bash
python3 -I scripts/hire_cost.py --hours 20 --cash 60000 --burn 4000 --salary 42000 --rate 38 --country us --agent-month 150 --agent-share 0.6
```

What the script adds to the salary:

| Country | On top of the salary | Source, read 31 Dec 2026 |
|---|---|---|
| US | social security 6.2% up to 192,300 and Medicare 1.45% (2027) | [IRS topic 751](https://www.irs.gov/taxtopics/tc751) |
| US | federal unemployment 6.0% of the first 7,000, 0.6% after the full state credit | [IRS topic 759](https://www.irs.gov/taxtopics/tc759) |
| UK | National Insurance 15% above 5,000 a year. Employment Allowance up to 10,500 (2026 to 2027) | [GOV.UK employer rates](https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027) |
| UK | pension 3% of pay between 6,240 and 50,270 for enrolled staff | [GOV.UK workplace pensions](https://www.gov.uk/workplace-pensions/what-you-your-employer-and-the-government-pay) |

Not in the sum: state unemployment tax, insurance, sick pay, equipment and the cost of ending it. Anywhere else, ask an
accountant for the employer's share in percent and use `--on-cost`.

## 3. Contractor or employee is not your choice

What you call it does not decide. How you work together does.

| Looks like an employee | Looks like a contractor |
|---|---|
| you set the hours and how it is done | they quote for a result and decide how |
| your tools, your laptop, only you as a customer | own tools, other customers |
| no end date, paid each month | invoice for finished work |

The US tax office looks at three things: behaviour, money and the type of relationship
([IRS](https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee)).
In the UK a wrong status can mean unpaid tax and penalties
([GOV.UK](https://www.gov.uk/employment-status/selfemployed-contractor)). Both read 31 Dec 2026. If two lines on the
left are true, ask before you sign.

## 4. The advert

```text
DRAFT
<Role>, <hours> a week, <place or remote>, <pay from> to <pay to>

You take over: <the three lines from the log, with hours each>.
In the first month you will have finished: <one real result>.
Honest picture: <people>, <customers or "none yet">, cash for <n> months, no <perk they may expect>.
How we choose: a 20-minute call, one paid task of 90 minutes (<amount>), two reference calls. An answer to everybody within a week.
To apply: send one thing you made that is like this and two lines on what you would do better today.
```

Put the pay in. Leave out "rockstar", "family" and a list of twelve tools.

## 5. Choose with one paid task

Same task, same time, same key for everybody: `work-samples.md`. Score alone, then compare. Talk last, or the talk
decides.

## 6. Two reference calls

People who give references like the candidate. Ask for facts, not for praise:

1. "What did you hand over to them completely? What came back to you?"
2. "Tell me about a week when something went wrong. What did they do on that day?"
3. "What did you have to say more than once?"
4. "For which job would you call them first? For which one somebody else?"
5. "How much of your time did they need in month one and in month three?"

Listen for the pause at 4. A short answer to 1 means nothing was ever handed over.

## 7. Day 30: go on, change or stop

Agree on this on day one, in writing. The rules for ending work depend on the contract and the country.

| Question | Go on | Change | Stop |
|---|---|---|---|
| Finished work without you | the result named in the advert exists | exists after your rework | does not exist |
| Your hours for them | falling each week | the same as week one | more than the work saves |
| The same mistake | once | twice | three times, after you wrote it down |
| When they were stuck | asked the same day with a guess | asked late | you found out |

Two or more in the last column: end it in week five, not in month five. Two in the middle: one written change, look
again in two weeks.
