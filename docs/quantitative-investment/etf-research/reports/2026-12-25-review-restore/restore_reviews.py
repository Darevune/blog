"""Recover each cumulative review from each disk into an independent directory."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_coverage import expected_paths, read_archive_manifest
from prepare_etf_expansion_receipts import verify_package

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'2026-12-12-next-worst-workbench'))
from previous_archive_gate import restore_paths


def run(snapshot, primary, mirror, packages):
    if not packages:
        raise ValueError('Expected at least one review package')
    for period, package in enumerate(packages, 1):
        evidence = json.loads((package/'preparation.json').read_bytes())
        if type(evidence.get('period')) is not int or evidence['period'] != period:
            raise ValueError(f'Expected period {period} before any restoration')
    if primary.stat().st_dev == mirror.stat().st_dev:
        raise ValueError('Archives share a filesystem')
    _, first, manifest = read_archive_manifest(primary, snapshot)
    _, second, _ = read_archive_manifest(mirror, snapshot)
    if first != second:
        raise ValueError('Manifest bytes differ')
    expected = expected_paths(packages)
    if any(manifest['files'].get(k, {}).get('sha256') != v for k,v in expected.items()):
        raise ValueError('Cumulative review dependencies not covered by archive')
    for label, store in [('primary',primary),('mirror',mirror)]:
        for i, package in enumerate(packages,1):
            paths = expected_paths(packages[:i])
            with TemporaryDirectory(prefix='review-recovery-') as tmp:
                root = Path(tmp)
                digest, _, count = restore_paths(store,root,snapshot,paths)
                result = verify_package(root,package,datetime.now(timezone.utc))
                if result['status'] != 'verified' or result['period'] != i or result['baselineStatus'] != 'files_verified':
                    raise ValueError('Unexpected review identity or baseline status')
                print(json.dumps(dict(disk=label, manifest=digest, restored=count, **result)),flush=True)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot')
    p.add_argument('primary',type=Path)
    p.add_argument('mirror',type=Path)
    p.add_argument('packages',type=Path,nargs='+')
    run(**vars(p.parse_args()))
