from datetime import date, datetime, timedelta
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))

from capture_exchange_calendar import register
from collect_policy_etf_day import following_session
from collect_sse_research_day import previous_session
from observation_calendar_status import calendar_report
from observation_calendar_window_audit import window_counts
from observation_inputs import date_context
from observation_labels import label_window
from observation_status import expected_days
from seal_observation_labels import LOG, archive_label, shared_calendar
from etf_research.admission import sessions_between
from etf_research.exchange_calendar import BASE_PATH, BASE_SHA, REGISTRY, calendar_at, inspect_annual, parse_notice, verify_annual
from etf_research.publication import create, read, seal, sha

PROBE = ROOT/'data/snapshots/20261127T115806Z-calendar-annual-rehearsal'
CHECKED = datetime.fromisoformat('2026-12-22T16:50:00+08:00')
AVAILABLE = datetime.fromisoformat('2026-12-22T17:00:00+08:00')


class ExchangeCalendarTests(unittest.TestCase):
    def test_2027_primary_notices_agree_and_validate_weekdays(self):
        folder = ROOT/'data/snapshots/calendar-2027-20261225T100223Z'
        expected = [['01-01','01-03'],['02-05','02-13'],['04-03','04-05'],
                    ['05-01','05-05'],['06-09','06-09'],['09-15','09-15'],['10-01','10-07']]
        for source in ('sse','szse'):
            body = (folder/f'{source}.body').read_bytes()
            self.assertEqual(parse_notice(source,body,2027),expected)
        from etf_research.exchange_calendar import notice_day
        with self.assertRaisesRegex(ValueError,'weekday does not match'):
            notice_day('1月4日（周二）',2027)

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        base = self.root/BASE_PATH
        base.parent.mkdir(parents=True)
        shutil.copyfile(ROOT/BASE_PATH,base)

    def synthetic_annual(self, *, conflict=False):
        folder = self.root/'data/snapshots/synthetic-year'
        folder.mkdir()
        suffix = '2027年部分节假日休市安排的通知'
        rows = []
        for name,title,url in (
            ('sse','关于上海证券交易所'+suffix,'https://www.sse.com.cn/disclosure/announcement/general/c/c_20261222_10000000.shtml'),
            ('szse','关于'+suffix,'https://www.szse.cn/disclosure/notice/general/t20261222_600000.html')):
            notices = []
            schedules = [(1,1),(2,8),(4,5),(5,3),(6,7),(9,20),(10,1)]
            if conflict and name=='szse':
                schedules[1] = (2,9)
            labels = ('元旦','春节','清明节','劳动节','端午节','中秋节','国庆节')
            for index,((month,day),label) in enumerate(zip(schedules,labels,strict=True)):
                close = date(2027,month,day)
                opening = close+timedelta(days=1)
                while opening.weekday()>=5:
                    opening += timedelta(days=1)
                notices.append(f"<p>（{'一二三四五六七'[index]}）{label}：{month}月{day}日休市，"
                               f"{opening.month}月{opening.day}日起照常开市。</p>")
            path = folder/(name+'.body')
            path.write_text('<h1>'+title+'</h1><p>一、休市安排</p>'+''.join(notices)+'<p>二、清算交收</p>',encoding='utf-8')
            rows.append(dict(name=name,url=url,final_url=url,status=200,curl_exit=0,bytes=path.stat().st_size,
                             certificate_verification_enabled=True,metrics=dict(ssl_verify_result=0),sha256=sha(path),
                             requested_at_utc=CHECKED.isoformat(),receivedAt=CHECKED.isoformat()))
        create(folder/'requests.json',rows)
        return folder

    def admit(self):
        folder = self.synthetic_annual()
        create(folder/'calendar.json',inspect_annual(folder,2027,CHECKED.isoformat()))
        seal(folder)
        with patch('capture_exchange_calendar.now',return_value=AVAILABLE):
            marker = register(folder,self.root)
            with self.assertRaisesRegex(ValueError,'out of sequence'):
                register(folder,self.root)
        return folder,marker

    def test_primary_notices_rebuild_every_2026_session(self):
        result = verify_annual(PROBE)
        scope = (date(2026,1,1),date(2026,12,31))
        original = calendar_at(self.root,AVAILABLE).ranges
        calculated = sessions_between({'2026':result['holidayRanges']},*scope)
        self.assertEqual(sessions_between(original,*scope),calculated)
        self.assertEqual(len(result['holidayRanges']),7)
        self.assertEqual(len(calculated),242)

    def test_annual_admission_is_point_in_time_and_legacy_hash_stays_pinned(self):
        folder,marker = self.admit()
        before = AVAILABLE-timedelta(microseconds=1)
        self.assertEqual(calendar_at(self.root,before).digest,BASE_SHA)
        after = calendar_at(self.root,AVAILABLE)
        self.assertNotEqual(after.digest,BASE_SHA)
        self.assertEqual(sha(folder/'manifest.json'),marker['manifestSha256'])
        self.assertIn(REGISTRY+'/2027.json',after.extensions)
        historical=calendar_report(ROOT,self.root,self.root/'archive',before,year=2027)
        current=calendar_report(ROOT,self.root,self.root/'archive',AVAILABLE,year=2027)
        self.assertEqual(historical['admissionState'],'awaiting_exchange_evidence')
        self.assertIsNone(historical['admission'])
        self.assertEqual(current['admissionState'],'admitted')
        self.assertEqual(current['admission']['admittedAt'],marker['admittedAt'])
        self.assertEqual(current['admission']['registrySha256'],sha(self.root/REGISTRY/'2027.json'))
        self.assertEqual(calendar_at(self.root,AVAILABLE,pinned=BASE_SHA).digest,BASE_SHA)
        self.assertNotIn('2027',calendar_at(self.root,AVAILABLE,pinned=BASE_SHA).ranges)
        self.assertEqual(calendar_at(self.root,AVAILABLE,pinned=after.digest),after)
        with self.assertRaisesRegex(ValueError,'pinned fingerprint'):
            calendar_at(self.root,before,pinned=after.digest)
        (folder/'sse.body').write_bytes(b'corrupt')
        with self.assertRaisesRegex(ValueError,'hash mismatch'):
            calendar_at(self.root,AVAILABLE)
        self.assertEqual(calendar_at(self.root,before).digest,BASE_SHA)

    def test_notice_disagreement_refuses_extension(self):
        folder = self.synthetic_annual(conflict=True)
        with self.assertRaisesRegex(ValueError,'ranges disagree'):
            inspect_annual(folder,2027,CHECKED.isoformat())
        self.assertFalse((self.root/REGISTRY/'2027.json').exists())

    def test_extra_weekday_closure_needs_review(self):
        folder = self.synthetic_annual()
        path = folder/'sse.body'
        original = path.read_text(encoding='utf-8')
        extra = original.replace('1月4日起照常开市。','1月4日起照常开市。另外，1月7日为周末休市。')
        self.assertNotEqual(extra,original)
        path.write_text(extra,encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'additional closure'):
            parse_notice('sse',path.read_bytes(),2027)

    def test_annual_title_does_not_admit_a_prior_year_weekday_closure(self):
        folder = self.synthetic_annual()
        source = (folder/'sse.body').read_text(encoding='utf-8')
        annual = source.replace('部分节假日休市安排','全年休市安排')
        self.assertEqual(parse_notice('sse',annual.encode(),2027),parse_notice('sse',source.encode(),2027))
        crossed = annual.replace('元旦：1月1日休市','元旦：2026年12月31日至2027年1月1日休市')
        with self.assertRaisesRegex(ValueError,'range or reopening'):
            parse_notice('sse',crossed.encode(),2027)

    def test_boundary_exclusions_require_the_complete_calendar(self):
        origin = date(2026,11,28)
        before = window_counts(self.root,origin,AVAILABLE-timedelta(microseconds=1))
        self.assertEqual((before[0]['verifiedSessions'],before[0]['withinRangeWindows']),(24,20))
        self.assertEqual(before[0]['unresolvedTailEntries'],
                         ['2026-12-28','2026-12-29','2026-12-30','2026-12-31'])
        self.assertEqual(before[0]['crossBoundaryEntries'],[])
        self.assertTrue(all(fold['calendarMissingYear']==2027 for fold in before))
        self.admit()
        after = window_counts(self.root,origin,AVAILABLE)
        self.assertTrue(all(fold['calendarMissingYear'] is None for fold in after))
        self.assertTrue(all(fold['verifiedSessions']-fold['withinRangeWindows']==4 for fold in after))
        self.assertTrue(all(len(fold['crossBoundaryEntries'])==4 for fold in after))
        self.assertTrue(all(not fold['unresolvedTailEntries'] for fold in after))

    def test_cross_year_snapshot_calendar_previous_next_and_five_session_label(self):
        self.admit()
        last = date(2026,12,31)
        next_day = date(2027,1,4)
        before = AVAILABLE-timedelta(seconds=1)
        self.assertEqual(expected_days(self.root,last,next_day,observed=before),((last,),2027))
        self.assertEqual(expected_days(self.root,last,next_day,observed=AVAILABLE),((last,next_day),None))
        with self.assertRaisesRegex(ValueError,'lacks independent evidence'):
            label_window(self.root,last,before)
        calendar = calendar_at(self.root,AVAILABLE)
        self.assertEqual(following_session(last,calendar),next_day)
        self.assertEqual(previous_session(next_day,datetime.fromisoformat('2027-01-04T19:00:00+08:00'),calendar),last)
        self.assertEqual(date_context(self.root,next_day,AVAILABLE)[-1],last)
        self.assertEqual(label_window(self.root,last,AVAILABLE).sessions,
                         (last,next_day,date(2027,1,5),date(2027,1,6),date(2027,1,7)))

    def test_label_archive_requires_same_admitted_calendar_in_both_projects(self):
        self.admit()
        prices = self.root
        archive_root = prices/'label-project'
        base = archive_root/BASE_PATH
        base.parent.mkdir(parents=True)
        shutil.copyfile(prices/BASE_PATH,base)

        before = AVAILABLE-timedelta(microseconds=1)
        self.assertEqual(shared_calendar(archive_root,prices,before).digest,BASE_SHA)

        entry = date(2026,12,31)
        observed = datetime.fromisoformat('2027-01-07T20:15:00+08:00')
        window = label_window(prices,entry,observed)
        payload = dict(mode='scheduled_candidate',entryDay=str(entry),status='evidence_missing',
                       observedAt=observed.isoformat(),notBefore='2027-01-07T16:00:00+08:00',
                       sessions=[str(day) for day in window.sessions],labels=None,gaps={'fixture':'missing'},
                       decision={'path':'isolated cross-year test'})
        test_store = prices/'archive-store'
        with self.assertRaisesRegex(ValueError,'different verified exchange calendars'):
            archive_label(archive_root,test_store,'a'*32,payload,price_project=prices)
        self.assertFalse((archive_root/LOG).exists())
        self.assertFalse(test_store.exists())
        with self.assertRaisesRegex(ValueError,'different verified exchange calendars'):
            shared_calendar(prices,archive_root,observed)

        calendar = calendar_at(prices,observed)
        for name in calendar.extensions:
            binding = archive_root/name
            binding.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(prices/name,binding)
        self.assertEqual(shared_calendar(archive_root,prices,observed),calendar)

        ready = observed+timedelta(seconds=2)
        with (patch('seal_observation_labels.BINDINGS', (BASE_PATH,)),
              patch('seal_observation_labels.now',return_value=ready),
              patch('etf_research.evidence_archive.datetime') as clock):
            clock.now.return_value = ready
            receipt = archive_label(archive_root,test_store,'a'*32,payload,price_project=prices)
        self.assertIsNone(receipt['labelReadyAt'])
        packet = read(archive_root/receipt['path']/'records/label.json')
        self.assertEqual(packet['codeSha256'],{name:sha(prices/name) for name in calendar.files})
        self.assertEqual(packet['payload']['sessions'],['2026-12-31','2027-01-04','2027-01-05',
                                                        '2027-01-06','2027-01-07'])
