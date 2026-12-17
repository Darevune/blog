"""Reconcile three captured packets, without approving a price or event."""
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from etf_research.notice_workflow import canonical, read, validate_decision
from etf_research.reviewed_catalog import accepted_catalog_changes, DECISION_FILE

PACKETS = {
    '171002-d197876e': '47d81ce4a4e130a64662d70c79093e021f789f57bc1415b5af659d77b2256cf2',
    '171207-2fedc856': '16a2a8a64e5bbf033ad563011db2ee0efa6e973314e32999c90a38a133884138',
    '171412-b99d31b9': 'd7b1dadc2be352f7999d53b391fedb64d0541d5e39b4ffab09a08b002c437867',
}
NEW = 'b4a69953eb525a328300da47aebd641fe362150b4d9faa4b5f2cc270436463fd'


def check(key, packet):
    digest = sha256(canonical({k: v for k, v in packet.items() if k != 'packet_sha256'}).encode()).hexdigest()
    if digest != PACKETS[key] or digest != packet['packet_sha256']:
        raise ValueError('packet changed')
    changes = packet['changes']
    old = accepted_catalog_changes(ROOT, changes)
    pending = [c for c in changes if c['change_id'] not in old]
    if len(set(old)) != 2 or len(changes) != 3 or len(pending) != 1 or pending[0]['change_id'] != NEW:
        raise ValueError('unexpected catalog delta')
    folder = 'data/snapshots/20261217T124448Z-511010/'
    meta = read(ROOT / folder / 'manifest.json')
    if pending[0]['official_url'] != meta['url']:
        raise ValueError('source differs')
    reviews = read(ROOT / DECISION_FILE)['decision']['reviews'] + [dict(
        change_id=NEW, conclusion='requires_event_or_rule_update', full_text_checked=True,
        rationale='每份现金分红1.1084元，登记、除息及支付分日，不能按无影响放行。',
        effective_dates=['2026-12-21', '2026-12-22', '2026-12-25'],
        evidence=[dict(path=folder+'notice.pdf', sha256=meta['sha256'], locator='第1节分红方案、第2节登记除息发放、第3节划付')])]
    return validate_decision(ROOT, packet, dict(packet_sha256=digest, reviews=reviews))


if __name__ == '__main__':
    for key in PACKETS:
        packet = read(HERE / (key+'.json'))
        print(key, [r['conclusion'] for r in check(key, packet)])
        try:
            check(key, dict(packet, changes=packet['changes'][:-1]))
        except ValueError as exc:
            if str(exc) != 'packet changed':
                raise
        else:
            raise RuntimeError('missing notice accepted')
