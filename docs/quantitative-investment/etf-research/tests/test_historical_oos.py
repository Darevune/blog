from dataclasses import replace
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from types import SimpleNamespace
import unittest

from etf_research.accounting import Dividend
from etf_research.data import Dataset, RawBar
from etf_research.historical_oos import (
    historical_execution, historical_features, historical_folds, training_label_visible,
    reconstructed_label_ready_at,
)
from etf_research.observation_experiment import SYMBOLS, Window
from etf_research.policy_events import TZ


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


class HistoricalInputTests(unittest.TestCase):
    def setUp(self):
        self.days = tuple(date(2020, 12, 1)+timedelta(days=i) for i in range(26))
        self.window = Window(self.days[20], self.days[21:])
        price = Decimal(100)
        bars = {symbol: {day: RawBar(day, price, price, price, price) for day in self.days[:21]}
                for symbol in SYMBOLS}
        self.data = Dataset(self.days, bars, (), {})

    def test_features_need_only_prior_closes_and_known_distributions(self):
        self.assertEqual(historical_features(self.data, self.window), (0.,)*6)
        event = Dividend(SYMBOLS[0], self.days[18], self.days[19], self.days[20], self.days[22], Decimal(1))
        with_event = replace(self.data, dividends=(event,))
        self.assertAlmostEqual(historical_features(with_event, self.window)[0], .01)
        # A malformed external event bypasses Dividend's own date validation.
        late = SimpleNamespace(symbol=event.symbol, ex_date=event.ex_date,
                               announcement_date=self.window.entry, per_share=event.per_share)
        self.assertIsNone(historical_features(replace(with_event, dividends=(late,)), self.window))
        del self.data.bars[SYMBOLS[0]][self.days[10]]
        self.assertIsNone(historical_features(self.data, self.window))

    def test_label_missing_early_and_fold_boundary_are_not_visible(self):
        floor = datetime.combine(self.window.last, time(16), TZ)
        start = self.window.last+timedelta(days=1)
        self.assertFalse(training_label_visible(self.window, None, start))
        self.assertFalse(training_label_visible(self.window, floor-timedelta(microseconds=1), start))
        self.assertTrue(training_label_visible(self.window, floor, start))
        self.assertFalse(training_label_visible(self.window, datetime.combine(start, time.min, TZ), start))
        with self.assertRaisesRegex(ValueError, 'time zone'):
            training_label_visible(self.window, floor.replace(tzinfo=None), start)

    def test_execution_distinguishes_missing_marks_from_range_rejection(self):
        run = lambda data: historical_execution(data, self.window, weight=Decimal('.5'), scenario='base')
        self.assertIsNone(run(self.data))
        for series in self.data.bars.values():
            for day in self.window.sessions:
                series[day] = RawBar(day, *(Decimal(100),)*4)
        result = run(self.data)
        self.assertEqual(result['terminalReturn'], 0)
        self.assertEqual({order['reason'] for order in result['orders'].values()}, {'outside_daily_range'})

    def test_known_ex_date_blocks_entry_without_early_dividend_entitlement(self):
        for series in self.data.bars.values():
            for day in self.window.sessions:
                series[day] = RawBar(day, Decimal(100), Decimal(101), Decimal(99), Decimal(100))
        event = Dividend(SYMBOLS[0], self.days[19], self.days[20], self.days[21], self.days[22], Decimal(1))
        result = historical_execution(replace(self.data, dividends=(event,)), self.window,
                                      weight=Decimal('.5'), scenario='base')
        self.assertEqual(result['orders'][SYMBOLS[0]]['reason'], 'known_ex_dividend_day')
        self.assertEqual(result['dividendReceivable'], 0)
        self.assertGreater(result['commission'], 0)

    def test_reconstructed_ready_time_is_separate_from_observed_receipts(self):
        floor = datetime.combine(self.window.last, time(16), TZ)
        self.assertEqual(reconstructed_label_ready_at(self.data, self.window), floor)
        event = Dividend(SYMBOLS[0], self.window.last, self.window.last,
                         self.window.last+timedelta(days=1), self.window.last+timedelta(days=2), Decimal(1))
        ready = reconstructed_label_ready_at(replace(self.data, dividends=(event,)), self.window)
        self.assertFalse(training_label_visible(self.window, ready, self.window.last+timedelta(days=1)))
