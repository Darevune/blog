from datetime import date, timedelta
import unittest

from etf_research.historical_oos import historical_folds


class HistoricalFoldsTests(unittest.TestCase):
    def test_training_purged_and_test_windows_fixed_before_evidence(self):
        past = tuple(date(2020, 12, 20)+timedelta(days=i) for i in range(12))
        test = tuple(date(2021, 1, 1)+timedelta(days=i) for i in range(12))
        fold, = historical_folds(past+test, years=[2021])
        self.assertEqual(fold.training[-1].last, past[-1])
        self.assertTrue(all(window.last < test[0] for window in fold.training))
        self.assertEqual(fold.testing[0].anchor, past[-1])
        self.assertEqual(fold.testing[0].sessions, test[:5])
        self.assertEqual(fold.testing[1].sessions, test[5:10])
        self.assertEqual(fold.unused_tail, test[10:])

    def test_duplicate_calendar_day_rejected(self):
        day = date(2021, 1, 4)
        with self.assertRaisesRegex(ValueError, 'increasing and unique'):
            historical_folds((day, day))

    def test_partial_final_year_never_borrows_next_year(self):
        sessions = (date(2020, 12, 31), date(2021, 12, 31), date(2022, 1, 4))
        left, right = historical_folds(sessions, years=[2021, 2022])
        self.assertEqual(left.testing, ())
        self.assertEqual(left.unused_tail, sessions[1:2])
        self.assertEqual(right.testing, ())
