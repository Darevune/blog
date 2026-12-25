"""Audit the original scheduled calendar polls and their content-verified responses."""
from collections import Counter
from datetime import datetime, time, timedelta
import json
import re

from audit_observation_assessment_progress import completed_timer_output
from discover_exchange_calendar import LOG, TIMER
from observation_calendar_status import scheduled
from observation_label_run_audit import journal_time
from etf_research.observation_slots import trigger_instant
from etf_research.policy_events import TZ, instant
from etf_research.publication import read


SERVICE = 'etf-research-calendar-watch.service'


def poll_continuity(project, root, store, start, year, cutoff, journal):
    """Compare each due slot with timer output, verified archive and per-source status."""
    unit = (project/'deploy'/TIMER).read_text(encoding='utf-8')
    schedules = sorted({time.fromisoformat(value) for value in
                        re.findall(r'^OnCalendar=\*-\*-\* (\d\d:\d\d:\d\d) Asia/Shanghai$',unit,re.M)})
    if len(schedules) != sum(line.startswith('OnCalendar=') for line in unit.splitlines()) or not schedules:
        raise ValueError('Calendar watch no longer has supported daily slots')

    archived, issues = scheduled(root, store, year, cutoff)
    by_attempt = {item['attempt']:item for item in archived}
    seen = set()
    rows = []
    local_cutoff = cutoff.astimezone(TZ)
    day = start
    while day <= local_cutoff.date():
        for index, hour in enumerate(schedules):
            slot = datetime.combine(day,hour,TZ)
            if slot > cutoff:
                continue
            next_index = (index+1)%len(schedules)
            following = datetime.combine(day if next_index else day+timedelta(days=1),schedules[next_index],TZ)
            starts = []
            completions = []
            outputs = []
            for entry in journal:
                logged = journal_time(entry)
                if not slot <= logged < following or logged > cutoff:
                    continue
                if entry.get('USER_UNIT') == SERVICE and entry.get('JOB_TYPE') == 'start':
                    if 'JOB_RESULT' in entry:
                        completions.append((logged,entry['JOB_RESULT'],entry.get('USER_INVOCATION_ID'),entry.get('_BOOT_ID')))
                    else:
                        starts.append((logged,entry.get('USER_INVOCATION_ID'),entry.get('_BOOT_ID')))
                message = entry.get('MESSAGE','')
                if (entry.get('_SYSTEMD_USER_UNIT') == SERVICE and entry.get('_TRANSPORT') == 'stdout'
                        and isinstance(message,str) and message.startswith('{')):
                    outputs.append((logged, entry.get('_SYSTEMD_INVOCATION_ID'), entry.get('_BOOT_ID'), json.loads(message)))
            row = dict(slot=slot.isoformat(), state='journal_incomplete', observed=None)
            if len(starts) == len(completions) == len(outputs) == 1:
                logged, invocation, boot, result = outputs[0]
                started, start_id, start_boot = starts[0]
                finished, exit_state, finish_id, finish_boot = completions[0]
                if (not invocation or not boot or (start_id,start_boot)!=(invocation,boot)
                        or (finish_id,finish_boot)!=(invocation,boot)
                        or exit_state != 'done' or not slot <= started < slot+timedelta(minutes=1)
                        or not started <= logged <= finished):
                    raise ValueError(f'Calendar poll has an inconsistent manager job at {slot}')
                receipt = result.pop('receipt', None)
                if receipt is None:
                    row.update(state='no_archive_reported',observed=result)
                else:
                    attempt = receipt['path'].rsplit('/',1)[-1]
                    frozen = by_attempt.get(attempt)
                    if frozen is None:
                        row.update(state='journal_archive_missing',observed=receipt)
                    else:
                        prior = read(root/f'{LOG}/{year}'/attempt/'receipt.json')
                        if (prior != receipt or receipt['trigger']['invocationId'] != invocation
                                or receipt['year'] != year or attempt in seen
                                or instant(receipt['archiveVerifiedAt']) > logged
                                or any(frozen[key] != value for key,value in result.items())):
                            raise ValueError(f'Calendar poll archive differs from journal evidence at {slot}')
                        seen.add(attempt)
                        inherited = trigger_instant(receipt['trigger'].get('timerRealtimeUsec'))
                        row.update(state='archive_reconciled', observed=dict(
                            invocationId=invocation, archiveSha256=receipt['archiveSha256'],
                            archiveVerifiedAt=receipt['archiveVerifiedAt'], result=result['status'],
                             journalStartedAt=started.isoformat(), managerFinishedAt=finished.isoformat(),
                            inheritedTimerAt=inherited.isoformat() if inherited else None,
                            inheritedTimerMatchesSlot=slot <= inherited < slot+timedelta(minutes=1) if inherited else None,
                            sources={key:dict(status=source['status'],sha256=source['sha256'],
                                              httpStatus=source['httpStatus'],receivedAt=source['receivedAt'])
                                     for key,source in result['sources'].items()}))
            rows.append(row)
        day += timedelta(days=1)
    checks = [row['observed'] for row in rows if row['state']=='archive_reconciled']
    sources = {}
    for exchange in ('sse','szse'):
        evidence = [row['sources'][exchange] for row in checks]
        sources[exchange] = dict(statuses=dict(Counter(row['status'] for row in evidence)),
                                 httpStatusCounts=dict(Counter(str(row['httpStatus']) for row in evidence)),
                                 distinctResponseHashes=len({row['sha256'] for row in evidence}))
    clock_checks = [row['inheritedTimerMatchesSlot'] for row in checks]
    return dict(rows=rows, counts=dict(Counter(row['state'] for row in rows)), sources=sources,
                inheritedTimerClock=dict(matchesSlot=clock_checks.count(True), differsFromSlot=clock_checks.count(False),
                                         missing=clock_checks.count(None)),
                archiveWithoutMatchedJournal=sorted(by_attempt.keys()-seen), scheduleIssues=issues)


def completed_calendar_poll(day, journal, clock):
    timing, result = completed_timer_output(day,time(21,35),TIMER,SERVICE,journal,clock)
    receipt = result['receipt']
    checked = instant(result['checkedAt'])
    ready = instant(receipt['archiveVerifiedAt'])
    if (receipt['trigger']['invocationId'] != clock['invocation_id']
            or not instant(timing['activatedAt']) <= checked <= ready <= instant(timing['loggedAt'])):
        raise ValueError('The calendar receipt did not follow its timer or source clock')
    return dict(timing, result=result)
