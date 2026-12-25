"""Matched closing marks plus distributions; not an execution simulation."""
import sys
from pathlib import Path
from bisect import bisect_left
from datetime import date, timedelta
from decimal import Decimal as D
from statistics import median
from etf_expansion_prices import audit_prices
from etf_research.admission import parse_prices
from etf_research.data import RawBar, load_dataset
from etf_research.official_history import parse_dayk
from etf_research.publication import read, verify_bundle

root, isolated, notice, *extra = map(Path, sys.argv[1:])
bars, _, proof = audit_prices(isolated)
if proof['funds']['511160']['priceAndLiquidityPassed'] is not True:
    raise ValueError('Short bond evidence did not pass')
events = read(notice)['securityEvidence']['511160']
if events['dividends'] != [] or events['matchesQuarterMarketRegister'] is not True:
    raise ValueError('Missing verified short-bond notice coverage')
d = load_dataset(root/'data/snapshots', extended=True)
days = tuple(t for t in d.sessions if t >= min(bars['511160']))
if (len(days)!=439 or not all(t in bars['511160'] and t in d.bars['511010'] for t in days)
        or events['from']>str(days[0]) or events['through']<str(days[-1])):
    raise ValueError('Incomplete common sample')
series_by_code = {'511160':bars['511160'], '511010':d.bars['511010']}
dividends = {code:[(e.record_date,e.ex_date,e.per_share) for e in d.dividends if e.symbol==code]
             for code in series_by_code}
if extra:
    folder, = extra
    verify_bundle(folder)
    verify_bundle(folder.with_name(folder.name+'-div'))
    ten = {t:RawBar(t,**v) for t,v in parse_dayk((folder/'official_511260.body').read_text(),'511260').items()}
    for source in ('sina','sohu'):
        other = parse_prices((folder/f'{source}_511260.body').read_bytes(),source,days[-1])
        if any(ten.get(t) is None or ten[t]!=other.get(t) for t in days):
            raise ValueError('Ten-year common prices differ')
    series_by_code['511260'] = ten
    dividends['511260'] = [(date.fromisoformat(r),date.fromisoformat(e),D(a)) for r,e,a in (
        ('2025-09-22','2025-09-23','1.3600'), ('2025-12-25','2025-12-26','.8330'),
        ('2026-03-24','2026-03-25','.6711'), ('2026-06-24','2026-06-25','1.2686'),
        ('2026-09-17','2026-09-18','1.2747'))]
    if any(r not in days or e not in days for r,e,_ in dividends['511260']):
        raise ValueError('Distribution outside common calendar')

cash_rates = (D('.01'), D('.015'), D('.02'))
for term in (30,90,365):
    for code,series in series_by_code.items():
        returns,drawdowns=[],[]
        cash_wins = [0]*len(cash_rates)
        for i,start in enumerate(days):
            j=bisect_left(days,start+timedelta(days=term))
            if j==len(days): break
            peak=series[start].close
            loss=D(0)
            for t in days[i:j+1]:
                value=series[t].close+sum(a for r,e,a in dividends[code] if start<=r and e<=t)
                peak=max(peak,value)
                loss=max(loss,1-value/peak)
            returns.append(value/series[start].close-1)
            elapsed = (days[j]-start).days
            for k,rate in enumerate(cash_rates):
                cash_wins[k] += returns[-1] > rate*elapsed/365
            drawdowns.append(loss)
        print(term,code,len(returns),sum(x<0 for x in returns),*[f'{100*x:.4f}%' for x in (median(returns),min(returns),max(drawdowns))])
        print('strictly above hypothetical cash at 1%, 1.5%, 2%:',*cash_wins)
