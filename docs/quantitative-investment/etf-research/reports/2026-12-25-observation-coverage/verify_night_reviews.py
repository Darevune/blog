"""Read-only audit of the 2026-12-25 scheduled export and independent backup."""
import json
import subprocess
from datetime import date, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from audit_night_backup import receipt_coverage, verify_review_interval
from audit_observation_night_release import BACKUP, SERVICE, original_job, verify_night_jobs
from etf_research.evidence_archive import object_path, read_archive_manifest, safe_path
from etf_research.policy_events import TZ, instant
from etf_research.publication import read, sha
from pack_observation_evidence import review_files
from run_observation_export import verify_batch

DAY = date(2026, 12, 25)
REVIEWS = tuple(f'reports/research-policy-reviews/{item}/receipt.json' for item in (
    '2026-12-25-20261211T114000Z-13b8fbfd', '2026-12-25-20261219T002501Z-f3588376'))


def journal(unit):
    end = min(datetime.now(TZ), datetime.fromisoformat(f'{DAY}T22:30:00+08:00'))
    data = subprocess.check_output(['journalctl', '--user', '-u', unit, '--since', f'{DAY} 22:20:00',
                                    '--until', end.isoformat(sep=' ', timespec='microseconds')[:-6],
                                    '--all', '-o', 'json', '--no-pager'], text=True)
    return [json.loads(line) for line in data.splitlines()]


def audit(root, spool, store):
    export_log, backup_log = journal(SERVICE), journal(BACKUP)
    job = original_job(SERVICE, export_log)
    batch = safe_path(spool, 'batches/'+job['summary']['latest']['batchId'])
    receipt = read(batch/'receipt.json')
    jobs = verify_night_jobs(DAY, export_log, backup_log, receipt)
    pack = batch/'pack'
    verify_batch(pack, receipt)
    if sha(pack/'manifest.json') != receipt['packManifestSha256']:
        raise ValueError('Export manifest disagrees with its original receipt')
    summary = jobs['backup']['summary']
    _, _, manifest = read_archive_manifest(store, summary['snapshot'])

    def object_for(name):
        row = manifest['files'][name]
        path = object_path(store, row['sha256'])
        if path.stat().st_size != row['bytes'] or sha(path) != row['sha256']:
            raise ValueError('Backup object differs from manifest: '+name)
        return path

    prefix = f"exports/batches/{receipt['batchId']}/"
    actual = {p.relative_to(batch).as_posix(): p for p in batch.rglob('*') if p.is_file()}
    if {key.removeprefix(prefix) for key in manifest['files'] if key.startswith(prefix)} != actual.keys():
        raise ValueError('Backup copy of the original batch has a different file inventory')
    for name, path in actual.items():
        if sha(object_for(prefix+name)) != sha(path):
            raise ValueError('Original batch and backup differ: '+name)
    indexes = ['seed/index.json', *sorted(k for k in manifest['files']
                 if k.startswith('exports/batches/') and k.endswith('/pack/index.json'))]
    packets = [read(object_for(name)) for name in indexes]
    if indexes[-1] != prefix+'pack/index.json' or instant(packets[-1]['asOf']) != instant(receipt['asOf']):
        raise ValueError('Backup export chain does not end at the original export cutoff')
    live = read(object_for('live-pack/index.json'))
    if instant(live['asOf']) != instant(summary['cutoff']):
        raise ValueError('Backup live index cutoff disagrees with the original log')
    coverage = receipt_coverage(dict(asOf=packets[-1]['asOf'],
                                     receipts=[row for p in packets for row in p['receipts']]), live)
    if coverage['readyButAbsentFromExport']:
        raise ValueError('Backup has pre-cutoff receipts absent from the export chain')
    with TemporaryDirectory(prefix='etf-night-reviews-', dir='/tmp') as temp:
        mirror = Path(temp)
        for name in REVIEWS:
            for member in (name, *review_files(root, name)):
                target = safe_path(mirror, member)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(object_for('live-pack/receipts/'+member).read_bytes())
        reviews = verify_review_interval(root, pack, mirror, REVIEWS)
    return dict(batchId=receipt['batchId'], exportActivatedAt=jobs['activatedAt'],
                exportFinishedAt=jobs['export']['finishedAt'], backupFinishedAt=jobs['backup']['finishedAt'],
                packManifestSha256=receipt['packManifestSha256'], backupSnapshot=summary['snapshot'],
                checkedBatchFiles=len(actual), coverage=coverage, reviews=reviews)


if __name__ == '__main__':
    home = Path.home()
    print(json.dumps(audit(home/'projects/etf-research-observation',
                           home/'projects/etf-research-observation-exports',
                           home/'.local/share/etf-research-recovery/independent-archive'), indent=2))
