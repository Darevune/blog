"""Reconcile the published nightly batch, its scheduled backup and earlier evidence."""
from datetime import datetime, time, timedelta
import json
from pathlib import Path
from zipfile import ZipFile

from observation_label_run_audit import journal_time
from run_observation_export import SERVICE, TIMER
from etf_research.forward_timer import confirmed_service_activation
from etf_research.policy_events import TZ, instant
from etf_research.publication import read, sha


BACKUP = 'etf-research-independent-backup.service'
INTERIM = ('2026-12-09-fourth-formal-label','2026-12-09-assessment-progress',
           '2026-12-09-calendar-poll-continuity')


def original_job(service, journal):
    starts, terminal, summaries = [], [], []
    for entry in journal:
        logged = journal_time(entry)
        if entry.get('USER_UNIT')==service and entry.get('JOB_TYPE')=='start':
            if 'JOB_RESULT' in entry:
                terminal.append((logged,entry['JOB_RESULT'],entry.get('USER_INVOCATION_ID'),entry.get('_BOOT_ID')))
            else:
                starts.append((logged,entry.get('USER_INVOCATION_ID'),entry.get('_BOOT_ID')))
        message = entry.get('MESSAGE','')
        if (entry.get('_SYSTEMD_USER_UNIT')==service and entry.get('_TRANSPORT')=='stdout'
                and isinstance(message,str) and message.startswith('{')):
            summaries.append((logged,entry['_SYSTEMD_INVOCATION_ID'],entry.get('_BOOT_ID'),json.loads(message)))
    if len(starts)!=1 or len(terminal)!=1 or len(summaries)!=1:
        raise ValueError(f'Expected one complete invocation of {service}')
    logged, invocation, boot, summary = summaries[0]
    started, start_id, start_boot = starts[0]
    finished, state, finish_id, finish_boot = terminal[0]
    if not invocation or not boot or (start_id, start_boot) != (invocation, boot) or (finish_id, finish_boot) != (invocation, boot):
        raise ValueError(f'Original {service} journal rows do not bind the same invocation and boot')
    if state!='done' or not started <= logged <= finished:
        raise ValueError(f'Original {service} invocation did not complete successfully')
    return dict(invocationId=invocation,bootId=boot,startedAt=started.isoformat(),loggedAt=logged.isoformat(),
                finishedAt=finished.isoformat(),result=state,summary=summary)


def verify_night_jobs(day, export_journal, backup_journal, receipt):
    export, backup = (original_job(unit,journal) for unit,journal in (
        (SERVICE,export_journal),(BACKUP,backup_journal)))
    exported, copied = export['summary'],backup['summary']
    archived, observed = map(instant,(receipt['sealedAt'],receipt['asOf']))
    activation = confirmed_service_activation(receipt['trigger'],export['invocationId'],receipt['asOf'],
                                              timer=TIMER,service=SERVICE,checked_through=receipt['sealedAt'])
    slot = datetime.combine(day,time(22,20),TZ)
    if (activation is None or not slot <= activation < slot+timedelta(minutes=1)
            or not activation <= observed <= archived <= instant(export['loggedAt'])
            or exported['status']!='sealed' or exported['latest']!=receipt):
        raise ValueError('Night batch differs from the original scheduled export')
    if (backup['bootId']!=export['bootId'] or backup['invocationId']==export['invocationId']
            or copied['exportTrigger']!=dict(unit=SERVICE,invocationId=export['invocationId'],batchId=receipt['batchId'])
            or copied['nightExports']['manifestSha256']!=receipt['packManifestSha256']
            or instant(copied['nightExports']['through'])!=observed
            or not instant(export['finishedAt']) <= instant(backup['startedAt'])
            <= instant(copied['cutoff']) <= instant(backup['loggedAt'])):
        raise ValueError('The backup is not bound to the successful night export')
    return dict(activatedAt=activation.isoformat(), export=export, backup=backup)


def interim_receipt_audit(project, pack, receipt):
    """Require exact identity for evidence that has already been audited that evening."""
    index = {row['receipt']:row for row in read(pack/'index.json')['receipts']}
    reached = instant(receipt['after'])
    expected = set()
    reports = []
    for name in INTERIM:
        folder=project/'reports'/name
        capture=read(folder/'capture.json')
        package=folder/'evidence.zip'
        if sha(package)!=capture['zipSha256'] or instant(capture['pack']['after'])!=reached:
            raise ValueError('Earlier proof does not continue the nighttime cutoff')
        with ZipFile(package) as source:
            earlier = json.loads(source.read('index.json'))
        reached = instant(earlier['asOf'])
        if reached!=instant(capture['pack']['asOf']) or reached>instant(receipt['asOf']):
            raise ValueError('Earlier proof ends outside of the night batch')
        paths = [row['receipt'] for row in earlier['receipts']]
        if expected.intersection(paths) or any(index.get(row['receipt'])!=row for row in earlier['receipts']):
            raise ValueError('Night batch omits or changes a previously verified receipt')
        expected.update(paths)
        reports.append(dict(report=name, cutoff=earlier['asOf'], matchedReceipts=len(paths)))
    extra = [index[name] for name in sorted(index.keys()-expected)]
    return dict(reports=reports, matchedReceipts=len(expected), additionalReceipts=extra)


def matching_files(expected, actual):
    """Verify every public recovery file against the corresponding recovered backup file."""
    count = 0
    for path in sorted(expected.rglob('*')):
        if path.is_file():
            restored = actual/path.relative_to(expected)
            if not restored.is_file() or sha(path)!=sha(restored):
                raise ValueError(f'Backup recovery differs from public evidence at {path.relative_to(expected)}')
            count += 1
    return count
