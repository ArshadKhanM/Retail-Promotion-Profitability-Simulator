import unittest
from dataclasses import replace

from app.simulator import Inputs, simulate, sweep


EXAMPLE = Inputs(price=200, cost=100, baseline_units=1000,
                 discount=0.15, fixed_cost=3000)


class PromotionTests(unittest.TestCase):
    def test_discounted_price_and_sales(self):
        result = simulate(EXAMPLE)
        self.assertAlmostEqual(result["promo_price"], 170)
        self.assertAlmostEqual(result["lift_pct"], 60)
        self.assertAlmostEqual(result["promo_units"], 1600)

    def test_profit_calculation(self):
        result = simulate(EXAMPLE)
        self.assertAlmostEqual(result["baseline_profit"], 100000)
        self.assertAlmostEqual(result["promo_profit"], 112000)
        self.assertAlmostEqual(result["net_profit"], 9000)
        self.assertEqual(result["verdict"], "Profit gain")

    def test_large_discount_can_cause_loss(self):
        result = simulate(replace(EXAMPLE, discount=0.40))
        self.assertLess(result["net_profit"], 0)
        self.assertEqual(result["verdict"], "Profit loss")

    def test_best_discount_is_returned(self):
        result = sweep(EXAMPLE)
        self.assertEqual(len(result["points"]), 40)
        self.assertEqual(result["best"]["discount_pct"], 12)

    def test_invalid_values_are_rejected(self):
        invalid_inputs = [
            replace(EXAMPLE, price=0),
            replace(EXAMPLE, cost=-1),
            replace(EXAMPLE, baseline_units=0),
            replace(EXAMPLE, discount=1),
            replace(EXAMPLE, fixed_cost=-10),
        ]
        for data in invalid_inputs:
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    simulate(data)


if __name__ == "__main__":
    unittest.main()
