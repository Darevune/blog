"""Explain night-export label gaps using the original systemd journal."""
from datetime import datetime, time, timedelta, timezone
import json
from pathlib import Path
import re

from etf_research.policy_events import TZ, instant
from etf_research.publication import inside
from seal_observation_labels import SERVICE, verified_label, verified_label_clock


INVOCATION = re.compile(r'[0-9a-f]{32}')
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def journal_time(entry):
    return EPOCH + timedelta(microseconds=int(entry['__REALTIME_TIMESTAMP']))


def result_key(record):
    return record['entryDay'], record['archiveSha256'], record['status'], instant(record['archiveVerifiedAt'])


def checked_clock(clock, invocation, observed):
    if clock is None:
        return False
    raw = {key: value for key, value in clock.items() if key not in ('status', 'activatedAt')}
    return verified_label_clock(raw, invocation, observed) == clock and clock['status'] == 'manager_clock_verified'


def label_runs(journal_entries, slot, cutoff):
    invocations, job_results = {}, []
    for item in journal_entries:
        logged = journal_time(item)
        if not slot <= logged <= cutoff:
            continue
        if item.get('USER_UNIT') == SERVICE and 'JOB_RESULT' in item:
            job_results.append(dict(at=logged.isoformat(), result=item['JOB_RESULT']))
        if item.get('_SYSTEMD_USER_UNIT') != SERVICE or item.get('_TRANSPORT') != 'stdout':
            continue
        invocation = item.get('_SYSTEMD_INVOCATION_ID', '')
        message = item.get('MESSAGE', '')
        if (not isinstance(invocation, str) or not INVOCATION.fullmatch(invocation)
                or not isinstance(message, str) or not message.startswith('{')):
            continue
        result = json.loads(message)
        if not {'observedAt', 'due', 'results', 'issues'} <= result.keys():
            continue
        observed = instant(result['observedAt'])
        clock = result.get('timerEvidence')
        if (not slot <= observed <= logged or invocation in invocations
                or (clock is not None and clock.get('invocationId') != invocation)):
            raise ValueError('Label process result does not match the journal invocation or cutoff')
        invocations[invocation] = dict(invocationId=invocation, observedAt=result['observedAt'],
                                       loggedAt=logged.isoformat(), due=result['due'], issues=result['issues'],
                                       timerEvidence=clock, results=result['results'])
    return invocations, job_results


def completed_label_slot(journal_entries, day, cutoff):
    """Verify the original 20:15 invocation, including manager completion and receipt clocks."""
    slot = datetime.combine(day, time(20, 15), TZ)
    entries = [entry for entry in journal_entries
               if entry.get('USER_UNIT') != SERVICE or entry.get('JOB_TYPE') == 'start']
    invocations, jobs = label_runs(entries, slot, cutoff)
    if len(invocations) != 1 or len(jobs) != 1:
        raise ValueError('Expected one label invocation and one manager completion')
    run, = invocations.values()
    job, = jobs
    observed, logged, finished = map(instant, (run['observedAt'], run['loggedAt'], job['at']))
    invocation = run['invocationId']
    candidates = [entry for entry in entries if entry.get('_SYSTEMD_USER_UNIT') == SERVICE
               and entry.get('_TRANSPORT') == 'stdout' and entry.get('_SYSTEMD_INVOCATION_ID') == invocation
               and journal_time(entry) == logged]
    completion, = [entry for entry in entries if entry.get('USER_UNIT') == SERVICE
                   and 'JOB_RESULT' in entry and journal_time(entry) == finished]
    boot = candidates[0].get('_BOOT_ID') if len(candidates) == 1 else None
    if completion.get('USER_INVOCATION_ID') != invocation or not boot or completion.get('_BOOT_ID') != boot:
        raise ValueError('Label manager completion does not bind the same invocation and boot')
    clock = run['timerEvidence']
    if not checked_clock(clock, invocation, observed):
        raise ValueError('Label invocation has no verified systemd timer activation')
    activated = instant(clock['activatedAt'])
    if (job['result'] != 'done' or not slot <= activated < slot+timedelta(minutes=1)
            or not activated <= observed <= logged <= finished):
        raise ValueError('Original label timer activation or manager completion did not verify')
    days = set()
    for receipt in run['results']:
        entry = receipt['entryDay']
        if (entry in days or Path(receipt['path']).name != invocation
                or not observed <= instant(receipt['archiveVerifiedAt']) <= logged
                or receipt['timerEvidence'] != clock):
            raise ValueError('A label receipt disagrees with its original invocation')
        days.add(entry)
    return dict(scheduledAt=slot.isoformat(), managerFinishedAt=job['at'], managerResult=job['result'], **run)


def verify_reported_archives(root, store, run):
    """Read every reported seal back as it existed at manager completion."""
    cutoff = instant(run['managerFinishedAt'])
    for expected in run['results']:
        folder = inside(root, expected['path'])
        actual, _ = verified_label(root, store, folder, observed=cutoff)
        if actual != expected:
            raise ValueError(f"Archived label differs from original result: {expected['entryDay']}")
    return len(run['results'])


def audit_run(batch, journal_entries):
    """Cross-check process results and export attempts without changing label eligibility."""
    cutoff = instant(batch['exportCutoff'])
    slot = datetime.combine(cutoff.astimezone(TZ).date(), time(20, 15), TZ)
    invocations, job_results = label_runs(journal_entries, slot, cutoff)

    reported = {
        (*result_key(record), inv['invocationId'])
        for inv in invocations.values()
        for record in inv['results']
    }
    archived = {
        (*result_key(dict(record, archiveVerifiedAt=record['archivedAt'])),
         Path(record['receipt']).parent.name)
        for record in batch['attempts']
        if slot <= instant(record['archivedAt']) <= cutoff
    }

    def references(records):
        return [dict(entryDay=day, archiveSha256=digest, status=status,
                     archiveVerifiedAt=ready.isoformat(), invocationId=invocation)
                for day, digest, status, ready, invocation in sorted(records)]

    coverage = batch['windowCoverage']
    gaps = []
    for day in coverage['dueWithoutVerifiedAttempt']:
        reasons = [dict(invocationId=inv['invocationId'], reason=issue.get('reason'))
                   for inv in invocations.values() for issue in inv['issues']
                   if issue.get('entryDay') == day]
        if any(record[0] == day for record in reported - archived):
            state = 'reported_archive_absent_from_batch'
        elif reasons:
            state = 'service_reported_window_issue'
        elif invocations:
            state = 'no_archive_reported_for_window'
        elif any(row['result'] != 'done' for row in job_results):
            state = 'manager_reported_service_failure'
        else:
            state = 'process_result_unavailable'
        gaps.append(dict(entryDay=day, status=state, reasons=reasons))
    return dict(scheduledAt=slot.isoformat(), exportCutoff=batch['exportCutoff'],
                managerJobResults=job_results, runs=list(invocations.values()),
                matchingArchives=references(reported & archived),
                reportedOnly=references(reported - archived), batchOnly=references(archived - reported),
                withoutVerifiedAttempt=gaps)


def read_journal(path):
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
