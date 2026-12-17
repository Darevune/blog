"""Independent daily audit: Sina bars + cash distribution tables only."""
import csv, hashlib, html, json, re
from bisect import bisect_left
from collections import Counter
from datetime import date
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1]/'data/snapshots/2026-12-12-hydropower-five-year'
ROLL = HERE.parent/'2026-12-17-hydro-rolling'


def require(test, label):
    if not test:
        raise ValueError(label)


def source(code, name, folder=SOURCE):
    data = (folder/(code+'-'+name)).read_bytes()
    meta, = [r for r in json.loads((folder/'requests.json').read_bytes())[code] if r['name'].lower()==name]
    require(meta['status']==200 and hashlib.sha256(data).hexdigest()==meta['sha256'],name)
    return data


def cents(value):
    return value.quantize(D('.01'), rounding=ROUND_HALF_UP)


def audit(code, rows):
    quotes = json.loads(source(code,'sina.json'))
    bars = {date.fromisoformat(q['day']):[D(q[k]) for k in ('open','high','low','close')] for q in quotes}
    days = sorted(d for d in bars if date(2021,12,9)<=d<=date(2026,12,11))
    require(len(days)==1214 and len(bars)==len(quotes),code)
    body = source(code,'bonus.html',SOURCE.with_name(SOURCE.name+'-supplement')).decode('gb18030')
    table, = [t for t in re.findall('<table\\b.*?</table>',body,re.S|re.I) if '红股上市日' in t]
    cash = {}
    for tr in re.findall('<tr\\b.*?</tr>',table,re.S|re.I):
        cols = [html.unescape(re.sub('<[^>]*>','',s)).strip() for s in re.findall('<td\\b[^>]*>(.*?)</td>',tr,re.S|re.I)]
        if len(cols)<7 or cols[4]!='实施' or not str(days[0])<=cols[5]<=str(days[-1]):
            continue
        ex = date.fromisoformat(cols[5])
        require(ex not in cash and str(days[days.index(ex)-1])==cols[6] and D(cols[1])==D(cols[2])==0,'event')
        cash[ex] = D(cols[3])/10
    require(len(cash)==(9 if code=='600236' else 5),'event count')
    peaks = Counter()
    total = 0
    for i,start in enumerate(days[:-1]):
        entry = days[i+1]
        op,high,low,_ = bars[entry]
        prev = bars[start][-1]
        fill = (op*D('1.0005')).quantize(D('.01'),rounding=ROUND_CEILING)
        reason = ''
        if entry in cash:
            reason = 'known_ex_dividend_day'
        elif max(abs(op-prev),abs(fill-prev))>=prev*D('.09'):
            reason = 'conservative_9pct_buffer'
        elif low==high or not low<=fill<=high:
            reason = 'modeled_price_unconfirmed_in_daily_range'
        qty = 0 if reason else int(D(100000)/fill/100)*100
        remaining = D(100000)
        while qty:
            gross = fill*qty
            remaining = D(100000)-gross-max(D(5),cents(gross*D('.0003')))-cents(gross*D('0.00002' if entry<date(2022,4,29) else '0.00001'))
            if remaining>=0:
                break
            qty -= 100
        for y in (1,2,3,5,10):
            target = date(start.year+y,start.month,28 if (start.month,start.day)==(2,29) else start.day)
            j = bisect_left(days,target)
            if j==len(days):
                continue
            row = rows.pop((code,str(start),str(y)))
            require((str(entry),str(days[j]),qty,reason)==(row['entry'],row['end'],int(row['shares']),row['reason']),row)
            peak,dd,div = D(100000),D(0),D(0)
            peak_day = start
            for day in days[i+1:j+1]:
                div += cash.get(day,0)*qty
                value = remaining + qty*bars[day][-1]+div
                if value>peak:
                    peak,peak_day = value,day
                decline = 1-value/peak
                if decline>dd:
                    dd,interval = decline,(str(peak_day),str(day))
            annual = (value/100000)**(D('365.25')/(days[j]-start).days)-1
            require(value==D(row['equity']) and cents(div)==D(row['dividends']) and
                    cents(100000-remaining-qty*op)==D(row['entryCost']) and
                    abs(annual-D(row['annual']))<D('1e-12') and abs(dd-D(row['drawdown']))<D('1e-12'),row)
            if y==3 and qty:
                require(dd>D('.15'),row)
                peaks[interval]+=1
            total += 1
    return dict(checked=total,threeYearFilled=sum(peaks.values()),mostCommonPeakTrough=peaks.most_common(1))


if __name__=='__main__':
    with (ROLL/'windows.csv').open(encoding='utf8') as f:
        records = list(csv.DictReader(f))
    rows = {(r['code'],r['start'],r['years']):r for r in records}
    require(len(rows)==len(records)==8760,'duplicates')
    results = {c:audit(c,rows) for c in ('600025','600886','600674','600236')}
    require(not rows,'unexpected extra windows')
    print(json.dumps(results,indent=2))
