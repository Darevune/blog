"""Read admitted close inputs from the existing publication ledger."""
from dataclasses import replace
from datetime import date
from decimal import Decimal as D
from hashlib import sha256

from audit_official_close import audit
from etf_research.admission import load_incremental
from etf_research.observation_experiment import sleeve_inputs, total_return_levels
from etf_research.official_history import parse_dayk
from etf_research.policy_events import instant
from etf_research.publication import encoded, inside, read, sha, verify_bundle

SYMBOLS = ('510300','511010')


def admitted_operation(root, anchor, ceiling, *, require_account_binding=False, first=False,
                       covering_account_session=False):
    """Find a publication known at the cutoff for an exact target or covered valuation."""
    if covering_account_session and (anchor is None or not require_account_binding):
        raise ValueError('Covered valuation lookup requires a session and bound account evidence')
    session = str(anchor) if anchor is not None else None
    candidates = []
    for path in (root/'reports/operations').glob('*/result.json'):
        try:
            recorded = read(path)
            output = recorded.get('result') or {}
            through = output.get('as_of')
            matches = session is None or through == session
            if covering_account_session:
                prior = (recorded.get('account_before') or {}).get('as_of')
                matches = isinstance(prior,str) and isinstance(through,str) and prior < session <= through
            if (recorded['phase']=='success' and recorded['exit_code']==0
                    and output.get('status')=='published' and matches
                    and (not require_account_binding or recorded.get('account_after') is not None)):
                finished = instant(recorded['finished_at_utc'])
                if finished<=ceiling:
                    candidates.append((finished,path))
        except (OSError,ValueError,KeyError):
            continue
    if not candidates:
        return None
    _finished,path = min(candidates) if first else max(candidates)
    verify_bundle(path.parent)
    record = read(path)
    started = read(path.parent/'started.json')
    if (inside(root,record['operation'])!=path.parent
            or any(record.get(key)!=value for key,value in started.items())):
        raise ValueError('Invalid archived publication operation')
    return record,path.parent


def published_account_bundle(root, record, ceiling):
    publication = record['result']
    bundle = inside(root,publication['bundle'])
    verify_bundle(bundle)
    ready = read(bundle/'ready.json')
    pointer = ready['pointer']
    after = dict(pointer,bundle_manifest_sha256=sha(bundle/'manifest.json'))
    started = read(bundle/'started.json')
    received = instant(record['finished_at_utc'])
    if (record.get('account_after')!=after or not record.get('account_before')
            or sha256(encoded(record['account_before'])).hexdigest()!=ready['previous_pointer_sha256']
            or inside(root,pointer['bundle'])!=bundle
            or inside(root,pointer['checkpoint'])!=bundle/'forward_checkpoint.json'
            or pointer['as_of']!=publication['as_of'] or record['account_through']!=pointer['as_of']
            or record['checkpoint_sha256']!=pointer['checkpoint_sha256']
            or not instant(record['started_at_utc'])<=instant(started['created_at_shanghai'])<=received<=ceiling):
        raise ValueError('Published account bundle identity or time mismatch')
    return after,bundle,received,ready['input_sha256']


def admitted_prices(root, anchor, ceiling, *, allow_catchup=False):
    selected = admitted_operation(root,anchor,ceiling)
    if selected is None and allow_catchup:
        selected = admitted_operation(root,anchor,ceiling,require_account_binding=True,first=True,
                                      covering_account_session=True)
    if selected is None:
        return None
    record, operation = selected
    pointer,bundle,received,inputs = published_account_bundle(root,record,ceiling)
    endpoint = date.fromisoformat(pointer['as_of'])
    snaps = root/'data/snapshots'
    intake = read(bundle/'admission.json')
    prices = inside(snaps,intake['snapshot'])
    official_audit = read(bundle/'official_close.json')
    matched = [m.parent for m in snaps.glob('*/manifest.json') if sha(m)==official_audit['source_manifest_sha256']]
    if prices.parent!=snaps or len(matched)!=1:
        raise ValueError('Missing or ambiguous price snapshots')
    official = matched[0]
    manifests = [folder/'manifest.json' for folder in (prices,official)]
    if any(inputs.get(p.relative_to(root).as_posix())!=sha(p) for p in manifests):
        raise ValueError('Price snapshot differs from sealed publication')
    data, computed = load_incremental(snaps,prices.name)
    if computed!=intake or data.sessions[-1]!=endpoint or anchor not in data.sessions:
        raise ValueError('Price admission did not reproduce')
    if audit(official.name,prices.name,endpoint,snapshots=snaps)!=official_audit:
        raise ValueError('Exchange OHLC audit did not reproduce')
    if endpoint != anchor:
        for symbol in SYMBOLS:
            bars = parse_dayk((official/('sse_dayk_'+symbol+'.body')).read_text(),symbol)
            if anchor not in bars or any(getattr(data.bars[symbol][anchor],name) != value
                                         for name,value in bars[anchor].items()):
                raise ValueError('Missing or conflicting exchange daily bar for the catch-up session')
        data = replace(data,sessions=tuple(day for day in data.sessions if day<=anchor),
                       bars={symbol:{day:bar for day,bar in series.items() if day<=anchor}
                             for symbol,series in data.bars.items()},
                       dividends=tuple(event for event in data.dividends if event.announcement_date<=anchor))

    proofs = [operation/'manifest.json',bundle/'manifest.json',*manifests]
    source = dict(data=data, official=official, availableAt=received.isoformat(),
                  evidence=[dict(root='prices',path=p.relative_to(root).as_posix(),sha256=sha(p)) for p in proofs])
    if endpoint != anchor:
        source['publicationThrough'] = str(endpoint)
    return source


def establish_price_source(root, anchor, dates, ceiling):
    admitted = admitted_prices(root,anchor,ceiling)
    if admitted is None:
        return None
    data,official = admitted['data'],admitted['official']
    values = {}
    for symbol in SYMBOLS:
        official_bars = parse_dayk((official/('sse_dayk_'+symbol+'.body')).read_text(),symbol)
        if not all(day in data.bars[symbol] and day in official_bars for day in dates):
            continue
        closes = [data.bars[symbol][day].close for day in dates]
        cash = [sum((e.per_share for e in data.dividends if e.symbol==symbol and e.ex_date==day
                     and e.announcement_date<=anchor),D(0)) for day in dates[1:]]
        series = total_return_levels(closes,cash)
        values[symbol] = sleeve_inputs(series)
    return dict(values=values,availableAt=admitted['availableAt'],evidence=admitted['evidence'])
