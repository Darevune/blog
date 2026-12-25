"""Symmetric cost stress on closing marks, not a fill model."""
import sys
from pathlib import Path
from bisect import bisect_left
from datetime import timedelta
from decimal import Decimal as D
from statistics import median
from etf_expansion_prices import audit_prices
from etf_research.data import load_dataset
from etf_research.publication import read


def window(mark, accrual, i, j, bps):
    cost = D(bps)/10000
    return (mark[j]*(1-cost)+accrual[j]-accrual[i])/(mark[i]*(1+cost))-1


def main(root, isolated, notice):
    bars, _, proof = audit_prices(isolated)
    info = read(notice)['securityEvidence']['511160']
    if not proof['funds']['511160']['priceAndLiquidityPassed'] or info['dividends'] != [] or not info['matchesQuarterMarketRegister']:
        raise ValueError('Unverified short-bond inputs')
    d = load_dataset(root/'data/snapshots', extended=True)
    days = [t for t in d.sessions if t >= min(bars['511160'])]
    if len(days)!=439 or info['from']>str(days[0]) or info['through']<str(days[-1]):
        raise ValueError('Unexpected sample')
    marks = {c:[series[t].close for t in days] for c,series in [('511160',bars['511160']),('511010',d.bars['511010'])]}
    accrual = {c:[sum((e.per_share for e in d.dividends if e.symbol==c and e.ex_date<=t),D(0)) for t in days] for c in marks}
    for term in (30,90,365):
        ends = [(i,bisect_left(days,t+timedelta(days=term))) for i,t in enumerate(days)]
        ends = [(i,j) for i,j in ends if j<len(days)]
        for short_bps,long_bps in ((0,0),(2,2),(5,5),(10,10),(2,5),(5,2)):
            a,b = ([window(marks[c],accrual[c],i,j,bps) for i,j in ends]
                   for c,bps in zip(('511160','511010'),(short_bps,long_bps)))
            print(term,short_bps,long_bps,len(a),sum(x<0 for x in a),sum(x<0 for x in b),sum(y>x for x,y in zip(a,b)),
                  *(f'{100*median(v):.4f}%' for v in (a,b,[y-x for x,y in zip(a,b)])))


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
