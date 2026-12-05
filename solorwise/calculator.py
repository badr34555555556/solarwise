"""
calculator.py - The maths behind the SolarWise savings calculator.

This file has NO Streamlit code. It only does calculations.
Keeping the maths separate makes it easy to test (see tests/test_calculator.py).

IMPORTANT: These are simple, scenario-based educational estimates.
They are NOT real predictions of solar output, tariffs or guaranteed savings.
"""

from dataclasses import dataclass

# Upper limits used only to catch typing mistakes (for example an extra zero).
# They are not real-world limits on bills or system prices.
MAX_MONTHLY_BILL = 100_000.0       # RM
MAX_INSTALLATION_COST = 5_000_000.0  # RM

# Number of years shown in the cumulative savings chart.
DEFAULT_YEARS = 20


@dataclass
class SolarResult:
    """A simple box that holds all the calculator outputs together."""

    monthly_bill: float
    installation_cost: float
    reduction_percentage: float
    monthly_savings: float
    new_monthly_bill: float
    annual_savings: float
    payback_years: float | None  # None means "not applicable" (no savings)


def validate_inputs(monthly_bill: float, installation_cost: float,
                    reduction_percentage: float) -> list[str]:
    """
    Check the inputs and return a list of problems.
    An empty list means everything is fine.
    """
    errors = []

    if monthly_bill < 0:
        errors.append("Monthly electricity bill cannot be negative.")
    elif monthly_bill > MAX_MONTHLY_BILL:
        errors.append(
            f"Monthly bill above RM{MAX_MONTHLY_BILL:,.0f} looks unusual. "
            "Please check the number."
        )

    if installation_cost < 0:
        errors.append("Installation cost cannot be negative.")
    elif installation_cost > MAX_INSTALLATION_COST:
        errors.append(
            f"Installation cost above RM{MAX_INSTALLATION_COST:,.0f} looks unusual. "
            "Please check the number."
        )

    if not 0 <= reduction_percentage <= 100:
        errors.append("Bill reduction percentage must be between 0 and 100.")

    return errors


def calculate_savings(monthly_bill: float, installation_cost: float,
                      reduction_percentage: float) -> SolarResult:
    """
    Run the four simple formulas.

    Raises ValueError if the inputs are invalid (negative, out of range).
    """
    errors = validate_inputs(monthly_bill, installation_cost, reduction_percentage)
    if errors:
        raise ValueError(" ".join(errors))

    # 1. How much money is saved each month
    monthly_savings = monthly_bill * reduction_percentage / 100

    # 2. What the new bill will be
    new_monthly_bill = monthly_bill - monthly_savings

    # 3. Savings over one year (12 months)
    annual_savings = monthly_savings * 12

    # 4. Simple payback: how many years of savings pay back the cost.
    #    If there are no savings, payback is "not applicable" (None).
    if annual_savings > 0:
        payback_years = installation_cost / annual_savings
    else:
        payback_years = None

    return SolarResult(
        monthly_bill=monthly_bill,
        installation_cost=installation_cost,
        reduction_percentage=reduction_percentage,
        monthly_savings=monthly_savings,
        new_monthly_bill=new_monthly_bill,
        annual_savings=annual_savings,
        payback_years=payback_years,
    )


def cumulative_savings(annual_savings: float, years: int = DEFAULT_YEARS) -> list[float]:
    """
    Total savings at the end of each year: year 0, year 1, ... year N.

    Example: annual_savings = 1200, years = 3  ->  [0, 1200, 2400, 3600]

    Note: this assumes savings stay the same every year. In real life,
    tariffs change and solar panels slowly produce less (degradation).
    """
    if years < 0:
        raise ValueError("Years cannot be negative.")
    return [annual_savings * year for year in range(years + 1)]


def format_payback(payback_years: float | None) -> str:
    """Turn the payback number into friendly text for the website."""
    if payback_years is None:
        return "Not applicable (no savings)"
    if payback_years == 0:
        return "0 years (no upfront cost entered)"
    return f"{payback_years:.1f} years"
