"""Simple profit calculator for a retail discount promotion."""
from dataclasses import dataclass, replace


@dataclass
class Inputs:
    price: float
    cost: float
    baseline_units: float
    discount: float
    fixed_cost: float = 0.0


# Beginner-friendly assumption: every 1% discount increases estimated sales by 4%.
SALES_LIFT_FACTOR = 4


def validate(data: Inputs) -> None:
    """Check that the entered values are valid."""
    if data.price <= 0:
        raise ValueError("Regular price must be greater than 0.")
    if data.cost < 0:
        raise ValueError("Unit cost cannot be negative.")
    if data.baseline_units <= 0:
        raise ValueError("Baseline units must be greater than 0.")
    if not 0 <= data.discount < 1:
        raise ValueError("Discount must be from 0% to less than 100%.")
    if data.fixed_cost < 0:
        raise ValueError("Fixed promotion cost cannot be negative.")


def simulate(data: Inputs) -> dict:
    """Calculate the estimated profit from one promotion."""
    validate(data)

    promo_price = data.price * (1 - data.discount)
    lift = data.discount * SALES_LIFT_FACTOR
    promo_units = data.baseline_units * (1 + lift)

    baseline_profit = (data.price - data.cost) * data.baseline_units
    promo_profit = (promo_price - data.cost) * promo_units
    net_profit = promo_profit - baseline_profit - data.fixed_cost

    promotion_cost = (data.price - promo_price) * promo_units + data.fixed_cost
    roi = (net_profit / promotion_cost * 100) if promotion_cost else None

    # Sales lift needed for the promotion to cover its discount and fixed cost.
    extra_profit_per_unit = promo_price - data.cost
    if extra_profit_per_unit <= 0:
        break_even_lift = None
    else:
        break_even_units = (baseline_profit + data.fixed_cost) / extra_profit_per_unit
        break_even_lift = (break_even_units / data.baseline_units - 1) * 100
        break_even_lift = max(0, break_even_lift)

    return {
        "promo_price": promo_price,
        "lift_pct": lift * 100,
        "promo_units": promo_units,
        "revenue_change": promo_price * promo_units - data.price * data.baseline_units,
        "baseline_profit": baseline_profit,
        "promo_profit": promo_profit,
        "fixed_cost": data.fixed_cost,
        "net_profit": net_profit,
        "roi_pct": roi,
        "break_even_lift_pct": break_even_lift,
        "verdict": "Profit gain" if net_profit >= 0 else "Profit loss",
        "warnings": (["The promotional price is below the unit cost."]
                     if promo_price < data.cost else []),
    }


def sweep(data: Inputs, max_discount_pct: int = 40) -> dict:
    """Compare estimated profit for discounts from 1% to 40%."""
    points = []
    for percent in range(1, max_discount_pct + 1):
        result = simulate(replace(data, discount=percent / 100))
        points.append({"discount_pct": percent, "net_profit": result["net_profit"]})
    best = max(points, key=lambda point: point["net_profit"])
    return {"points": points, "best": best}
