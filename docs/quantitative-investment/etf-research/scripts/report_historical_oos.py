"""Print the pinned historical comparison as a reproducible Markdown table."""
from collections import Counter
from decimal import Decimal
from pathlib import Path

from etf_research.baselines import SCENARIOS
from etf_research.historical_oos import historical_comparison
from etf_research.long_history import load_long_history

ARMS = ('signal', 'mixed', 'bond')


def summarize(rows, scenario, arm):
    cases = [(r['entry'], r['scenarios'][scenario][arm]) for r in rows if 'scenarios' in r]
    if not cases:
        return None
    orders = [o for _, result in cases for o in result['orders'].values()]
    failures = Counter(o['reason'] for o in orders if o['filled'] < o['requested'])
    worst_entry, worst = min(cases, key=lambda item: item[1]['terminalReturn'])
    return dict(windows=len(cases), mean=sum((x['terminalReturn'] for _, x in cases), Decimal(0))/len(cases),
                max_drawdown=max(x['maxDrawdown'] for _, x in cases), worst=worst['terminalReturn'],
                worst_entry=worst_entry, orders=len(orders), incomplete=sum(failures.values()),
                zero_fill=sum(o['filled'] == 0 for o in orders), reasons=failures)


def table(folds):
    lines = ['| 年度 | 成本 | 策略 | 同窗/候选 | 五日均值 | 最大窗内回撤 | 最差五日（入场） | 零成交/未足额/订单 |',
             '|---|---|---|---:|---:|---:|---|---:|']
    groups = [(str(f['year']), f['rows']) for f in folds]
    groups.append(('汇总', [row for _, rows in groups for row in rows]))
    names = dict(zip(ARMS, ('量价切换', '固定 50/50', '纯债'), strict=True))
    for period, rows in groups:
        for scenario in SCENARIOS:
            for arm in ARMS:
                s = summarize(rows, scenario, arm)
                if s is None:
                    lines.append(f'| {period} | {scenario} | {names[arm]} | 0/{len(rows)} | — | — | — | — |')
                    continue
                lines.append(f"| {period} | {scenario} | {names[arm]} | {s['windows']}/{len(rows)} | "
                             f"{s['mean']:+.5%} | {s['max_drawdown']:.5%} | {s['worst']:+.5%} "
                             f"({s['worst_entry']}) | {s['zero_fill']}/{s['incomplete']}/{s['orders']} |")
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    project = Path(__file__).resolve().parents[1]
    print(table(historical_comparison(load_long_history(project/'data/snapshots'))), end='')
