from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))

from observation_label_run_audit import SERVICE, audit_run, completed_label_slot, verify_reported_archives
from etf_research.policy_events import instant
from seal_observation_labels import TIMER


SLOT = instant('2026-12-04T20:15:00+08:00')
CUTOFF = '2026-12-04T22:20:00+08:00'
ENTRY = '2026-11-30'
INVOCATION = 'a'*32


def journal_row(moment, **fields):
    micros = (moment - datetime(1970, 1, 1, tzinfo=timezone.utc)) // timedelta(microseconds=1)
    return dict(__REALTIME_TIMESTAMP=str(micros), **fields)


def summary(*, results=(), issues=(), invocation=INVOCATION, clock=None):
    report = dict(observedAt=SLOT.isoformat(), due=1, results=list(results), issues=list(issues))
    if clock is not None:
        report['timerEvidence'] = clock
    return journal_row(SLOT+timedelta(seconds=2), _SYSTEMD_USER_UNIT=SERVICE, _TRANSPORT='stdout',
                       _SYSTEMD_INVOCATION_ID=invocation, _BOOT_ID='1'*32, MESSAGE=json.dumps(report))


def evidence(*, attempts=(), unresolved=()):
    return dict(exportCutoff=CUTOFF, attempts=list(attempts),
                windowCoverage=dict(dueWithoutVerifiedAttempt=list(unresolved)))


