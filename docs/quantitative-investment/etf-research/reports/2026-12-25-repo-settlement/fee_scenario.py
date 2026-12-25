"""Fee sensitivity at an explicit fee, not a broker tariff or market backtest."""
from datetime import date, datetime, timezone
from decimal import Decimal as D
from pathlib import Path

from check import dates, gross
from etf_research.admission import sessions_between
from etf_research.exchange_calendar import BASE_SHA, calendar_at


def break_even(principal, fee, days):
    if principal <= 0 or fee < 0 or days <= 0:
        raise ValueError('Invalid principal, fee or days')
    return fee*365/(principal*days)


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    cutoff = datetime(2026,12,25,9,tzinfo=timezone.utc)
    calendar = calendar_at(root,cutoff,pinned=BASE_SHA)
    start,end = date(2025,1,6),date(2026,10,30)
    sessions = tuple(sessions_between(calendar.ranges,start,date(2026,11,16)))
    sample = [t for t in sessions if t<=end]
    if len(sample)!=439:
        raise ValueError('Unexpected sample')
    for term,fee in [(1,D(2)),(7,D(10))]:
        work = [dates(sessions,t,term) for t in sample]
        rates = [break_even(D(200000),fee,(last-first).days) for first,_,last in work]
        negative = sum(gross(D(200000),D('.015'),first,last)<fee for first,_,last in work)
        print(term,len(work),f'{min(rates):.4%}',f'{max(rates):.4%}',negative)
