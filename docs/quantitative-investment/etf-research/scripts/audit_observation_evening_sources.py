"""Compare verified same-day diagnostic sources with the sealed evening timer capture."""
import argparse
from decimal import Decimal
import json
from pathlib import Path

import collect_policy_etf_day as funds
import collect_sse_research_day as market
from market_state_pilot import result
from observation_archive import open_attempt
from etf_research.evidence_archive import verify as verify_archive
from etf_research.observation_slots import OBSERVATION_LOG, POLL_TIMES, scheduled_slot, trigger_instant
from etf_research.policy_events import TZ, instant
from etf_research.publication import inside, read, sha


def request(row):
    return dict(url=row['url'], requestedAt=row['requested_at_utc'], receivedAt=row['receivedAt'],
                httpStatus=row['status'], curlExit=row['curl_exit'], responseSha256=row['sha256'])


def requests(folder):
    rows = {}
    for row in read(folder/'requests.json'):
        name = row['name']
        if name in rows:
            raise ValueError(f'Duplicate request name in source capture: {name}')
        rows[name] = row
    return rows


def value_change(before, after):
    values = [Decimal(value) for value in (before, after) if value is not None]
    if any(not value.is_finite() for value in values):
        raise ValueError('Verified source comparisons require finite values')
    if before is None and after is None:
        state = 'unknown_both'
    elif before is None:
        state = 'new_value'
    elif after is None:
        state = 'no_verified_value_in_evening_capture'
    else:
        state = 'unchanged' if values[0]==values[1] else 'value_changed'
    return dict(before=before, after=after, state=state)


def observed_json(folder, row, sql, parse):
    if market.unavailable(row):
        return None
    try:
        return parse(result(folder,row['name'],sql))
    except (ValueError, KeyError, TypeError):
        return None


def market_sources(folder, verified):
    day = verified['date'].replace('-','')
    rows = requests(folder)
    turnover = request(rows['market_'+day])
    summary = rows['margin']
    pages = [row for name,row in rows.items() if name.startswith(f'detail_{day}_')]
    return dict(checkedAt=verified['checkedAt'], status=verified['status'], issues=verified['issues'],
                turnover=dict(value=verified['turnoverCny'], **turnover),
                margin=dict(summary=dict(**request(summary), valuationDays=observed_json(
                    folder,summary,'RZRQ_HZ_INFO',lambda body: sorted(item['opDate'] for item in body['result']))),
                    detail=[dict(**request(row), page=observed_json(
                        folder,row,'RZRQ_MX_INFO',lambda body: dict(number=body['pageHelp']['pageNo'],
                            reportedRows=body['pageHelp']['total'], rowsInResponse=len(body['result']),
                            valuationDays=sorted({item['opDate'] for item in body['result']})))) for row in pages],
                    verified=verified['margin']))


def fund_sources(folder, verified):
    run = read(folder/'run.json')
    rows = requests(folder)
    day = run['date'].replace('-','')
    next_day = (run['followingDate'] or '').replace('-','')
    symbols = {}
    for row in verified['etf']:
        code = row['symbol']
        nav = 'nav_510300' if code=='510300' else 'nav_511010_'+next_day
        symbols[code] = dict(row, sharesRequest=request(rows['shares_'+day]),
                             navRequest=request(rows[nav]) if nav in rows else None)
    return symbols


def policy_sources(folder, verified):
    rows = requests(folder)
    candidates = {}
    for candidate in verified['policy']['candidates']:
        row = rows[Path(candidate['evidence']).stem]
        if candidate['sha256'] != row['sha256'] or candidate['url'] != row['url']:
            raise ValueError('Policy article does not match its captured request')
        if row['url'] in candidates:
            raise ValueError('Duplicate policy article URL')
        candidates[row['url']] = request(row)
    return candidates


def policy_changes(before, after):
    added = {url:after[url] for url in sorted(after.keys()-before.keys())}
    absent = {url:before[url] for url in sorted(before.keys()-after.keys())}
    revised, unchanged = {}, {}
    for url in sorted(before.keys() & after.keys()):
        pair = dict(before=before[url], after=after[url])
        target = unchanged if before[url]['responseSha256']==after[url]['responseSha256'] else revised
        target[url] = pair
    return dict(addedToCapture=added, absentFromCapture=absent, revised=revised, unchanged=unchanged)


def same_response(before, after):
    return (before['url'],before['responseSha256']) == (after['url'],after['responseSha256'])


