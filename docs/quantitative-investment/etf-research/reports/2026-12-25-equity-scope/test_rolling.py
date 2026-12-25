from datetime import date
from decimal import Decimal as D
import unittest

from rolling import distribution_sensitivity, measure


class DistributionBoundary(unittest.TestCase):
    def test_record_date_eligible_but_ex_date_entry_not(self):
        days = [date(2025, 12, d) for d in (16, 17, 18)]
        closes = list(map(D, ('3.10', '3.02', '3.01')))
        self.assertEqual(distribution_sensitivity(days, closes, 1), (1, 1))
        count, losses, _, worst, drawdown = measure(days, closes, 1)
        self.assertEqual((count, losses), (2, 1))
        self.assertEqual(worst, D('3.01') / D('3.02') - 1)
        self.assertEqual(drawdown, -worst)

    def test_weekend_and_truncated_terminal_window(self):
        days = [date(2026, 1, d) for d in (9, 12)]
        self.assertEqual(measure(days, [D(1), D(2)], 2), (1, 0, D(1), D(1), D(0)))


if __name__ == '__main__':
    unittest.main()
