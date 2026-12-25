"""Read-only coverage preflight; does not certify object restoration."""
import argparse
import json
from pathlib import Path

from etf_research.evidence_archive import read_archive_manifest


def expected_paths(packages):
    paths = {}
    for package in packages:
        evidence = json.loads((package/'preparation.json').read_bytes())
        if evidence['status'] != 'prepared':
            raise ValueError('Expected a prepared review')
        for field in ('baselineFileSha256', 'fileSha256'):
            for path, digest in evidence[field].items():
                if paths.setdefault(path, digest) != digest:
                    raise ValueError('Conflicting dependency: '+path)
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot')
    parser.add_argument('primary', type=Path)
    parser.add_argument('mirror', type=Path)
    parser.add_argument('packages', type=Path, nargs='+')
    args = parser.parse_args()
    if args.primary.stat().st_dev == args.mirror.stat().st_dev:
        raise ValueError('Archives are not on different filesystems')
    _, blob, manifest = read_archive_manifest(args.primary,args.snapshot)
    _, other, _ = read_archive_manifest(args.mirror,args.snapshot)
    if blob != other:
        raise ValueError('Archive manifests differ')
    expected = expected_paths(args.packages)
    files = manifest['files']
    missing = sorted(expected.keys()-files.keys())
    changed = sorted(k for k in expected.keys() & files.keys() if files[k]['sha256']!=expected[k])
    print(json.dumps(dict(snapshot=args.snapshot,expected=len(expected),missing=missing,changed=changed),indent=2))
    return 1 if missing or changed else 0


if __name__=='__main__':
    raise SystemExit(main())
