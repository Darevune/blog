"""Summarize missing prices from the original scheduled close receipts only."""
from collections import Counter
from datetime import date, datetime, timezone
import json
from pathlib import Path

from prepare_etf_expansion_receipts import day_receipts
from etf_research.publication import read, sha, verify_bundle


def audit(root, cutoff):
    totals = Counter()
    evidence = []
    for day in (11, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25):
        session = date(2026, 12, day)
        receipt, *_ = day_receipts(root, session, cutoff)
        close = receipt['phases']['close']
        if close['state'] != 'captured':
            raise ValueError(f'No scheduled close for {session}')
        folder = root / 'data/snapshots' / close['receipt']
        verify_bundle(folder)
        verify_bundle(folder / 'primary')
        requests = read(folder / 'primary/requests.json')
        checks = read(folder / 'result.json')['checks']
        if len(checks) != 12:
            raise ValueError(f'Unexpected fund count for {session}')
        counts = Counter()
        missing = {}
        for code, fund in checks.items():
            if fund['threeSourceOhlc']:
                counts['passed'] += 1
                continue
            name = 'sohu_' + code
            statuses = [row['status'] for row in requests
                        if row['name'] == name or row['name'].startswith(name + '_')]
            missing[code] = {'issues': fund['issues'], 'sohuStatuses': statuses}
            if (fund['issues'] == ['sohu: missing completed quote']
                    and statuses and all(status == 503 for status in statuses)):
                counts['sohu_503_fund_days'] += 1
                counts['failed_sohu_requests'] += len(statuses)
            else:
                counts['other_missing'] += 1
        totals.update(counts)
        evidence.append({'session': session.isoformat(), 'receipt': close['receipt'],
                         'manifestSha256': sha(folder / 'manifest.json'),
                         'counts': dict(counts), 'missing': missing})
    return {'cutoff': cutoff.isoformat(), 'sessions': evidence, 'totals': dict(totals)}


if __name__ == '__main__':
    print(json.dumps(audit(Path.cwd(), datetime(2026, 12, 25, 9, 37, tzinfo=timezone.utc)),
                     indent=2, sort_keys=True))
