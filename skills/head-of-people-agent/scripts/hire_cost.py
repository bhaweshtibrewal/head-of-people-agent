#!/usr/bin/env python3
"""Employee, contractor or AI agent for one job: a year's cost, a useful hour's cost and the month your cash ends.

Usage:
    python3 -I hire_cost.py --hours 20 --cash 60000 --burn 4000 --salary 42000 --rate 38 --country us
                            [--agent-month 150 --agent-share 0.6] [--on-cost 0.2] [--weeks 46] [--full-time 40]

  --hours        hours a week of this work, from two weeks of your own log
  --cash --burn  money in the bank and what you lose in a month today (0 if you make money)
  --salary       pay for a full-time year. Less hours are paid in proportion
  --rate         what a contractor asks for an hour
  --country      us or uk adds the employer's taxes named below. For anywhere else give --on-cost, for example 0.2
  --agent-month  tools and tokens for an AI agent in a month, --agent-share the part of the hours it can really do

us  social security 6.2% up to 192,300 and Medicare 1.45% (2027), federal unemployment 0.6% of the first 7,000 after the
    full state credit. State unemployment tax and insurance come on top and are not in the sum
uk  National Insurance 15% above 5,000 a year and pension 3% between 6,240 and 50,270 (2026 to 2027). The Employment
    Allowance can take the first part away and is not in the sum
Sources are in references/first-hire.md. General information, not tax or legal advice: an accountant checks it before
you sign. No network, nothing is written. Exit code 0 when it ran, 2 when a number is missing or makes no sense.
"""
import argparse
import re
import sys

TOOL = "hire_cost"
# Weeks at half speed, then the hours a week you spend on them. Assumptions: change them with --ramp and --lead.
RAMP = {"employee": 8, "contractor": 2, "agent": 2}
LEAD = {"employee": 4, "contractor": 2, "agent": 3}


def fail(message):
    print(f"{TOOL}: {message}", file=sys.stderr)
    raise SystemExit(2)


def number(value):
    """42000, 42,000, 1,234.50 or 42k."""
    text = value.strip().lower().replace(" ", "").lstrip("$\u00a3\u20ac")
    m = re.fullmatch(r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(k?)", text)
    if not m:
        raise argparse.ArgumentTypeError(f"{value!r} is not a number like 42000 or 1,234.50")
    return float(m[1].replace(",", "")) * (1000 if m[2] else 1)


def share(value):
    found = number(value.rstrip("%"))
    found = found / 100 if value.strip().endswith("%") else found
    if not 0 <= found <= 1:
        raise argparse.ArgumentTypeError(f"{value!r} is not a share like 0.2 or 20%")
    return found


def employer_cost(pay, country, on_cost):
    """What the employer pays on top of the salary in a year."""
    if on_cost is not None:
        return pay * on_cost
    if country == "us":
        return min(pay, 192300) * 0.062 + pay * 0.0145 + min(pay, 7000) * 0.006
    return max(0, pay - 5000) * 0.15 + max(0, min(pay, 50270) - 6240) * 0.03


def months(cash, burn):
    return None if burn <= 0 else cash / burn


def show(value):
    return "does not end" if value is None else f"{value:.1f} months"


def options(args):
    """One dict for each option that has its numbers: name, year, useful hours, hours of the job left to you."""
    found = []
    if args.salary:
        pay = args.salary * min(1, args.hours / args.full_time)
        year = pay + employer_cost(pay, args.country, args.on_cost)
        useful = args.hours * max(0, args.weeks - RAMP["employee"] / 2)
        found.append(dict(name="employee", year=year, useful=useful, left=0))
    if args.rate:
        useful = args.hours * max(0, args.weeks - RAMP["contractor"] / 2)
        found.append(dict(name="contractor", year=args.rate * args.hours * args.weeks, useful=useful, left=0))
    if args.agent_month is not None:
        doing = args.hours * args.agent_share
        found.append(dict(name="agent", year=args.agent_month * 12, useful=doing * (52 - RAMP["agent"] / 2), left=args.hours - doing))
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hours", type=number, required=True)
    ap.add_argument("--cash", type=number, required=True)
    ap.add_argument("--burn", type=number, required=True)
    ap.add_argument("--salary", type=number)
    ap.add_argument("--rate", type=number)
    ap.add_argument("--country", choices=("us", "uk"))
    ap.add_argument("--on-cost", type=share)
    ap.add_argument("--agent-month", type=number)
    ap.add_argument("--agent-share", type=share, default=0.5)
    ap.add_argument("--weeks", type=number, default=46, help="weeks a person works in a year (default 46, an assumption)")
    ap.add_argument("--full-time", type=number, default=40, help="hours of a full-time week (default 40)")
    ap.add_argument("--ramp", type=number, help="weeks at half speed for an employee (default 8, an assumption)")
    ap.add_argument("--lead", type=number, help="hours a week you spend on an employee (default 4, an assumption)")
    args = ap.parse_args(argv)
    if not 0 < args.hours <= 80 or not 0 < args.weeks <= 52 or not 0 < args.full_time <= 80:
        fail("--hours and --full-time must be above 0 and at most 80, --weeks at most 52")
    if args.salary and not args.country and args.on_cost is None:
        fail("a salary needs --country us or uk, or --on-cost with the employer's share where you are, for example 0.2")
    ramp, lead = dict(RAMP), dict(LEAD)
    if args.ramp is not None:
        ramp["employee"] = args.ramp
        RAMP.update(ramp)
    if args.lead is not None:
        lead["employee"] = args.lead
    found = options(args)
    if not found:
        fail("nothing to compare. Give at least one of --salary, --rate or --agent-month")
    now = months(args.cash, args.burn)
    print(f"The job: {args.hours:g} hours a week. Today your cash {'lasts ' + show(now) if now is not None else 'does not end'}")
    for o in found:
        after = months(args.cash, args.burn + o["year"] / 12)
        hour = f"{o['year'] / o['useful']:,.0f}" if o["useful"] else "no useful hour"
        rest = f", and {o['left']:g} hours a week stay with you" if o["left"] else ""
        print(f"{o['name'].upper():<11} {o['year']:>9,.0f} a year, {hour} for a useful hour, cash lasts {show(after)}. "
              f"Takes {lead[o['name']]:g} hours a week from you{rest}")
        o["after"] = after
    if args.salary and args.rate:
        full = args.salary + employer_cost(args.salary, args.country, args.on_cost)
        # Hours at which a full-time person and hourly help cost the same for a useful hour, slow first weeks included
        by_hour = args.rate * args.weeks / max(1, args.weeks - RAMP["contractor"] / 2)
        even = full / max(1, args.weeks - RAMP["employee"] / 2) / by_hour
        word = "below that: by the hour is cheaper" if args.hours < even else "above that: a full-time person is cheaper"
        print(f"EVEN AT     {even:.0f} hours a week a contractor costs as much as a full-time person. You are {word}")
    for o in found:
        if o["after"] is not None and o["after"] < 6:
            print(f"TOO SHORT   {o['name']}: under 6 months of cash (a rule of thumb). One late customer and you let somebody go")
        gain = args.hours - o["left"] - lead[o["name"]]
        if gain < args.hours * 0.25:
            print(f"NO RELIEF   {o['name']}: after the time it takes from you, you win {gain:g} hours a week. Too few to start")
    need = min(found, key=lambda o: o["year"] / o["useful"] if o["useful"] else float("inf"))
    print(f"CHEAPEST    {need['name']} for a useful hour. To keep the cash you have now it must bring or save {need['year'] / 12:,.0f} a month")
    return 0


if __name__ == "__main__":
    sys.exit(main())
