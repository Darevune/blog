from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))

from audit_observation_calendar_polls import LOG, SERVICE, TIMER, poll_continuity
from etf_research.policy_events import instant


def entry(moment, **fields):
    epoch = datetime(1970,1,1,tzinfo=timezone.utc)
    return dict(fields,__REALTIME_TIMESTAMP=str((moment-epoch)//timedelta(microseconds=1)))


class CalendarPollTests(unittest.TestCase):
    def test_original_journal_and_any_unmatched_archive_are_reported_separately(self):
        slot = instant('2026-12-09T21:35:00+08:00')
        ready = slot+timedelta(seconds=90)
        invocation = 'a'*32
        path = f'{LOG}/2027/attempt'
        stale = int(entry(slot-timedelta(days=1))['__REALTIME_TIMESTAMP'])
        receipt = dict(path=path,year=2027,archiveSha256='b'*64,archiveVerifiedAt=ready.isoformat(),
                       trigger=dict(invocationId=invocation,timerRealtimeUsec=stale))
        source = dict(status='not_listed',sha256='c'*64,httpStatus=200,receivedAt=slot.isoformat())
        result = dict(status='waiting_for_both_exchanges',sources={'sse':source,'szse':source})
        frozen = dict(result,attempt='attempt')
        journal = [
            entry(slot, USER_UNIT=SERVICE, JOB_TYPE='start', USER_INVOCATION_ID=invocation, _BOOT_ID='1'*32),
            entry(ready+timedelta(seconds=1), _SYSTEMD_USER_UNIT=SERVICE, _TRANSPORT='stdout',
                  _SYSTEMD_INVOCATION_ID=invocation, _BOOT_ID='1'*32, MESSAGE=json.dumps(dict(result,receipt=receipt))),
            entry(ready+timedelta(seconds=2), USER_UNIT=SERVICE, JOB_TYPE='start', JOB_RESULT='done',
                  USER_INVOCATION_ID=invocation, _BOOT_ID='1'*32),
        ]
        with TemporaryDirectory() as scratch:
            root = Path(scratch)
            (root/'deploy').mkdir()
            (root/'deploy'/TIMER).write_text('OnCalendar=*-*-* 21:35:00 Asia/Shanghai\n',encoding='utf-8')
            (root/path).mkdir(parents=True)
            (root/path/'receipt.json').write_text(json.dumps(receipt),encoding='utf-8')
            with patch('audit_observation_calendar_polls.scheduled',return_value=([frozen],[])):
                cutoff = ready+timedelta(seconds=3)
                ready_view = poll_continuity(root,root,root,date(2026,12,9),2027,cutoff,journal)
                incomplete = poll_continuity(root,root,root,date(2026,12,9),2027,cutoff,journal[:-1])
                for index, fields in ((0,dict(USER_INVOCATION_ID='d'*32)), (2,dict(_BOOT_ID='2'*32))):
                    mixed = journal.copy()
                    mixed[index] = dict(mixed[index], **fields)
                    with self.subTest(index=index), self.assertRaisesRegex(ValueError,'inconsistent manager job'):
                        poll_continuity(root,root,root,date(2026,12,9),2027,cutoff,mixed)
        self.assertEqual(ready_view['counts'],{'archive_reconciled':1})
        self.assertEqual(ready_view['archiveWithoutMatchedJournal'],[])
        self.assertEqual(ready_view['sources']['sse']['statuses'],{'not_listed':1})
        self.assertEqual(ready_view['sources']['szse']['httpStatusCounts'],{'200':1})
        self.assertEqual(ready_view['inheritedTimerClock']['differsFromSlot'],1)
        self.assertEqual(incomplete['counts'],{'journal_incomplete':1})
        self.assertEqual(incomplete['archiveWithoutMatchedJournal'],['attempt'])
