"""Compare nominal order size against independently checked full-day shares."""
import sys
from decimal import Decimal as D
from pathlib import Path
from statistics import median

from etf_expansion_prices import audit_prices
from etf_research.data import load_dataset
from technical_factors import volume_inputs


def summarize(days, bars, shares):
    if len(days)!=439 or any(t not in bars or shares.get(t,0)<=0 for t in days):
        raise ValueError('Missing price or audited shares')
    ratios = [D(20000000)/(bars[t].open*shares[t]) for t in days]
    return len(days), min(shares[t] for t in days), median(ratios), max(ratios), sum(x>1 for x in ratios)


if __name__=='__main__':
    root, isolated = map(Path,sys.argv[1:])
    bars, shares, proof = audit_prices(isolated)
    if proof['funds']['511160']['priceAndLiquidityPassed'] is not True:
        raise ValueError('Short ETF failed original audit')
    data = load_dataset(root/'data/snapshots',extended=True)
    original, _ = volume_inputs()
    days = tuple(t for t in data.sessions if t>=min(bars['511160']))
    for code, prices, volumes in [('511160',bars['511160'],shares['511160']),
                                  ('511010',data.bars['511010'],original['511010'])]:
        n, low, mid, high, count = summarize(days,prices,volumes)
        print(code,n,low,f'{mid:.4f}%',f'{high:.4f}%',count)
