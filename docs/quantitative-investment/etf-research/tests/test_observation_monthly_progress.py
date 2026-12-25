from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))

from audit_observation_monthly_progress import dated_coverage_changes
from observation_monthly import SOURCES
from etf_research.policy_events import instant


def row(day, cutoff, qualified):
    sources = {name:dict(status='missing' if name=='margin' and not qualified else 'on_time')
               for name in SOURCES}
    return dict(day=day, cutoffAt=cutoff, qualified=qualified, sources=sources)


class MonthlyProgressTests(unittest.TestCase):
    def test_duplicate_session_rejected_on_either_side(self):
        cutoff = '2026-12-09T08:55:00+08:00'
        old = row('2026-12-08',cutoff,False)
        changed = row(old['day'],cutoff,True)
        for before, after in (([old,changed],[changed]), ([old],[old,changed])):
            with self.subTest(before=before, after=after):
                with self.assertRaisesRegex(ValueError,'Duplicate exchange session'):
                    dated_coverage_changes(dict(days=before),dict(days=after),instant(cutoff))

    def test_backfilled_session_and_new_gap_remain_separate(self):
        old = row('2026-12-08','2026-12-09T08:55:00+08:00',False)
        backfill = row(old['day'],old['cutoffAt'],True)
        next_day = row('2026-12-09','2026-12-10T08:55:00+08:00',False)
        before, after = dict(days=[old]), dict(days=[backfill,next_day])
        pending = dated_coverage_changes(before,after,instant('2026-12-09T21:05:00+08:00'))
        repaired, added = pending['changes']
        self.assertFalse(repaired['newSession'])
        self.assertTrue(repaired['qualified'])
        self.assertEqual(set(repaired['sources']),{'margin'})
        self.assertTrue(added['newSession'])
        self.assertEqual(pending['gaps'][0]['state'],'awaiting_cutoff')
        self.assertEqual(pending['gaps'][0]['missingSources'],['margin'])
        closed = dated_coverage_changes(before,after,instant(next_day['cutoffAt']))
        self.assertEqual(closed['gaps'][0]['state'],'cutoff_elapsed')
