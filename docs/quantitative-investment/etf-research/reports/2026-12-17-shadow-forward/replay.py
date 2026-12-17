"""Read-only fixture for the 2026-12-16 active checkpoint. Never publish."""
import json
from dataclasses import replace
from datetime import date
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from etf_research.accounting import Dividend
from etf_research.admission import load_incremental
from etf_research.catalog_changes import CatalogChanged
from etf_research.forward import advance
from etf_research.notice_workflow import validate_packet
from etf_research.publication import read, sha, inside, verify_bundle
from etf_research.reviewed_catalog import accepted_catalog_changes
from audit_official_close import audit
from run_daily import reconcile

ROOT = Path.cwd()
NEW = 'b4a69953eb525a328300da47aebd641fe362150b4d9faa4b5f2cc270436463fd'
EVENT = Dividend('511010', date(2026,12,17), date(2026,12,21), date(2026,12,22),
                 date(2026,12,25), Decimal('1.1084'))


def require(test, message):
    if not test:
        raise ValueError(message)


def shadow(root, changes):
    if [c['change_id'] for c in changes] == [NEW]:
        return [NEW]
    return accepted_catalog_changes(root, changes)


def replay(key, previous):
    run = '20261217T' + key
    packet = read(ROOT / 'reports/daily' / run / 'notice_review/packet.json')
    validate_packet(ROOT, packet)
    snapshots = ROOT / 'data/snapshots'
    candidate = run + '-prices'
    try:
        load_incremental(snapshots, candidate)
    except CatalogChanged as exc:
        require([c['change_id'] for c in exc.changes] == [NEW], 'different blocking changes')
    else:
        raise ValueError('original gate changed')
    # The isolated process models only this exact delta. No on-disk edits.
    with patch('etf_research.reviewed_catalog.accepted_catalog_changes', shadow):
        raw, report = load_incremental(snapshots, candidate)
        official = audit(run+'-official', candidate, EVENT.announcement_date)
    require(NEW in report['reviewed_notice_ids'], 'missing notice')
    require(EVENT.key not in {e.key for e in raw.dividends}, 'duplicate event')
    data = replace(raw, dividends=tuple(raw.dividends)+(EVENT,))
    state = advance(data, previous)
    require(state['as_of']=='2026-12-17' and len(state['portfolios'])==18, 'scope')
    require(state['portfolios']==advance(raw, previous)['portfolios'], 'premature effect')
    require(state['forward_sessions']==previous['forward_sessions']+1, 'gap')
    require(set(previous['portfolios'])==set(state['portfolios']), 'account change')
    counts = reconcile(data, previous, state)
    return dict(run=run, packet=packet['packet_sha256'], official=official['source_manifest_sha256'],
                compared={s:v['compared_days'] for s,v in official['symbols'].items()},
                checkpoint=state['checkpoint_sha256'], days=state['forward_sessions'], checks=counts)


def main():
    pointer = ROOT / 'config/active_run.json'
    before = sha(pointer)
    active = read(pointer)
    bundle = inside(ROOT, active['bundle'])
    verify_bundle(bundle)
    require(sha(bundle/'manifest.json') == active['bundle_manifest_sha256'], 'bundle')
    previous = read(inside(ROOT, active['checkpoint']))
    require(previous['checkpoint_sha256']==active['checkpoint_sha256'] and
            previous['as_of']==active['as_of']=='2026-12-16', 'wrong starting point')
    rows = [replay(key, previous) for key in ('171002-d197876e','171207-2fedc856','171412-b99d31b9')]
    require(len({r['checkpoint'] for r in rows})==1, 'different results')
    require(sha(pointer)==before, 'active pointer changed')
    print(json.dumps(dict(shadowOnly=True, previous=previous['checkpoint_sha256'], runs=rows), indent=2))


if __name__=='__main__':
    main()