def audit(baseline_sse, baseline_policy, root, store, receipt_path):
    base_market = market.verify(baseline_sse)
    base_policy = funds.verify(baseline_policy)
    config = read(root/'config/research_observation.json')
    receipt = read(receipt_path)
    folder = inside(root,receipt['attempt'])
    expected = root/OBSERVATION_LOG/'archives'/folder.parent.name/(folder.name+'.json')
    if receipt_path.resolve() != expected.resolve():
        raise ValueError('Receipt path does not match the sealed attempt')
    attempt = open_attempt(root,store,folder,config)
    if attempt is None:
        raise ValueError('The sealed evening attempt has no comparable source captures')
    record = read(folder/'result.json')
    slot = scheduled_slot(record)
    if (slot is None or slot.time()!=POLL_TIMES[-1] or str(slot.date())!=record['date']
            or record['trigger'].get('managerTimer') is None):
        raise ValueError('Expected a same-day evening attempt verified against the systemd manager')
    verified_archive = verify_archive(store,receipt['archive'])
    if len(verified_archive['files']) != receipt['files']:
        raise ValueError('Verified archive object count differs from the receipt')
    day_pair = (base_market['date'],base_market['previousDate'])
    if any((packet['date'],packet['previousDate'])!=day_pair
           for packet in (base_policy,attempt['sse'],attempt['policyEtf'])):
        raise ValueError('Compared snapshots must cover the exact same two trading dates')
    if (instant(base_market['checkedAt']) >= instant(attempt['startedAt'])
            or instant(base_policy['checkedAt']) >= instant(attempt['startedAt'])):
        raise ValueError('Both diagnostic snapshots must predate the sealed evening attempt')

    evening_sse = inside(root,record['coverage']['evidence']['sse']['path'])
    evening_policy = attempt['policyFolder']
    before_market = market_sources(baseline_sse,base_market)
    after_market = market_sources(evening_sse,attempt['sse'])
    before_funds = fund_sources(baseline_policy,base_policy)
    after_funds = fund_sources(evening_policy,attempt['policyEtf'])
    baseline_policy_urls = policy_sources(baseline_policy,base_policy)
    evening_policy_urls = policy_sources(evening_policy,attempt['policyEtf'])
    fields = ('totalShares','unitNav','estimatedNetSubscriptionCny','relativeIntensity')
    fund_comparison = {
        symbol:dict(before=before_funds[symbol], after=after_funds[symbol],
                    changes={key:value_change(before_funds[symbol][key],after_funds[symbol][key])
                             for key in fields})
        for symbol in sorted(after_funds)}
    before_turnover, after_turnover = before_market['turnover'], after_market['turnover']
    before_margin, after_margin = before_market['margin']['verified'], after_market['margin']['verified']
    timer = record['trigger']
    return dict(schemaVersion=1, day=day_pair[0], previousDay=day_pair[1], comparisonOnly=True,
                baseline=dict(sseManifestSha256=sha(baseline_sse/'manifest.json'),
                              policyEtfManifestSha256=sha(baseline_policy/'manifest.json'),
                              sseCheckedAt=base_market['checkedAt'], policyEtfCheckedAt=base_policy['checkedAt'],
                              forwardEligible=False),
                evening=dict(attempt=receipt['attempt'], phase=receipt['phase'],
                             invocationId=timer['invocationId'], scheduledAt=slot.isoformat(),
                             timerTriggeredAt=trigger_instant(timer['managerTimer']['lastTriggerUsec']).astimezone(TZ).isoformat(),
                             startedAt=record['startedAt'], finishedAt=record['finishedAt'],
                             archiveCreatedAt=receipt['archiveCreatedAt'], archiveVerifiedAt=attempt['readyAt'],
                             receiptSha256=sha(receipt_path), archiveSha256=receipt['archive'],
                             evidence=record['coverage']['evidence'], forwardEligible=receipt['forwardEligible']),
                market=dict(before=before_market, after=after_market,
                            turnover=dict(**value_change(before_turnover['value'],after_turnover['value']),
                                          sameResponseBytes=same_response(before_turnover,after_turnover)),
                            financingBuyShare=value_change((before_margin or {}).get('financingBuyShare'),
                                                           (after_margin or {}).get('financingBuyShare'))),
                etf=fund_comparison,
                policy=dict(beforeStatus=base_policy['policy']['status'],
                            afterStatus=attempt['policyEtf']['policy']['status'],
                            beforeIssues=base_policy['policy']['issues'],
                            afterIssues=attempt['policyEtf']['policy']['issues'],
                            **policy_changes(baseline_policy_urls,evening_policy_urls)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline-sse', required=True, type=Path)
    parser.add_argument('--baseline-policy-etf', required=True, type=Path)
    parser.add_argument('--observation-root', required=True, type=Path)
    parser.add_argument('--archive-store', required=True, type=Path)
    parser.add_argument('--receipt', required=True, type=Path)
    args = parser.parse_args()
    root = args.observation_root.resolve()
    receipt = inside(root,args.receipt) if not args.receipt.is_absolute() else args.receipt
    report = audit(args.baseline_sse,args.baseline_policy_etf,root,args.archive_store.resolve(),receipt)
    print(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2))


if __name__=='__main__':
    main()
