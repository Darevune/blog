from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))

from audit_observation_assessment_progress import SERVICE, TIMER, completed_evaluation
from etf_research.policy_events import instant


def journal_entry(moment, **fields):
    microseconds = (moment-datetime(1970, 1, 1, tzinfo=timezone.utc))//timedelta(microseconds=1)
    return dict(fields, __REALTIME_TIMESTAMP=str(microseconds))


class AssessmentProgressTests(unittest.TestCase):
    def test_completed_run_uses_the_matching_timer_invocation_and_successful_exit(self):
        day = date(2026, 12, 9)
        start = instant('2026-12-09T20:45:00.500000+08:00')
        invocation = 'a'*32
        clock = dict(timer=TIMER, service=SERVICE, invocation_id=invocation, start_limit_interval_usec=10_000_000,
                     last_trigger_usec=int(journal_entry(start)['__REALTIME_TIMESTAMP']))
        receipt = dict(path=f'reports/research-evaluation/{day}/{invocation}',
                       archiveVerifiedAt=(start+timedelta(seconds=1)).isoformat())
        stdout = journal_entry(start+timedelta(seconds=2), _SYSTEMD_USER_UNIT=SERVICE, _TRANSPORT='stdout',
                               _SYSTEMD_INVOCATION_ID=invocation, _BOOT_ID='1'*32, MESSAGE=json.dumps(receipt))
        terminal = journal_entry(start+timedelta(seconds=3), USER_UNIT=SERVICE, JOB_TYPE='start', JOB_RESULT='done',
                                 USER_INVOCATION_ID=invocation, _BOOT_ID='1'*32)
        self.assertEqual(completed_evaluation(day, [stdout, terminal], clock)['receipt'], receipt)
        with self.assertRaisesRegex(ValueError, 'completed invocation'):
            completed_evaluation(day, [stdout, dict(terminal, JOB_RESULT='failed')], clock)
        with self.assertRaisesRegex(ValueError, 'completed invocation'):
            completed_evaluation(day, [dict(stdout, _SYSTEMD_INVOCATION_ID='b'*32), terminal], clock)
        with self.assertRaisesRegex(ValueError, 'one manager completion'):
            completed_evaluation(day, [stdout], clock)
        for change in (dict(USER_INVOCATION_ID='b'*32), dict(_BOOT_ID='2'*32), dict(USER_INVOCATION_ID=None)):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'completed invocation'):
                completed_evaluation(day, [stdout, dict(terminal, **change)], clock)
