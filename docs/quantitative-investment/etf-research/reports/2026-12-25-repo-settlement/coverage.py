"""Audit official repo daily bars; do not infer executable quotes."""
from datetime import date, datetime, timezone
from pathlib import Path
import json
from decimal import Decimal

from etf_research.admission import sessions_between
from etf_research.exchange_calendar import BASE_SHA, calendar_at
from etf_research.publication import verify_bundle


def run(root):
    folder = root/'data/snapshots/repo-probe-20261225T080536Z'
    verify_bundle(folder)
    start, end = date(2025,1,6), date(2026,10,30)
    calendar = calendar_at(root, datetime(2026,12,25,9,tzinfo=timezone.utc), pinned=BASE_SHA)
    days = [int(d.strftime('%Y%m%d')) for d in sessions_between(calendar.ranges,start,end)]
    if len(days)!=439:
        raise ValueError('Unexpected calendar')
    for code in ('204001','204007'):
        data = json.loads((folder/f'official_{code}.body').read_bytes(),parse_float=Decimal)
        rows = [row for row in data['kline'] if days[0]<=row[0]<=days[-1]]
        if data['code']!=code or [r[0] for r in rows]!=days:
            raise ValueError('Coverage or sequence differs: '+code)
        if any(lo>min(op,cl) or hi<max(op,cl) or shares<=0 or amount<=0
               for _,op,hi,lo,cl,shares,amount in rows):
            raise ValueError('Invalid daily observation: '+code)
        exact = sum(amount==shares*1000 for _,_,_,_,_,shares,amount in rows)
        print(code,len(rows),exact)


if __name__=='__main__':
    run(Path(__file__).resolve().parents[2])
