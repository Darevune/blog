"""Verify same-source 5-minute aggregation and quantify nominal participation."""
from datetime import date, datetime, time, timedelta
from decimal import Decimal as D
import json
from pathlib import Path

from etf_research.publication import verify_bundle
from lot_budget import size


def check(rows, daily, session):
    expected = [int((datetime.combine(session, start) + timedelta(minutes=5*i)).strftime('%Y%m%d%H%M%S'))
                for start in (time(9, 30), time(13)) for i in range(1, 25)]
    if [row[0] for row in rows] != expected:
        raise ValueError('Unexpected five-minute labels')
    if any(not lo <= min(op, close) <= max(op, close) <= hi or volume < 0 or value < 0
           for _, op, hi, lo, close, volume, value in rows):
        raise ValueError('Invalid bar')
    volume = sum(row[5] for row in rows)
    aggregate = [int(session.strftime('%Y%m%d')), rows[0][1], max(r[2] for r in rows),
                 min(r[3] for r in rows), rows[-1][4], volume, sum(r[6] for r in rows)]
    if aggregate != daily:
        raise ValueError('Daily aggregation mismatch')
    shares, _, _ = size(D(200000), rows[-1][4])
    return shares, D(shares)/volume if volume else None, D(shares)/rows[-1][5] if rows[-1][5] else None


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2] / 'data/snapshots'
    minute, day = [root / name for name in ('etf-minute-20261225T091851Z', 'etf-day-20261225T092100Z')]
    verify_bundle(minute)
    verify_bundle(day)
    for code in ('510050', '511160', '511010'):
        a, b = [json.loads((p/f'{code}.body').read_bytes(), parse_float=D) for p in (minute, day)]
        if a['code'] != code or b['code'] != code:
            raise ValueError('Unexpected instrument')
        shares, daily, last = check(a['kline'], b['kline'][-1], date(2026,12,25))
        fmt = lambda ratio: f'{ratio:.4%}' if ratio is not None else 'unavailable'
        print(code, shares, fmt(daily), fmt(last))
