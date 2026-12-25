"""Fixed-budget opening-price proxy, with unsuccessful exits disclosed."""
import sys
from bisect import bisect_left
from collections import Counter
from datetime import timedelta
from decimal import Decimal as D, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP
from pathlib import Path
from statistics import median

from cost import audit_prices, load_dataset, read

CAP = D(200000)
TICK = D('.001')


def fill(bar, side):
    price = (bar.open*(1+side*D('.0005'))).quantize(TICK, rounding=ROUND_CEILING if side==1 else ROUND_FLOOR)
    return price if bar.low < bar.high and bar.low <= price <= bar.high else None


def fee(amount):
    return max(D(5),amount*D('.0003')).quantize(D('.01'),rounding=ROUND_HALF_UP)


def roundtrip(entry, exit, events, buy_day, sell_day):
    buy = fill(entry,1)
    if buy is None:
        return 'entry_rejected',None
    qty = int(CAP//(100*buy))*100
    while qty and qty*buy+fee(qty*buy)>CAP:
        qty -= 100
    if not qty:
        return 'entry_rejected',None
    sell = fill(exit,-1)
    if sell is None:
        return 'exit_rejected',None
    entitled = [e for e in events if buy_day<=e.record_date<sell_day]
    if any(e.pay_date>=sell_day for e in entitled):
        return 'distribution_pending',None
    net = qty*(sell-buy+sum(e.per_share for e in entitled))-fee(qty*buy)-fee(qty*sell)
    return 'complete',net


def main(root, isolated, notice):
    quotes,_,proof = audit_prices(isolated)
    info = read(notice)['securityEvidence']['511160']
    data = load_dataset(root/'data/snapshots',extended=True)
    days = tuple(t for t in data.sessions if t>=min(quotes['511160']))
    if len(days)!=439 or not proof['funds']['511160']['priceAndLiquidityPassed'] or info['dividends']!=[] or info['matchesQuarterMarketRegister'] is not True or info['from']>str(days[0]) or info['through']<str(days[-1]):
        raise ValueError('Unverified scope')
    for term in (30,90,365):
        counts = [Counter(),Counter()]
        pairs = []
        for i,signal in enumerate(days[:-1]):
            j = bisect_left(days,signal+timedelta(days=term))
            if j==len(days):
                break
            entry,end = days[i+1],days[j]
            outcomes = []
            for k,(code,series) in enumerate([('511160',quotes['511160']),('511010',data.bars['511010'])]):
                events = [e for e in data.dividends if e.symbol==code]
                status,net = roundtrip(series[entry],series[end],events,entry,end)
                counts[k][status]+=1
                outcomes.append(net)
            if None not in outcomes:
                pairs.append(outcomes[1]-outcomes[0])
        print(term,counts,len(pairs),median(pairs) if pairs else None)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
