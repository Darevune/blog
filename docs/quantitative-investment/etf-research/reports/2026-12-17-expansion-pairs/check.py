"""Summarize the existing scheduled receipt verifier at an explicit cutoff."""
from datetime import date, datetime, timezone
from pathlib import Path
import json
import sys


def collect(root, now):
    from prepare_etf_expansion_receipts import day_receipts, session_view
    rows = []
    for d in (11, 14, 15, 16, 17):
        day = date(2026, 12, d)
        base, attempts, _ = day_receipts(root, day, now)
        evidence = session_view(root, day, attempts, now)['evidence']
        close = base['comparisons']['close']
        missing = sorted(k for k,v in evidence['funds'].items() if not v['scheduledPrice'])
        rows.append(dict(day=str(day), pair=base['completeScheduledPair'], phases=base['phases'],
                         manifests={k:v['receiptManifestSha256'] for k,v in base['comparisons'].items()},
                         price=close['priceAgreement'], volume=close['volumeAgreement'],
                         catalogs=close['verifiedCatalogs'], missingScheduledPrice=missing,
                         reconciled=evidence['reconciledPrices'], admission=evidence['allAdmission']))
    return dict(asOf=now.isoformat(), days=rows)


def verify(data):
    from collections import Counter
    rows = data['days']
    if [r['day'] for r in rows] != ['2026-12-'+str(n) for n in (11,14,15,16,17)]:
        raise ValueError('session sequence changed')
    seen = set()
    for r in rows:
        captured = {k for k,v in r['phases'].items() if v['state']=='captured'}
        if captured != set(r['manifests']) or r['pair'] != (captured=={'close','register'}):
            raise ValueError('inconsistent receipts')
        for k in captured:
            ident = r['phases'][k]['receipt']
            if ident in seen or datetime.fromisoformat(r['phases'][k]['readyAt']) > datetime.fromisoformat(data['asOf']):
                raise ValueError('duplicate or future receipt')
            seen.add(ident)
        if r['price']+len(set(r['missingScheduledPrice'])) != 12:
            raise ValueError('price count')
    return dict(pairs=sum(r['pair'] for r in rows), receipts=len(seen), prices=sum(r['price'] for r in rows),
                reconciled=sum(r['reconciled'] for r in rows), gaps=Counter(k for r in rows for k in r['missingScheduledPrice']))


if __name__ == '__main__':
    if len(sys.argv)==1:
        print(verify(json.loads(Path(__file__).with_name('receipts.json').read_bytes())))
    else:
        cutoff = datetime.now(timezone.utc) if sys.argv[1]=='now' else datetime.fromisoformat(sys.argv[1])
        data = collect(Path.cwd(), cutoff)
        verify(data)
        print(json.dumps(data, indent=2))
