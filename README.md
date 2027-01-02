<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Head of People Agent: Person, contractor or AI agent: see the cost and the month your cash ends before you hire. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Head of People: see what a hire really costs before you hire

AI agent org design: an AI agent skill for any AI assistant or agent.

<h3>Person, contractor or AI agent: see the cost and the month your cash ends before you hire.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/head-of-people-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of hire_cost.py with invented numbers: what an employee, a contractor and an agent cost and how long the cash lasts." width="100%"></picture></p>

</div>

**Head of People Agent** is a free, open-source AI agent skill. It starts from two weeks of real hours, compares the three options in money and time, then gives you the advert, a paid work sample with a marking key, reference questions and a day 30 check. With many AI agents it also finds the job nobody owns. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Two weeks of hours before the advert</h3>

<img align="right" src="assets/row-1.svg" alt="Two weeks of hours before the advert: quoted from the worked example" width="470">

You write down what the work is first. Often most of it is the same few questions.

<br clear="all">

<h3>A day 30 rule from day one</h3>

<img align="right" src="assets/row-2.svg" alt="A day 30 rule from day one: quoted from the worked example" width="470">

The choice comes with the number that ends it.

<br clear="all">

<h3>A paid task with a trap in it</h3>

<img align="right" src="assets/row-3.svg" alt="A paid task with a trap in it: quoted from the worked example" width="470">

Three tasks with a marking key. One message asks for new bank details, to see who checks first.

<br clear="all">

**What it won't do:** the files of an AI agent (use the [Talent Operations Agent](https://github.com/bhaweshtibrewal/talent-operations-agent)) or day-one plans for a new joiner (use the [Training Onboarding Designer Agent](https://github.com/bhaweshtibrewal/training-onboarding-designer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### The sum before the advert

A small script puts an employee, a contractor and an AI agent side by side: the cost of a year with US or UK employer
costs, the cost of a useful hour, how long your cash lasts after it and the hours it takes from you. The picture at the top is
a real run with invented numbers.

### A paid task with traps and a key

Three tasks of 90 minutes for support, content and a developer. Each has a trap that a careless reader falls into (one is
a message that changes the bank details). A key of 10 points marks everybody the same way.

1. **Is there a job?** Two weeks of hours, each line marked same, judge, once or you.
2. **The cost.** Employee, contractor and agent, with sources and dates for the employer's part.
3. **Contractor or employee.** The signs that decide, with the official pages. A professional checks your case.
4. **Choosing.** An advert with the pay in it, one paid task with a key and five questions for a reference.
5. **Day 30.** Go on, change or stop, agreed on day one.
6. **Many AI agents.** Gaps, overlaps, a new role, a retirement without losing work and the monthly review.

It drafts. A named human decides, contacts people and signs. Both worked examples are in `references/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-people-agent
cd head-of-people-agent
python3 -I skills/head-of-people-agent/scripts/hire_cost.py --hours 20 --cash 60000 --burn 4000 --salary 42000 --rate 38 --country us --agent-month 150 --agent-share 0.6
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/head-of-people-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only head-of-people-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/head-of-people-agent.md` (this role's answers). If they are missing it uses its
defaults, does the task and then offers to save your answers, showing every line first. Say "reconfigure" later to
change them. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/head-of-people-agent/SKILL.md` plus 10 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus `scripts/hire_cost.py`, Python with the standard library only. It uses no network, no background
   process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Drafts only. Never contact a candidate, offer anybody a position or name a real person in a shared file.
- No hire without two weeks of written hours. Being tired is not a job description.
- Every tax or legal number has its source and date. What you could not confirm says so.
- The same task, time and marking key for everybody. Never score a name, an age, an accent, a school or a gap in a CV.
- A work sample is paid and is never used in the business without an agreement.
- What a contractor is called does not decide what they are. Two signs of an employee: ask a professional first.
- Say plainly when the answer is "do not hire".

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "I need help. Should I hire, take a contractor or build an agent?"
- "What does a first employee really cost me?"
- "Draft a job description for our first human engineer."
- "Give me a work sample for a support person and how to mark it."
- "I have two reference calls. What do I ask?"
- "It is day 30. Does this person stay?"
- "Two agents both claim the docs folder. Who owns it?" or "Retire the old research agent without losing its work."

## Example prompts

```text
I think I need a support person. Here is my week, my cash and what I lose each month. What should I do?
Run the weekly ownership check across our agents folder and roster.
Our QA agent and our release agent both claim the test reports folder. Propose who owns it.
Draft the case and charter for a new customer onboarding agent, with three measurable KPIs.
Merge the summary agent into the research agent. Fill the handover table first.
Draft an interview scorecard for our first human engineer.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Head of People Agent is one folder in the open Agent Skills format (`skills/head-of-people-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/head-of-people-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install head-of-people-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/head-of-people-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only head-of-people-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-people-agent
mkdir -p ~/.agents/skills && cp -R head-of-people-agent/skills/head-of-people-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Head of People Agent?

Head of People Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It compares an employee, a contractor and an AI agent in money and time, then gives you the advert, a paid work sample with a marking key and a day 30 check. It drafts and a human decides.

### Does Head of People Agent work with my AI assistant?

Yes. Head of People Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Head of People Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Head of People Agent installed?

Run `npx skills add bhaweshtibrewal/head-of-people-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Head of People Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install head-of-people-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/head-of-people-agent
/plugin install head-of-people-agent@head-of-people-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/head-of-people-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/head-of-people-agent
cp -R head-of-people-agent/skills/head-of-people-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/head-of-people-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/head-of-people-agent/SKILL.md          the workflow (Agent Skills format)
skills/head-of-people-agent/scripts/hire_cost.py   employee, contractor or agent: cost and cash
tests/                            standard-library tests (python3 -I tests/run_all.py)
skills/head-of-people-agent/references/playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/head-of-people-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/head-of-people-agent/issues/new?template=agent-got-it-wrong.yml&agent=Head%20of%20People%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/head-of-people-agent/edit/main/skills/head-of-people-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Head of People Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
