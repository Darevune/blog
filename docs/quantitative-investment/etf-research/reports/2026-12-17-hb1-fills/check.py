"""Diagnose HB1 without selecting new execution parameters or rewriting fills."""
import csv, sys, json
from decimal import Decimal as D, ROUND_CEILING
from datetime import date
from pathlib import Path
from collections import Counter
from statistics import median

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/'src'))
from etf_research.data import load_dataset


def hit(r):
    return D(r['annual'])>=D('.04') and D(r['dd'])<=D('.15')


def check():
    data = load_dataset(ROOT/'data/snapshots',extended=True)
    with (HERE.parent/'2026-12-17-hb1/windows.csv').open(encoding='utf8') as f:
        rows = [r for r in csv.DictReader(f) if r['term']=='3' and r['group'] in ('basket_50_bond','basket_50_cash')]
    pairs = {(r['start'],r['group']):r for r in rows}
    if len(pairs)!=len(rows) or len(rows)!=880:
        raise ValueError('pair count')
    result, reasons, gaps = {},Counter(),[]
    for (day,key),r in pairs.items():
        if key!='basket_50_bond':
            continue
        c = pairs[day,'basket_50_cash']
        if (r['entry'],r['end'],r['orders'].rsplit(';',1)[0])!=(c['entry'],c['end'],c['orders']):
            raise ValueError('nonidentical stock leg')
        b = data.bars['511010'][date.fromisoformat(r['entry'])]
        fill = (b.open*D('1.0005')).quantize(D('.001'),rounding=ROUND_CEILING)
        missing = '511010:range' in r['miss'].split(';')
        if missing != (fill>b.high or b.low==b.high):
            raise ValueError('range check')
        if missing:
            reasons['flat' if b.low==b.high else 'aboveHigh'] += 1
            gaps.append(fill-b.high)
            if any(c[k]!=r[k] for k in ('equity','annual','dd')):
                raise ValueError('cash fallback changed returns')
        bucket = 'bondMiss' if missing else ('stockMiss' if c['miss'] else 'allFilled')
        tally = result.setdefault(bucket,Counter())
        tally.update(n=1,bondHit=int(hit(r)),cashHit=int(hit(c)),gained=int(hit(r) and not hit(c)),
                     lost=int(hit(c) and not hit(r)),higherDD=int(D(r['dd'])>D(c['dd'])),
                     lowerAnnual=int(D(r['annual'])<D(c['annual'])))
    return dict(buckets=result,rangeReasons=reasons,medianExcess=str(median(gaps)),maxExcess=str(max(gaps)))


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
