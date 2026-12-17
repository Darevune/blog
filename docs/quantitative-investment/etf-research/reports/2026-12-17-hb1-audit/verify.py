"""Independent direct valuation without the HB1 simulator or trading ledger."""
import csv, json, sys, html, re
from bisect import bisect_left
from datetime import date
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path
from functools import lru_cache
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]/'src'), str(HERE.parent/'2026-12-17-hydro-audit')]
from audit import source, SOURCE, require, cents
from etf_research.data import load_dataset

codes = ['600025','600886','600674','600236']
bond = '511010'
dataset = load_dataset(HERE.parents[1]/'data/snapshots',extended=True)
days = dataset.sessions
quotes = {bond:{day:(b.open,b.high,b.low,b.close) for day,b in dataset.bars[bond].items()}}
coupons = {bond:{e.ex_date:e.per_share for e in dataset.dividends if e.symbol==bond}}
for c in codes:
    quotes[c] = {date.fromisoformat(r['day']):tuple(D(r[k]) for k in ('open','high','low','close'))
                 for r in json.loads(source(c,'sina.json'))}
    body = source(c,'bonus.html',SOURCE.with_name(SOURCE.name+'-supplement')).decode('gb18030')
    table, = [t for t in re.findall(r'<table\b.*?</table>',body,re.S|re.I) if '红股上市日' in t]
    coupons[c] = {}
    for tr in re.findall(r'<tr\b.*?</tr>',table,re.S|re.I):
        fields = [html.unescape(re.sub('<[^>]*>','',s)).strip() for s in re.findall(r'<td\b[^>]*>(.*?)</td>',tr,re.S|re.I)]
        if len(fields)>=7 and fields[4]=='实施' and str(days[0])<=fields[5]<=str(days[-1]):
            ex = date.fromisoformat(fields[5])
            require(str(days[days.index(ex)-1])==fields[6] and ex not in coupons[c], 'record date')
            coupons[c][ex] = D(fields[3])/10

# A per-share total value index in millionths, including dividends from ex-date.
scale = 10**6
def fixed(x):
    require(x*scale==int(x*scale),'precision')
    return int(x*scale)

income = {c:np.cumsum([fixed(coupons[c].get(d,0)) for d in days]) for c in quotes}
mark = {c:income[c]+np.array([fixed(quotes[c][d][3]) for d in days]) for c in quotes}


@lru_cache(maxsize=256)
def buy(i,c,limit):
    day = days[i+1]
    op,high,low,_ = quotes[c][day]
    prev = quotes[c][days[i]][3]
    price = (op*D('1.0005')).quantize(D('.001' if c==bond else '.01'),rounding=ROUND_CEILING)
    if day in coupons[c]:
        return 0,0,0,'known_ex_dividend_day'
    if max(abs(op-prev),abs(price-prev))>=prev*D('.09'):
        return 0,0,0,'conservative_9pct_buffer'
    if high==low or not low<=price<=high:
        return 0,0,0,'range'
    for lots in range(int(limit/(100*price)),0,-1):
        amount = lots*100*price
        debit = amount+max(5,cents(amount*D('.0003')))
        if c!=bond:
            debit += cents(amount*D('.00002' if day<date(2022,4,29) else '.00001'))
        if debit<=limit:
            return lots*100,amount,fixed(debit),''
    return 0,0,0,'budget'


def plans():
    yield 'cash',{}
    yield 'bond',{bond:100000}
    for name in codes+['basket']:
        for weight,other in [(20,'cash'),(20,'bond'),(50,'cash'),(50,'bond'),(100,'cash')]:
            stocks = codes if name=='basket' else [name]
            budget = dict.fromkeys(stocks,1000*weight//len(stocks))
            if other=='bond':
                budget[bond] = 1000*(100-weight)
            yield f'{name}_{weight}_{other}',budget


def verify():
    with (HERE.parent/'2026-12-17-hb1/windows.csv').open(encoding='utf8') as f:
        entries = list(csv.DictReader(f))
    index = {(r['start'],r['group'],r['term']):r for r in entries}
    require(len(index)==len(entries)==55296,'missing or duplicate')
    for i,start in enumerate(days):
        ends = {} if i else {'full':len(days)-1}
        for y in (1,2,3):
            target = date(start.year+y,start.month,28 if (start.month,start.day)==(2,29) else start.day)
            j = bisect_left(days,target)
            if j<len(days):
                ends[str(y)] = j
        if not ends:
            break
        for group,plan in plans():
            values = np.full(max(ends.values())-i+1,100000*scale,dtype=np.int64)
            orders,miss = [],[]
            for c,budget in plan.items():
                qty,gross,cost,why = buy(i,c,budget)
                orders.append((c,qty,gross))
                if why:
                    miss.append(c+':'+why)
                values[1:] += qty*(mark[c][i+1:i+len(values)]-income[c][i+1])-cost
            dd = 1-values/np.maximum.accumulate(values)
            for term,j in ends.items():
                row = index.pop((str(start),group,term))
                actual = [(c,int(n),D(a)) for c,n,a in (o.split(':') for o in row['orders'].split(';') if o)]
                require(orders==actual and ';'.join(miss)==row['miss'],'order mismatch')
                require(row['entry']==str(days[i+1]) and row['end']==str(days[j]),'horizon')
                annual = (D(int(values[j-i]))/(100000*scale))**(D('365.25')/(days[j]-start).days)-1
                require(D(row['equity'])*scale==int(values[j-i]) and abs(annual-D(row['annual']))<D('1e-12')
                        and abs(max(dd[:j-i+1])-float(row['dd']))<1e-12,row)
    require(not index,'extra windows')
    print('verified',len(entries),'windows',len(dict(plans())),'groups')


if __name__=='__main__':
    verify()
