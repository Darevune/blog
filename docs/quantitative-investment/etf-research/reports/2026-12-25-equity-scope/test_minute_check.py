from datetime import date, datetime, timedelta
from decimal import Decimal as D
import unittest

from minute_check import check


class MinuteCheckTest(unittest.TestCase):
    def setUp(self):
        self.session = date(2026, 12, 25)
        starts = [datetime(2026, 12, 25, 9, 35), datetime(2026, 12, 25, 13, 5)]
        self.rows = [[int((start + timedelta(minutes=5*i)).strftime('%Y%m%d%H%M%S')),
                      D(1), D(1), D(1), D(1), 100, 100]
                     for start in starts for i in range(24)]
        self.daily = [20261225, D(1), D(1), D(1), D(1), 4800, 4800]

    def test_duplicate_minute_is_rejected_even_with_unchanged_daily_total(self):
        self.rows[24][0] = self.rows[23][0]
        with self.assertRaisesRegex(ValueError, 'labels'):
            check(self.rows, self.daily, self.session)

    def test_daily_volume_mismatch_is_rejected(self):
        self.daily[-2] += 1
        with self.assertRaisesRegex(ValueError, 'aggregation mismatch'):
            check(self.rows, self.daily, self.session)

    def test_zero_tail_volume_has_no_participation_ratio(self):
        self.rows[-1][-2:] = [0, 0]
        self.daily[-2:] = [4700, 4700]
        shares, daily_ratio, tail_ratio = check(self.rows, self.daily, self.session)
        self.assertEqual(daily_ratio, D(shares)/4700)
        self.assertIsNone(tail_ratio)


if __name__ == '__main__':
    unittest.main()
