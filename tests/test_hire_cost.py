"""Tests for hire_cost.py: the sums and the hard inputs. Standard library only."""
import contextlib
import importlib.util
import io
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/head-of-people-agent"
SPEC = importlib.util.spec_from_file_location("hire_cost", SKILL / "scripts/hire_cost.py")
hire = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hire)
BASE = ["--hours", "20", "--cash", "60,000", "--burn", "4000"]


def run(*args):
    out, err, code = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = hire.main(list(args))
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


def test_worked_example_is_a_real_run():
    code, out, _ = run(*BASE, "--salary", "42000", "--rate", "38", "--country", "us", "--agent-month", "150", "--agent-share", "0.6")
    assert code == 0
    text = (SKILL / "references/worked-example.md").read_text(encoding="utf-8")
    for line in out.strip().splitlines():
        assert line in text, line


def test_employer_cost_by_hand():
    assert round(hire.employer_cost(21000, "us", None), 2) == round(21000 * 0.0765 + 42, 2)
    assert round(hire.employer_cost(200000, "us", None), 2) == round(192300 * 0.062 + 200000 * 0.0145 + 42, 2)
    assert round(hire.employer_cost(30000, "uk", None), 2) == round(25000 * 0.15 + 23760 * 0.03, 2)
    assert hire.employer_cost(4000, "uk", None) == 0 and hire.employer_cost(1000, None, 0.2) == 200


def test_nothing_given_and_nothing_to_compare():
    assert run()[0] == 2
    code, _, err = run(*BASE)
    assert code == 2 and "nothing to compare" in err


def test_salary_without_a_country_stops():
    code, _, err = run(*BASE, "--salary", "42000")
    assert code == 2 and "--on-cost" in err


def test_number_styles():
    assert [hire.number(x) for x in ("42000", "1,234.50", "42k", "$60,000")] == [42000, 1234.5, 42000, 60000]
    assert hire.share("20%") == 0.2 and hire.share("0.2") == 0.2
    for wrong in (("--rate", "about 40"), ("--rate", "2026-12-31"), ("--rate", "-5"), ("--on-cost", "20")):
        assert run(*BASE, *wrong)[0] == 2, wrong


def test_one_option_and_no_burn():
    code, out, _ = run("--hours", "10", "--cash", "10000", "--burn", "0", "--rate", "50")
    assert code == 0 and "does not end" in out and "23,000 a year" in out and "TOO SHORT   contractor" in out


def test_no_relief_when_it_costs_you_the_hours():
    out = run("--hours", "4", "--cash", "90000", "--burn", "0", "--salary", "40000", "--on-cost", "0.2")[1]
    assert "NO RELIEF   employee" in out


def test_no_useful_hours_does_not_crash():
    code, out, _ = run(*BASE, "--agent-month", "100", "--agent-share", "0")
    assert code == 0 and "no useful hour" in out
