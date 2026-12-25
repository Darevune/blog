from datetime import date, datetime, timezone
from decimal import Decimal
import unittest
from itertools import permutations

from valuation import Observation, percentile


class WindowTest(unittest.TestCase):
    def test_point_in_time(self):
        days = [date(2026,12,i) for i in (21,22,23)]
        at = lambda d: datetime(2026,12,d,8,tzinfo=timezone.utc)
        rows = [Observation(day,at(day.day),Decimal(pe)) for day,pe in zip(days,(10,12,12))]
        self.assertIsNone(percentile(rows,days,at(23)))
        self.assertEqual(percentile(rows,days,at(24)), Decimal('.75'))
        newer = Observation(days[0],at(25),Decimal(14))
        self.assertEqual(percentile(rows+[newer],days,at(24)), Decimal('.75'))
        self.assertEqual(percentile(rows+[newer],days,at(26)), Decimal('.25'))
        self.assertIsNone(percentile(rows[1:],days,at(24)))

    def test_conflicting_revision(self):
        days = [date(2026,12,d) for d in (21,22)]
        at = datetime(2026,12,22,tzinfo=timezone.utc)
        rows = [Observation(days[0],at,Decimal(v)) for v in (10,20)]
        later = Observation(days[0],datetime(2026,12,23,tzinfo=timezone.utc),Decimal(30))
        for ordered in permutations(rows+[later]):
            with self.assertRaisesRegex(ValueError,'Conflicting'):
                percentile(ordered,days,datetime(2026,12,24,tzinfo=timezone.utc))


if __name__=='__main__':
    unittest.main()
