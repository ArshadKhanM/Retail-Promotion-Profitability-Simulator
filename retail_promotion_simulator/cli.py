"""Run the calculator from the command line."""
import argparse
from app.simulator import Inputs, simulate, sweep


def main():
    parser = argparse.ArgumentParser(description="Retail Promotion Profitability Simulator")
    parser.add_argument("--price", type=float, required=True, help="regular selling price")
    parser.add_argument("--cost", type=float, required=True, help="cost of one product")
    parser.add_argument("--units", type=float, required=True, help="normal units sold")
    parser.add_argument("--discount", type=float, required=True, help="discount percentage")
    parser.add_argument("--fixed", type=float, default=0, help="promotion expense")
    args = parser.parse_args()

    inputs = Inputs(args.price, args.cost, args.units, args.discount / 100, args.fixed)
    try:
        result = simulate(inputs)
    except ValueError as error:
        parser.error(str(error))

    print(f"Discounted price : ₹{result['promo_price']:.2f}")
    print(f"Estimated units  : {result['promo_units']:.0f}")
    print(f"Sales increase   : {result['lift_pct']:.1f}%")
    print(f"Extra profit     : ₹{result['net_profit']:.2f}")
    print(f"Result           : {result['verdict']}")
    best = sweep(inputs)["best"]
    print(f"Best discount    : {best['discount_pct']}%")


if __name__ == "__main__":
    main()
