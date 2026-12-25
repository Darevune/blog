"""Trace the change between two sealed assessments back to forecasts and labels."""
from datetime import datetime, time, timedelta
import json
from pathlib import Path

from observation_label_run_audit import journal_time
from seal_observation_evaluation import LOG, TIMER
from etf_research.observation_slots import trigger_instant
from etf_research.policy_events import TZ, instant


SERVICE = 'etf-research-evaluation.service'


def completed_timer_output(day, scheduled, timer, service, journal, clock):
    """Bind one service result to its scheduled activation and manager completion."""
    slot = datetime.combine(day, scheduled, TZ)
    activated = trigger_instant(clock['last_trigger_usec'])
    invocation = clock['invocation_id']
    if clock['timer'] != timer or clock['service'] != service or activated is None:
        raise ValueError('Unexpected service timer clock')
    window = timedelta(microseconds=clock['start_limit_interval_usec'])
    if not slot <= activated < slot+timedelta(minutes=1):
        raise ValueError('The service did not belong to the scheduled slot')
    stdout = []
    completions = []
    for entry in journal:
        logged = journal_time(entry)
        if logged < activated:
            continue
        if entry.get('USER_UNIT') == service and entry.get('JOB_TYPE') == 'start' and 'JOB_RESULT' in entry:
            completions.append((logged, entry['JOB_RESULT'], entry.get('USER_INVOCATION_ID'), entry.get('_BOOT_ID')))
        message = entry.get('MESSAGE', '')
        if (entry.get('_SYSTEMD_USER_UNIT') == service and entry.get('_TRANSPORT') == 'stdout'
                and isinstance(message, str) and message.startswith('{')):
            stdout.append((logged, entry.get('_SYSTEMD_INVOCATION_ID'), entry.get('_BOOT_ID'), json.loads(message)))
    if len(stdout) != 1 or len(completions) != 1:
        raise ValueError('Expected one service stdout and one manager completion')
    logged, producer, boot, output = stdout[0]
    finished, result, completed_invocation, completed_boot = completions[0]
    if (not invocation or producer != invocation or completed_invocation != invocation
            or not boot or boot != completed_boot or result != 'done' or not activated <= logged <= finished):
        raise ValueError('Service stdout or manager job differs from the completed invocation')
    timing = dict(scheduledAt=slot.isoformat(), activatedAt=activated.isoformat(),
                  latestStartAt=(activated+window).isoformat(), loggedAt=logged.isoformat(),
                  managerFinishedAt=finished.isoformat(), managerResult=result)
    return timing, output


def completed_evaluation(day, journal, clock):
    timing, receipt = completed_timer_output(day, time(20,45), TIMER, SERVICE, journal, clock)
    ready = instant(receipt['archiveVerifiedAt'])
    if (Path(receipt['path']).as_posix() != f"{LOG}/{day}/{clock['invocation_id']}"
            or not instant(timing['activatedAt']) <= ready <= instant(timing['loggedAt'])):
        raise ValueError('Assessment stdout, timer or receipt differs from the completed invocation')
    return dict(timing, receipt=receipt)


def assessment_stages(root, store, receipt, report):
    from observation_sample_ledger import sample_ledger
    from observation_training_coverage import training_coverage

    ready, cutoff = map(instant, (receipt['archiveVerifiedAt'], report['asOf']))
    samples = sample_ledger(root, store, cutoff, assessment=(receipt, report))
    training = training_coverage(root, store, cutoff)
    pairs = samples.get('assessments', {})
    labels = {}
    for row in samples['rows']:
        label = row.get('label')
        if label and label['status'] == 'evidence_complete':
            labels[row['day']] = dict(phase=row['phase'], forecastStatus=row['forecast']['status'],
                                      archiveSha256=label['latest']['archiveSha256'], readyAt=label['readyAt'])
    return dict(archive=receipt['archiveSha256'], readyAt=ready.isoformat(), assessedAt=cutoff.isoformat(),
                status=report['status'], labels=labels, minimumTrainingDays=training['minimumTrainingDays'],
                training={key: group['readyTrainingDays'] for key, group in training['comparisons'].items()},
                comparisons={key:dict(**found, shortfall=report['comparisons'][key]['shortfall'])
                             for key, found in pairs.items()})


def assessment_progress(root, store, timing):
    from observation_evaluation_status import latest_evaluation

    receipt = timing['receipt']
    ready = instant(receipt['archiveVerifiedAt'])
    current, issues = latest_evaluation(root, store, ready)
    previous, previous_issues = latest_evaluation(root, store, ready-timedelta(microseconds=1))
    if current is None or current[0] != receipt or issues['unverified'] or previous_issues['unverified']:
        raise ValueError('Assessment archive or its preceding view did not verify')
    if previous is None or previous[0]['archiveSha256'] == receipt['archiveSha256']:
        raise ValueError('Assessment did not transition from a distinct prior state')
    report = current[1]
    if not instant(timing['activatedAt']) <= instant(report['asOf']) <= min(ready, instant(timing['latestStartAt'])):
        raise ValueError('Assessment input cutoff did not belong to the original timer activation')
    preceding_origin = previous[1]['studyOrigin']
    if ((preceding_origin is not None and preceding_origin != report['studyOrigin'])
            or previous[1]['thresholds'] != report['thresholds']):
        raise ValueError('Assessment snapshots use different origins or registered gates')
    before, after = (assessment_stages(root,store,*item) for item in (previous,current))
    changed = {entry: state for entry,state in after['labels'].items() if before['labels'].get(entry) != state}
    folds = report['folds']
    return dict(before=before, after=after, changedLabels=changed,
                firstHoldoutOn=folds[0]['start'] if folds else None, folds=folds,
                thresholds=report['thresholds'])
