"""Restore the scheduled night backup and reconcile it with the GitHub evidence chain."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from observation_label_run_audit import read_journal
from pack_observation_evidence import receipt_ready, review_files
from etf_research.evidence_archive import safe_path
from etf_research.policy_events import TZ, instant
from etf_research.publication import read, sha


def receipt_coverage(public, backup):
    cutoff = instant(public['asOf'])
    backup_cutoff = instant(backup['asOf'])
    if cutoff > backup_cutoff:
        raise ValueError('The recovered evidence cutoff precedes the public export')

    def index(packet, as_of):
        rows = {}
        for row in packet['receipts']:
            name = row['receipt']
            if name in rows:
                raise ValueError('Duplicate receipt in evidence index: ' + name)
            if instant(row['verifiedAt']) > as_of:
                raise ValueError('Receipt verified after its evidence cutoff: ' + name)
            rows[name] = row
        return rows

    expected = index(public, cutoff)
    actual = index(backup, backup_cutoff)
    if any(actual.get(name) != row for name, row in expected.items()):
        raise ValueError('The recovered receipt index differs from the public export')
    extra = [actual[name] for name in sorted(actual.keys() - expected.keys())]
    return dict(matchingReceipts=len(expected),
                readyButAbsentFromExport=[row for row in extra if instant(row['verifiedAt']) <= cutoff],
                readyAfterExportCutoff=[row for row in extra if instant(row['verifiedAt']) > cutoff])


def recovered_source_states(ledger, index):
    observations, labels = Counter(), Counter()
    for row in index['receipts']:
        if row['kind'] == 'observation':
            observations[read(safe_path(ledger, row['receipt']))['phase']] += 1
        elif row['kind'] == 'labels':
            labels[read(safe_path(ledger, row['receipt']))['status']] += 1
    return dict(observationPhases=dict(sorted(observations.items())), labelStatuses=dict(sorted(labels.items())))


def verify_night_reviews(source, exported, backed_up, names):
    """Verify the original and both copies, including the sealed review body."""
    result = {}
    for name in names:
        if name in result:
            raise ValueError('Duplicate requested policy review: ' + name)
        files = [name, *review_files(source, name)]
        for copy in (exported, backed_up):
            if review_files(copy, name) != files[1:] or any(
                    sha(safe_path(source, path)) != sha(safe_path(copy, path)) for path in files):
                raise ValueError('Night policy review bytes differ: ' + name)
        result[name] = sha(safe_path(source, files[1]))
    return result


def verify_review_interval(source, pack, backed_up, names):
    """Require each nominated review to be indexed in this particular export."""
    index = read(pack/'index.json')
    lower = instant(index['after']) if index['after'] is not None else None
    upper = instant(index['asOf'])
    names = tuple(names)
    for name in names:
        path = safe_path(source, name)
        ready = receipt_ready('policy_review', read(path))
        rows = [row for row in index['receipts'] if row['receipt'] == name]
        if (len(rows) != 1 or ready > upper or (lower is not None and ready <= lower)
                or rows[0]['kind'] != 'policy_review' or rows[0]['archive'] is not None
                or instant(rows[0]['verifiedAt']) != ready or rows[0]['sha256'] != sha(path)):
            raise ValueError('Required policy review not bound to the export interval: ' + name)
    return verify_night_reviews(source, pack/'receipts', backed_up, names)


def reconcile(project, store, observed, export_journal, backup_journal, *, manifest=None):
    from audit_observation_night_release import matching_files, verify_night_jobs
    from audit_observation_repository import audit
    from backup_independent_observations import recover
    from observation_public_readback import public_readback_selection

    readback, catalog = public_readback_selection(project, observed)
    if catalog is None or not catalog['batches']:
        raise ValueError('No scheduled public batch with a verified GitHub read-back at the requested time')
    published = catalog['batches'][-1]
    receipt = read(safe_path(project, published['receipt']))
    if manifest is not None and receipt['packManifestSha256'] != manifest:
        raise ValueError('The verified GitHub read-back selected a different batch manifest')
    day = instant(receipt['asOf']).astimezone(TZ).date()
    jobs = verify_night_jobs(day, export_journal, backup_journal, receipt)
    original = jobs['backup']['summary']
    with TemporaryDirectory(prefix='etf-night-backup-audit-') as directory:
        workspace = Path(directory)
        public, backup = workspace/'public', workspace/'backup'
        published_chain = audit(project, catalog, destination=public)
        recovered = recover(store, original['snapshot'], backup)
        for field in ('snapshot', 'cutoff', 'nightExports', 'nightReceiptCoverage', 'exportTrigger'):
            if recovered[field] != original[field]:
                raise ValueError(f'Recovered backup differs from the original systemd result: {field}')
        public_index = read(public/'pack/index.json')
        backup_index = read(backup/'live-pack/index.json')
        coverage = receipt_coverage(public_index, backup_index)
        files = dict(ledger=matching_files(public/'ledger',backup/'ledger'),
                     archive=matching_files(public/'pack/archive',backup/'live-pack/archive'))
        sources = recovered_source_states(backup/'ledger', backup_index)
        reviews = verify_night_reviews(public/'ledger', public/'pack/receipts', backup/'ledger',
                                       (row['receipt'] for row in public_index['receipts']
                                        if row['kind'] == 'policy_review'))
    return dict(schemaVersion=1, status='night_export_missing_ready_receipts' if coverage['readyButAbsentFromExport'] else 'verified',
                asOf=observed.isoformat(), publication=readback, batchId=published['batchId'],
                scheduledExportAt=jobs['activatedAt'], backupInvocation=jobs['backup']['invocationId'],
                backupFinishedAt=jobs['backup']['finishedAt'],
                publishedThrough=published_chain['publishedThrough'], recovered=recovered,
                 matchedPublicFiles=files, receiptCoverage=coverage, sourceStates=sources,
                 matchedPolicyReviewManifests=reviews)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--backup-store', type=Path, required=True)
    parser.add_argument('--export-journal', type=Path, required=True, help='Journal for the original exporter invocation')
    parser.add_argument('--backup-journal', type=Path, required=True, help='Journal for its associated backup invocation')
    parser.add_argument('--as-of', type=instant, required=True, help='Select the GitHub evidence visible at this time')
    parser.add_argument('--manifest', help='Require this exact manifest at the selected read-back time')
    args = parser.parse_args()
    if args.as_of > datetime.now(timezone.utc):
        parser.error('The evidence cutoff cannot be in the future')
    try:
        proof = reconcile(args.project.resolve(), args.backup_store.resolve(), args.as_of,
                          read_journal(args.export_journal), read_journal(args.backup_journal), manifest=args.manifest)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, str(error)+'\n')
    print(json.dumps(proof, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if proof['status'] == 'verified' else 2


if __name__ == '__main__':
    raise SystemExit(main())
