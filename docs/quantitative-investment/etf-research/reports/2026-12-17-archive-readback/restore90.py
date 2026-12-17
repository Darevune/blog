"""Restore only the frozen 90-file release, twice per archive, outside production."""
from pathlib import Path
from tempfile import mkdtemp
from datetime import datetime, timezone
import json
import sys
from etf_research.evidence_archive import object_path, read_archive_manifest, safe_path
from etf_research.publication import read, sha

IDS = ['d1cbca5e6fbd3d1ae8a361d7e56775b123a4fc9d66f394f786de72796e7b9ae6',
       '95ac332b9fc0a15786db25e78237c0fdeac647b3270f9e44b5cfab7fbe467da1']


def run(baseline, stores):
    expected = read(baseline)['runtimeFiles']
    if len(expected) != 90 or len({s.stat().st_dev for s in stores}) != 2:
        raise ValueError('Expected two devices and 90 paths')
    target = Path(mkdtemp(prefix='etf-90-restore-'))
    rows = []
    for i, store in enumerate(stores):
        for identity in IDS:
            _, _, snapshot = read_archive_manifest(store, identity)
            output = target / str(i) / identity
            output.mkdir(parents=True)
            total = 0
            for name, digest in expected.items():
                item = snapshot['files'][name]
                if item['sha256'] != digest:
                    raise ValueError(name)
                dest = safe_path(output, name)
                dest.parent.mkdir(exist_ok=True, parents=True)
                with dest.open('xb') as f:
                    f.write(object_path(store, digest).read_bytes())
                if sha(dest) != digest or dest.stat().st_size != item['bytes']:
                    raise ValueError(name)
                total += item['bytes']
            rows.append(dict(source=i, snapshot=identity, created=snapshot['created_at_utc'],
                             storedFiles=len(snapshot['files']), restored=len(expected), bytes=total))
    print(json.dumps(dict(checked=datetime.now(timezone.utc).isoformat(),
                          baseline=read(baseline)['commit'], separateDevices=True, results=rows), indent=2))


if __name__ == '__main__':
    run(Path(sys.argv[1]), [Path(p).resolve() for p in sys.argv[2:4]])
