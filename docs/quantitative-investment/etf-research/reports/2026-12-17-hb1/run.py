import csv, io, json, sys
from pathlib import Path
from datetime import date, datetime, timezone
from decimal import Decimal as D, ROUND_CEILING
from bisect import bisect_left
from statistics import median
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-12-hydropower-five-year'))
import reproduce as h
from etf_research.data import load_dataset
from compare_three_markets import anniversary

BOND = '511010'
STOCK = h.CODES[1:]
CAP = 100000
SCALE = 1000000


def groups():
    out = {'cash':{}, 'bond':{BOND:CAP}}
    for key in STOCK+['basket']:
        codes = STOCK if key=='basket' else [key]
        for pct in (20,50,100):
            stock = {c:pct*1000//len(codes) for c in codes}
            out[f'{key}_{pct}_cash'] = stock
            if pct<100:
                out[f'{key}_{pct}_bond'] = {**stock,BOND:CAP-pct*1000}
    return out


def leg(code, budget, days, bars, events):
    tick = D('.001') if code==BOND else D('.01')
    ev = [e for e in events if e.record_date>=days[0]]
    book = h.Ledger(days, ev, cash=D(budget), holdings={}, costs=h.COSTS, lot_size=100,
                    instruments={code:h.InstrumentRules(100,tick,code==BOND)})
    entry = days[1]
    b = bars[entry]
    fill = (b['open']*D('1.0005')).quantize(tick,rounding=ROUND_CEILING)
    why = h.guard_reason(b['open'],bars[days[0]]['close'],fill,ex_day=any(e.ex_date==entry for e in events))
    if not why and (b['high']==b['low'] or not b['low']<=fill<=b['high']):
        why = 'range'
    rate = D(0) if code==BOND else D('.00002' if entry<date(2022,4,29) else '.00001')
    qty = 0 if why else int(budget//(100*fill))*100
    while qty and h.debit(qty,fill,h.COSTS)+D(h.cny(qty*fill*rate))>budget:
        qty -= 100
    if not qty:
        return np.zeros(len(days),dtype=np.int64),0,0,why or 'budget'
    credited,paid = {},{}
    for e in ev:
        if e.record_date>=entry:
            credited[e.ex_date] = qty*e.per_share
            paid[e.pay_date] = qty*e.per_share
    remaining = D(budget)-h.debit(qty,fill,h.COSTS)-D(h.cny(qty*fill*rate))
    entitled = received = D(0)
    path = []
    for i,day in enumerate(days):
        book.open_session(day)
        if i==1:
            trade = book.trade(code,'buy',qty,b['open'],signal_date=days[0])
            h.need(trade['fill_price']==fill,'entry')
            book.cash -= D(h.cny(qty*fill*rate))
        book.close_session()
        entitled += credited.get(day,0)
        received += paid.get(day,0)
        close = bars[day]['close']
        value = book.equity({code:close})
        if i:
            h.need(book.cash==remaining+received and value==remaining+entitled+qty*close,'ledger')
        scaled = (value-budget)*SCALE
        h.need(int(scaled)==scaled,'precision')
        path.append(int(scaled))
    return np.array(path,dtype=np.int64),qty,qty*fill,''


def summarize(rows):
    if not rows:
        return {'n':0}
    sub = []
    for row in rows:
        if not sub or row['start']>sub[-1]['end']:
            sub.append(row)
    def counts(items):
        return {f'{r}/{d}':sum(x['annual']>=r/100 and x['dd']<=d/100 for x in items)
                for r in (4,5) for d in (10,15,20)}
    return dict(n=len(rows),incomplete=sum(bool(r['miss']) for r in rows),joint=counts(rows),
                worst=min(r['annual'] for r in rows),median=median(r['annual'] for r in rows),
                maxDD=max(r['dd'] for r in rows),nonOverlap=dict(n=len(sub),joint=counts(sub)))


def main():
    d = load_dataset(h.ROOT/'data/snapshots',extended=True)
    days = d.sessions
    calendar = h.calendar_at(h.ROOT,datetime(2026,12,12,tzinfo=timezone.utc),pinned=h.BASE_SHA)
    h.need(tuple(h.sessions_between(calendar.ranges,days[0],days[-1]))==days and len(days)==1167,'calendar')
    bars = {BOND:{t:vars(b) for t,b in d.bars[BOND].items()}}
    events = {BOND:[e for e in d.dividends if e.symbol==BOND]}
    for code in STOCK:
        for source in (h.PRIMARY,h.EXTRA):
            h.verified(source,code)
        bars[code] = h.market(code,days)
        events[code] = h.corporate_actions(code)
    plans = groups()
    rows = []
    for i,start in enumerate(days):
        ends = {str(y):bisect_left(days,anniversary(start,y)) for y in (1,2,3)}
        ends = {k:j for k,j in ends.items() if j<len(days)}
        if not i:
            ends['full'] = len(days)-1
        if not ends:
            break
        path = days[i:max(ends.values())+1]
        legs = {}
        for key,plan in plans.items():
            nav = np.full(len(path),CAP*SCALE,dtype=np.int64)
            orders,miss = [],[]
            for code,budget in plan.items():
                if (code,budget) not in legs:
                    legs[code,budget] = leg(code,budget,path,bars[code],events[code])
                delta,qty,amount,why = legs[code,budget]
                nav += delta
                orders.append(f'{code}:{qty}:{amount}')
                if why:
                    miss.append(code+':'+why)
            peaks = np.maximum.accumulate(nav)
            dd = np.maximum.accumulate((peaks-nav)/peaks)
            for term,j in ends.items():
                annual = float(nav[j-i]/nav[0])**(365.25/(days[j]-start).days)-1
                rows.append(dict(group=key,term=term,start=str(start),entry=str(path[1]),end=str(days[j]),
                                 orders=';'.join(orders),miss=';'.join(miss),equity=int(nav[j-i])/SCALE,
                                 annual=annual,dd=float(dd[j-i])))
    summary, pairs = {},{}
    for k in plans:
        subset = [r for r in rows if r['group']==k]
        summary[k] = {y:summarize([r for r in subset if r['term']==y]) for y in ('1','2','3','5','10','full')}
        if not k.endswith('_bond'):
            continue
        cash = {r['start']:r for r in rows if r['group']==k[:-4]+'cash' and r['term']=='3'}
        bond = [r for r in subset if r['term']=='3']
        pairs[k] = {}
        for name,group in [('all',bond),('filled',[r for r in bond if not r['miss'] and not cash[r['start']]['miss']])]:
            control = [cash[r['start']] for r in group]
            hit = lambda r:r['annual']>=.04 and r['dd']<=.15
            pairs[k][name] = dict(bond=summarize(group),cash=summarize(control),
                gained=sum(hit(a) and not hit(b) for a,b in zip(group,control)),
                lost=sum(hit(b) and not hit(a) for a,b in zip(group,control)))
    buf = io.StringIO()
    writer = csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    for name,text in [('windows.csv',buf.getvalue()),('summary.json',json.dumps(summary,indent=2)+'\n'),
                      ('pairs.json',json.dumps(pairs,indent=2)+'\n')]:
        if '--create' in sys.argv:
            with (HERE/name).open('x',encoding='utf8',newline='') as f:
                f.write(text)
        else:
            h.need((HERE/name).read_text(encoding='utf8')==text,name)
    print(len(rows),pairs['basket_50_bond'])


if __name__=='__main__':
    main()