class LabelRunAuditTests(unittest.TestCase):
    def test_reported_archives_match_at_completion_cutoff(self):
        root = Path.cwd()
        store = root/'store'
        receipt = dict(path=f'reports/research-labels/{ENTRY}/{INVOCATION}', entryDay=ENTRY,
                       status='evidence_missing')
        run = dict(managerFinishedAt=CUTOFF, results=[receipt])
        with patch('observation_label_run_audit.verified_label', return_value=(receipt, {})) as verify:
            self.assertEqual(verify_reported_archives(root,store,run),1)
            verify.assert_called_once_with(root,store,root/receipt['path'],observed=instant(CUTOFF))
        with patch('observation_label_run_audit.verified_label',
                   return_value=(dict(receipt,status='evidence_complete'), {})):
            with self.assertRaisesRegex(ValueError,'differs from original result'):
                verify_reported_archives(root,store,run)

    def test_completed_slot_requires_the_original_manager_and_reported_archive_clocks(self):
        activated = SLOT-timedelta(milliseconds=50)
        start = SLOT-timedelta(milliseconds=20)
        clock = dict(status='manager_clock_verified', activatedAt=activated.astimezone(timezone.utc).isoformat(), unit=TIMER,
                     invocationId=INVOCATION, startedAt=start.isoformat(), manager_clock_error=None,
                     manager_clock_checked_at=SLOT.isoformat(), manager_clock={
                         'timer': TIMER, 'service': SERVICE, 'invocation_id': INVOCATION,
                         'last_trigger_usec': int(journal_row(activated)['__REALTIME_TIMESTAMP']),
                         'start_limit_interval_usec': 10_000_000,
                     })
        receipt = dict(entryDay=ENTRY, path=f'reports/research-labels/{ENTRY}/{INVOCATION}',
                       archiveVerifiedAt=(SLOT+timedelta(seconds=1)).isoformat(), timerEvidence=clock)
        done = journal_row(SLOT+timedelta(seconds=3), USER_UNIT=SERVICE, JOB_TYPE='start', JOB_RESULT='done',
                           USER_INVOCATION_ID=INVOCATION, _BOOT_ID='1'*32)
        prematurely = summary(results=[receipt], clock=clock)
        with self.assertRaisesRegex(ValueError, 'timer activation or manager completion'):
            completed_label_slot([prematurely, done], SLOT.date(), instant(CUTOFF))
        clock['activatedAt'] = SLOT.astimezone(timezone.utc).isoformat()
        clock['startedAt'] = SLOT.isoformat()
        clock['manager_clock']['last_trigger_usec'] = int(journal_row(SLOT)['__REALTIME_TIMESTAMP'])
        stdout = summary(results=[receipt], clock=clock)
        with self.assertRaisesRegex(ValueError, 'one manager completion'):
            completed_label_slot([stdout], SLOT.date(), instant(CUTOFF))
        null_message = dict(stdout, MESSAGE=None)
        null_message['__REALTIME_TIMESTAMP'] = str(int(stdout['__REALTIME_TIMESTAMP'])-1)
        accepted = completed_label_slot([null_message, stdout, done], SLOT.date(), instant(CUTOFF))
        self.assertEqual(accepted['managerResult'], 'done')
        self.assertEqual(accepted['results'], [receipt])
        for wrong in (dict(done, USER_INVOCATION_ID='c'*32), dict(done, _BOOT_ID='2'*32),
                      dict(done, USER_INVOCATION_ID=None)):
            with self.assertRaisesRegex(ValueError, 'same invocation and boot'):
                completed_label_slot([stdout, wrong], SLOT.date(), instant(CUTOFF))
        receipt['archiveVerifiedAt'] = (SLOT+timedelta(seconds=4)).isoformat()
        with self.assertRaisesRegex(ValueError, 'disagrees with its original invocation'):
            completed_label_slot([summary(results=[receipt], clock=clock), done], SLOT.date(), instant(CUTOFF))

    def test_archive_matches_the_process_invocation_and_ready_time(self):
        receipt = dict(entryDay=ENTRY, archiveSha256='b'*64, status='evidence_missing',
                       archiveVerifiedAt=(SLOT+timedelta(seconds=1)).isoformat())
        attempt = dict(receipt, archivedAt=receipt['archiveVerifiedAt'],
                       receipt=f'reports/research-labels/{ENTRY}/{INVOCATION}/receipt.json')
        batch = evidence(attempts=[attempt])
        audited = audit_run(batch, [summary(results=[receipt])])
        self.assertEqual(len(audited['matchingArchives']), 1)
        self.assertEqual(audited['matchingArchives'][0]['status'], 'evidence_missing')
        self.assertEqual(audited['reportedOnly'], [])
        self.assertEqual(audited['batchOnly'], [])
        wrong_process = audit_run(batch, [summary(results=[receipt], invocation='c'*32)])
        self.assertEqual(wrong_process['matchingArchives'], [])
        self.assertEqual(len(wrong_process['reportedOnly']), 1)
        self.assertEqual(len(wrong_process['batchOnly']), 1)
        attempt['archivedAt'] = (SLOT+timedelta(seconds=1, microseconds=1)).isoformat()
        self.assertEqual(audit_run(batch, [summary(results=[receipt])])['matchingArchives'], [])

    def test_reports_window_exception_without_creating_a_label(self):
        audited = audit_run(evidence(unresolved=[ENTRY]), [summary(issues=[
            dict(entryDay=ENTRY, reason='Price evidence archive was unavailable')])])
        self.assertEqual(audited['withoutVerifiedAttempt'], [
            dict(entryDay=ENTRY, status='service_reported_window_issue', reasons=[
                dict(invocationId=INVOCATION, reason='Price evidence archive was unavailable')])])
        self.assertEqual(audited['matchingArchives'], [])

    def test_record_reported_by_the_service_must_be_present_in_batch(self):
        receipt = dict(entryDay=ENTRY, archiveSha256='b'*64, status='evidence_complete',
                       archiveVerifiedAt=(SLOT+timedelta(seconds=1)).isoformat())
        audited = audit_run(evidence(unresolved=[ENTRY]), [summary(results=[receipt])])
        self.assertEqual(audited['withoutVerifiedAttempt'][0]['status'], 'reported_archive_absent_from_batch')
        self.assertEqual(len(audited['reportedOnly']), 1)

    def test_missing_journal_and_confirmed_job_failure_are_separate(self):
        batch = evidence(unresolved=[ENTRY])
        late = journal_row(instant(CUTOFF)+timedelta(microseconds=1), USER_UNIT=SERVICE,
                           JOB_RESULT='failed')
        unrelated = journal_row(SLOT, USER_UNIT='etf-research-evaluation.service', JOB_RESULT='failed')
        failed = journal_row(SLOT+timedelta(seconds=12), USER_UNIT=SERVICE, JOB_RESULT='failed')
        self.assertEqual(audit_run(batch, [late, unrelated])['withoutVerifiedAttempt'][0]['status'],
                         'process_result_unavailable')
        self.assertEqual(audit_run(batch, [failed])['withoutVerifiedAttempt'][0]['status'],
                         'manager_reported_service_failure')

    def test_result_with_wrong_manager_invocation_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'journal invocation or cutoff'):
            audit_run(evidence(), [summary(clock=dict(invocationId='d'*32))])
