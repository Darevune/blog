"""Provisional close-mark diagnostics with one verified distribution."""
from bisect import bisect_left
from datetime import date, timedelta
from decimal import Decimal
import json
from pathlib import Path
from statistics import median

from etf_research.publication import verify_bundle


def distribution_sensitivity(days, closes, horizon):
    ex_date = date(2025, 12, 17)
    crosses = changes = 0
    for i, start in enumerate(days):
        end = bisect_left(days, start + timedelta(days=horizon))
        if end == len(days):
            break
        if start < ex_date <= days[end]:
            crosses += 1
            changes += closes[end] < closes[i] <= closes[end] + Decimal('.08')
    return crosses, changes


def measure(days, closes, horizon):
    results, worst = [], Decimal(0)
    record = date(2025, 12, 16)
    for i, start in enumerate(days):
        end = bisect_left(days, start + timedelta(days=horizon))
        if end == len(days):
            break
        peak = closes[i]
        for j in range(i, end + 1):
            value = closes[j] + (Decimal('.08') if start <= record < days[j] else 0)
            peak = max(peak, value)
            worst = max(worst, 1 - value / peak)
        results.append(value / closes[i] - 1)
    return len(results), sum(r < 0 for r in results), median(results), min(results), worst


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    folder = root / 'data/snapshots/etf-510050-20261225T083750Z'
    verify_bundle(folder)
    verify_bundle(folder.with_name(folder.name + '-distribution'))
    data = json.loads((folder/'official_510050.body').read_bytes(), parse_float=Decimal)
    rows = [(date.fromisoformat(str(r[0])), r[4]) for r in data['kline'] if 20250106 <= r[0] <= 20261030]
    days, closes = zip(*rows)
    if data['code'] != '510050' or len(days) != 439 or tuple(sorted(set(days))) != days:
        raise ValueError('Unexpected sample')
    for horizon in (30, 90, 365):
        n, losses, *values = measure(days, closes, horizon)
        print(horizon, n, losses, *(f'{v:.4%}' for v in values))
        print('distribution', horizon, *distribution_sensitivity(days, closes, horizon))
