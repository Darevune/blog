"""Explicit evidence binding, not title-based event inference."""
from datetime import date, datetime
from decimal import Decimal

from .accounting import Dividend
from .publication import inside, read, sha, verify_bundle

NOTICE = 'b4a69953eb525a328300da47aebd641fe362150b4d9faa4b5f2cc270436463fd'
EVENT = Dividend('511010', date(2026, 12, 17), date(2026, 12, 21), date(2026, 12, 22),
                 date(2026, 12, 25), Decimal('1.1084'))
AVAILABLE = datetime.fromisoformat('2026-12-17T12:56:08.257521+00:00')
SOURCES = {
    '20261217T124448Z-511010': ('notice.pdf', '9252dd76110b465d09b43aee9592a25874baacf2b3a04d9fcadd7c2202340925'),
    '20261217T125608Z-511010-fhsp': ('response.body', 'd9f9f803f7bec5a3932800648ceb60e12772455bcb3cf3157116f01e8b7427e8'),
}


def proof(root):
    paths = []
    for folder, (body, digest) in SOURCES.items():
        prefix = 'data/snapshots/' + folder + '/'
        manifest = inside(root, prefix + 'manifest.json')
        response = inside(root, prefix + body)
        if sha(manifest) != digest or sha(response) != read(manifest)['sha256']:
            raise ValueError('Reviewed distribution evidence changed')
        paths.extend((manifest, response))
    return paths


def bind(root, through, now, ids, dividends):
    if through < EVENT.announcement_date:
        if NOTICE in ids:
            raise ValueError('Premature distribution')
        return ()
    if now < AVAILABLE or ids.count(NOTICE) != 1:
        raise ValueError('Distribution evidence not yet available, withdrawn or revised')
    if any(e.key == EVENT.key for e in dividends):
        raise ValueError('Duplicate distribution')
    proof(root)
    return (EVENT,)


def published(root):
    """A prepared or failed daily run cannot clear outstanding review packets."""
    pointer = inside(root, 'config/active_run.json')
    if not pointer.is_file():
        return False
    active = read(pointer)
    if not active.get('bundle') or date.fromisoformat(active['as_of']) < EVENT.announcement_date:
        return False
    folder = inside(root, active['bundle'])
    verify_bundle(folder)
    if sha(folder/'manifest.json') != active['bundle_manifest_sha256']:
        raise ValueError('Distribution publication manifest changed')
    ready = read(folder/'ready.json')
    if dict(ready['pointer'], bundle_manifest_sha256=active['bundle_manifest_sha256']) != active:
        raise ValueError('Distribution pointer differs from sealed publication')
    audit = read(folder/'admission.json')
    if (audit.get('reviewed_distribution') != NOTICE or audit.get('through') != active['as_of']
            or audit.get('reviewed_notice_ids', []).count(NOTICE) != 1):
        return False
    for path in proof(root):
        if ready['input_sha256'].get(path.relative_to(root.resolve()).as_posix()) != sha(path):
            raise ValueError('Published distribution inputs differ')
    return True
