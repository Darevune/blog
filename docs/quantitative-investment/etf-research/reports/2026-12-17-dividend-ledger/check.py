"""Prospective fixture only. No prices, account writes or observed dates."""
import hashlib
import json
import re
import runpy
import sys
import unittest
from datetime import date
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from etf_research.accounting import Costs, Dividend, Ledger

SYMBOL = '511010'
DAYS = [date(2026, 12, day) for day in (18, 21, 22, 23, 24, 25, 28)]
EVENT = Dividend(SYMBOL, date(2026, 12, 17), DAYS[1], DAYS[2], DAYS[5], D('1.1084'))


def ledger(units=100, events=(EVENT,), days=DAYS):
    return Ledger(days, events, cash=0, holdings={SYMBOL: units}, costs=Costs(0, 0, 0, 0), lot_size=100)


class Check(unittest.TestCase):
    def test_cross_source(self):
        runpy.run_path(str(HERE.parent / '2026-12-17-daily-gate/verify.py'))['verify']()
        folder = ROOT / 'data/snapshots/20261217T125608Z-511010-fhsp'
        meta = json.loads((folder / 'manifest.json').read_bytes())
        body = (folder / 'response.body').read_bytes()
        self.assertEqual((meta['status'], meta['size'], meta['sha256']),
                         (200, len(body), hashlib.sha256(body).hexdigest()))
        self.assertEqual(meta['final_url'], 'https://fundf10.eastmoney.com/fhsp_511010.html')
        rows = [re.sub(r'<[^>]+>', ' ', row).split() for row in
                re.findall(r'<tr\b.*?</tr>', body.decode(), re.S | re.I) if '2026-12-21' in row]
        self.assertEqual(rows, [['2026年', str(EVENT.record_date), str(EVENT.ex_date),
                                 f'每10份派现金{EVENT.per_share * 10}元', str(EVENT.pay_date)]])

    def test_timing_and_replay(self):
        for units in (0, 100, 1000):
            amount = D('110.84') * (units // 100)
            for _ in range(2):
                book = ledger(units)
                for i, day in enumerate(DAYS):
                    book.open_session(day)
                    self.assertEqual(sum(book.receivables.values()), amount if 2 <= i < 5 else 0)
                    self.assertEqual(book.cash, amount if i >= 5 else 0)
                    self.assertEqual(book.available_cash, amount if i >= 6 else 0)
                    book.close_session()
                self.assertEqual([j['amount'] for j in book.journal if j['kind']=='dividend_paid'], [amount])

    def test_sale_after_record(self):
        book = ledger()
        for i, day in enumerate(DAYS):
            book.open_session(day)
            if i == 2:
                book.trade(SYMBOL, 'sell', 100, D('100'), signal_date=DAYS[1])
            book.close_session()
        self.assertEqual(book.cash, D('10110.84'))

    def test_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate dividend'):
            ledger(events=(EVENT, EVENT))
        with self.assertRaisesRegex(ValueError, 'prior entitlement'):
            ledger(days=DAYS[2:])


if __name__ == '__main__':
    unittest.main()
