from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))

from audit_observation_night_release import BACKUP, SERVICE, TIMER, original_job, verify_night_jobs
from etf_research.policy_events import instant


def stamp(moment):
    return (moment-datetime(1970,1,1,tzinfo=timezone.utc))//timedelta(microseconds=1)


def journal(service, invocation, start, output):
    return [
        dict(__REALTIME_TIMESTAMP=str(stamp(start)), USER_UNIT=service, JOB_TYPE='start',
             USER_INVOCATION_ID=invocation, _BOOT_ID='1'*32),
        dict(__REALTIME_TIMESTAMP=str(stamp(start+timedelta(seconds=2))), _SYSTEMD_USER_UNIT=service,
             _SYSTEMD_INVOCATION_ID=invocation, _BOOT_ID='1'*32, _TRANSPORT='stdout', MESSAGE=json.dumps(output)),
        dict(__REALTIME_TIMESTAMP=str(stamp(start+timedelta(seconds=3))), USER_UNIT=service,
             JOB_TYPE='start', JOB_RESULT='done', USER_INVOCATION_ID=invocation, _BOOT_ID='1'*32),
    ]


class NightReleaseTests(unittest.TestCase):
    def test_rejects_mixed_invocation_or_boot_and_missing_manager_id(self):
        slot = instant('2026-12-25T22:20:00+08:00')
        for row, field, value in ((0,'USER_INVOCATION_ID','b'*32), (2,'_BOOT_ID','2'*32),
                                  (2,'USER_INVOCATION_ID',None)):
            with self.subTest(row=row, field=field, value=value):
                records = journal(SERVICE,'a'*32,slot,{})
                records[row][field] = value
                with self.assertRaisesRegex(ValueError,'same invocation and boot'):
                    original_job(SERVICE,records)

    def test_the_second_disk_backup_is_tied_to_the_same_export_invocation(self):
        day=date(2026,12,9)
        slot=instant('2026-12-09T22:20:00+08:00')
        invoked=slot+timedelta(milliseconds=500)
        cutoff=slot+timedelta(milliseconds=700)
        manifest='1'*64
        invocation='a'*32
        export=dict(batchId='test-batch',asOf=cutoff.isoformat(),sealedAt=(slot+timedelta(seconds=1)).isoformat(),
                    packManifestSha256=manifest,trigger={
                        'manager_clock':dict(timer=TIMER,service=SERVICE,invocation_id=invocation,
                                             last_trigger_usec=stamp(invoked),start_limit_interval_usec=10_000_000),
                        'manager_clock_error':None,'manager_clock_checked_at':cutoff.isoformat()})
        original=journal(SERVICE,invocation,slot,dict(status='sealed',latest=export))
        backup_start=slot+timedelta(seconds=3,milliseconds=100)
        copied=dict(cutoff=backup_start.isoformat(),
                    nightExports=dict(manifestSha256=manifest,through=cutoff.isoformat()),
                    exportTrigger=dict(unit=SERVICE,invocationId=invocation,batchId=export['batchId']))
        evidence=verify_night_jobs(day,original,journal(BACKUP,'b'*32,backup_start,copied),export)
        self.assertEqual(instant(evidence['activatedAt']),invoked)
        restarted = journal(BACKUP,'b'*32,backup_start,copied)
        for row in restarted:
            row['_BOOT_ID'] = '2'*32
        with self.assertRaisesRegex(ValueError,'not bound to the successful night export'):
            verify_night_jobs(day,original,restarted,export)
        with self.assertRaisesRegex(ValueError,'not bound to the successful night export'):
            verify_night_jobs(day,original,journal(BACKUP,invocation,backup_start,copied),export)
        copied['exportTrigger']['invocationId']='c'*32
        with self.assertRaisesRegex(ValueError,'not bound to the successful night export'):
            verify_night_jobs(day,original,journal(BACKUP,'b'*32,backup_start,copied),export)
