"""One frozen entry per start, independent 100k accounts, no liquidation."""
import csv
import io
import json
import sys
from bisect import bisect_left
from datetime import date, datetime, timezone
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'2026-12-12-hydropower-five-year'
sys.path.insert(0, str(OLD))
import reproduce as h


def replay(code, days, bars, events, i, ends):
    path = days[i:max(ends)+1]
    book = h.Ledger(path, [e for e in events if e.record_date >= path[0]], cash=h.CAPITAL,
                    holdings={}, costs=h.COSTS, lot_size=h.LOT,
                    instruments={code:h.InstrumentRules(h.LOT,h.CENT,False)})
    peak = h.CAPITAL
    loss = D(0)
    reason = ''
    qty = 0
    cost = D(0)
    for j, day in enumerate(path):
        book.open_session(day)
        b = bars[day]
        if j == 1:
            fill = (b['open']*(1+h.COSTS.slippage_bps/10000)).quantize(h.CENT, rounding=ROUND_CEILING)
            reason = h.guard_reason(b['open'], bars[path[0]]['close'], fill,
                                    ex_day=any(e.ex_date == day for e in events)) or ''
            if not reason and (not b['low'] <= fill <= b['high'] or b['low']==b['high']):
                reason = 'modeled_price_unconfirmed_in_daily_range'
            if not reason:
                rate = D('.00002') if day < date(2022,4,29) else D('.00001')
                qty = int(h.CAPITAL//(fill*h.LOT))*h.LOT
                while qty and h.debit(qty,fill,h.COSTS)+D(h.cny(qty*fill*rate)) > h.CAPITAL:
                    qty -= h.LOT
                trade = book.trade(code,'buy',qty,b['open'],signal_date=path[0])
                h.need(trade['fill_price']==fill,'fill')
                book.cash -= D(h.cny(trade['notional']*rate))
                cost = h.CAPITAL-book.cash-qty*b['open']
        book.close_session()
        value = book.equity({code:b['close']})
        peak = max(peak,value)
        loss = max(loss,(peak-value)/peak)
        if i+j not in ends:
            continue
        dividends = sum((qty*e.per_share for e in events if path[1] <= e.record_date and e.pay_date <= day),D(0))
        h.need(not book.receivables and value == h.CAPITAL + qty*(b['close']-bars[path[1]]['open']) + dividends-cost,'cash')
        annual = float(value/h.CAPITAL)**(365.25/(day-path[0]).days)-1
        yield dict(code=code,years=ends[i+j],start=str(path[0]),entry=str(path[1]),end=str(day),
                   shares=qty,reason=reason,entryCost=h.cny(cost),dividends=h.cny(dividends),
                   equity=h.cny(value),annual=annual,drawdown=float(loss))


def summarize(rows):
    sample = []
    for r in rows:
        if not sample or r['start'] > sample[-1]['end']:
            sample.append(r)
    def counts(group):
        return dict(n=len(group),noFill=sum(not r['shares'] for r in group),
                    positive=sum(r['annual']>0 for r in group),
                    **{f'annual{n}':sum(r['annual']>=n/100 for r in group) for n in (4,5)},
                    **{f'joint{n}':sum(r['annual']>=n/100 and r['drawdown']<=.15 for r in group) for n in (4,5)})
    if not rows:
        return {'n':0}
    returns = [r['annual'] for r in rows]
    return dict(**counts(rows),worst=min(returns),median=median(returns),best=max(returns),
                largestDD=max(r['drawdown'] for r in rows), nonoverlap=counts(sample))


def run():
    days = tuple(h.sessions_between(h.calendar_at(h.ROOT,datetime(2026,12,12,tzinfo=timezone.utc),pinned=h.BASE_SHA).ranges,h.START,h.END))
    rows, summary = [], {}
    for code in h.CODES[1:]:
        for folder in (h.PRIMARY,h.EXTRA):
            h.verified(folder,code)
        bars, events = h.market(code,days), h.corporate_actions(code)
        for i,d in enumerate(days):
            ends = {}
            for years in (1,2,3,5,10):
                try:
                    anniversary = d.replace(year=d.year+years)
                except ValueError:
                    anniversary = date(d.year+years,2,28)
                j = bisect_left(days,anniversary)
                if j<len(days):
                    ends[j] = years
            if ends:
                rows.extend(replay(code,days,bars,events,i,ends))
        summary[code] = {str(y):summarize([r for r in rows if r['code']==code and r['years']==y]) for y in (1,2,3,5,10)}
    buf = io.StringIO()
    writer = csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    for name,body in [('windows.csv',buf.getvalue()),('summary.json',json.dumps(summary,indent=2)+'\n')]:
        if '--create' in sys.argv:
            with (HERE/name).open('x',encoding='utf8',newline='') as f:
                f.write(body)
        else:
            h.need((HERE/name).read_text(encoding='utf8')==body,'changed '+name)
    for code,groups in summary.items():
        print(code,[(k,v['n'],v.get('noFill'),v.get('joint4'),v.get('joint5'),round(100*v.get('worst',0),3)) for k,v in groups.items()])


if __name__=='__main__':
    run()
