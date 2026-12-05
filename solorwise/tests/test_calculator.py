"""
Unit tests for calculator.py

Run with:   uv run pytest
"""

import sys
from pathlib import Path

import pytest

# Let the tests find calculator.py in the folder above.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from calculator import (  # noqa: E402
    calculate_savings,
    cumulative_savings,
    format_payback,
    validate_inputs,
)


# --- Normal values ---------------------------------------------------------
def test_default_values():
    r = calculate_savings(200, 12000, 50)
    assert r.monthly_savings == 100
    assert r.new_monthly_bill == 100
    assert r.annual_savings == 1200
    assert r.payback_years == 10


def test_other_normal_values():
    r = calculate_savings(350, 21000, 40)
    assert r.monthly_savings == pytest.approx(140)
    assert r.new_monthly_bill == pytest.approx(210)
    assert r.annual_savings == pytest.approx(1680)
    assert r.payback_years == pytest.approx(12.5)


def test_full_reduction_makes_bill_zero():
    r = calculate_savings(200, 12000, 100)
    assert r.new_monthly_bill == 0
    assert r.monthly_savings == 200


# --- Zero savings ----------------------------------------------------------
def test_zero_reduction_gives_no_payback():
    r = calculate_savings(200, 12000, 0)
    assert r.monthly_savings == 0
    assert r.annual_savings == 0
    assert r.payback_years is None


def test_zero_bill_gives_no_payback():
    r = calculate_savings(0, 12000, 50)
    assert r.annual_savings == 0
    assert r.payback_years is None


# --- Zero cost -------------------------------------------------------------
def test_zero_cost_gives_zero_payback():
    r = calculate_savings(200, 0, 50)
    assert r.payback_years == 0


# --- Invalid inputs --------------------------------------------------------
@pytest.mark.parametrize(
    "bill, cost, pct",
    [
        (-1, 12000, 50),       # negative bill
        (200, -500, 50),       # negative cost
        (200, 12000, -10),     # negative percentage
        (200, 12000, 150),     # percentage above 100
        (1_000_000, 12000, 50),  # unreasonably large bill
    ],
)
def test_invalid_inputs_raise_error(bill, cost, pct):
    assert validate_inputs(bill, cost, pct) != []
    with pytest.raises(ValueError):
        calculate_savings(bill, cost, pct)


def test_valid_inputs_have_no_errors():
    assert validate_inputs(200, 12000, 50) == []


# --- Cumulative savings ----------------------------------------------------
def test_cumulative_savings():
    assert cumulative_savings(1200, 3) == [0, 1200, 2400, 3600]
    assert len(cumulative_savings(1200)) == 21  # year 0 to year 20


def test_cumulative_negative_years():
    with pytest.raises(ValueError):
        cumulative_savings(1200, -1)


# --- Text formatting -------------------------------------------------------
def test_format_payback():
    assert format_payback(None) == "Not applicable (no savings)"
    assert format_payback(10) == "10.0 years"
    assert format_payback(0).startswith("0 years")
