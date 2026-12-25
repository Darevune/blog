"""Matched closing marks plus distributions; not an execution simulation."""
import sys
from pathlib import Path
from bisect import bisect_left
from datetime import timedelta
from decimal import Decimal as D
from statistics import median
from etf_expansion_prices import audit_prices
from etf_research.data import load_dataset
from etf_research.publication import read

root, isolated, notice = map(Path, sys.argv[1:])
bars, _, proof = audit_prices(isolated)
assert proof['funds']['511160']['priceAndLiquidityPassed'] is True
events = read(notice)['securityEvidence']['511160']
if events['dividends'] != [] or events['matchesQuarterMarketRegister'] is not True:
    raise ValueError('Missing verified short-bond notice coverage')
d = load_dataset(root/'data/snapshots', extended=True)
days = tuple(t for t in d.sessions if t >= min(bars['511160']))
if (len(days)!=439 or not all(t in bars['511160'] and t in d.bars['511010'] for t in days)
        or events['from']>str(days[0]) or events['through']<str(days[-1])):
    raise ValueError('Incomplete common sample')
for term in (30,90,365):
    for code in ('511160','511010'):
        returns,drawdowns=[],[]
        for i,start in enumerate(days):
            j=bisect_left(days,start+timedelta(days=term))
            if j==len(days): break
            series=bars[code] if code=='511160' else d.bars[code]
            peak=series[start].close
            loss=D(0)
            for t in days[i:j+1]:
                value=series[t].close+sum(e.per_share for e in d.dividends if e.symbol==code and start<=e.record_date and e.ex_date<=t)
                peak=max(peak,value)
                loss=max(loss,1-value/peak)
            returns.append(value/series[start].close-1)
            drawdowns.append(loss)
        print(term,code,len(returns),sum(x<0 for x in returns),*[f'{100*x:.4f}%' for x in (median(returns),min(returns),max(drawdowns))])
