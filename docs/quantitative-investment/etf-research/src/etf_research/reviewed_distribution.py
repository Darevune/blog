"""Explicit evidence binding, not title-based event inference."""
from datetime import date, datetime
from decimal import Decimal

from .accounting import Dividend
from .publication import inside, read, sha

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
