from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))

import audit_observation_evening_sources as audit


class EveningSourceTests(unittest.TestCase):
    def test_request_index_rejects_duplicate_names_instead_of_overwriting(self):
        first = dict(name='margin', sha256='a'*64)
        second = dict(name='market_20261225', sha256='b'*64)
        with patch.object(audit,'read',return_value=[first,second]):
            self.assertEqual(audit.requests(Path('.')),{'margin':first,second['name']:second})
        for duplicate in (dict(first),dict(first,sha256='c'*64)):
            with patch.object(audit,'read',return_value=[first,second,duplicate]):
                with self.assertRaisesRegex(ValueError,'Duplicate request name.*margin'):
                    audit.requests(Path('.'))

    def test_value_comparison_keeps_missing_zero_and_equal_scale_distinct(self):
        self.assertEqual(audit.value_change(None,None)['state'],'unknown_both')
        self.assertEqual(audit.value_change(None,'0.00')['state'],'new_value')
        self.assertEqual(audit.value_change('0.00',None)['state'],'no_verified_value_in_evening_capture')
        self.assertEqual(audit.value_change('12.50','12.5')['state'],'unchanged')
        self.assertEqual(audit.value_change('12.50','12.01')['state'],'value_changed')

    def test_nonfinite_value_cannot_be_reported_as_verified_change(self):
        for before, after in ((None, 'NaN'), ('Infinity', None), ('1', '-Infinity'), ('NaN', 'NaN')):
            with self.subTest(before=before, after=after):
                with self.assertRaisesRegex(ValueError, 'finite values'):
                    audit.value_change(before, after)

    def test_policy_capture_changes_keep_both_timestamps_for_same_bytes(self):
        before = {'same':dict(responseSha256='x',receivedAt='first'),
                  'changed':dict(responseSha256='a',receivedAt='first'),
                  'absent':dict(responseSha256='y',receivedAt='first')}
        after = {'same':dict(responseSha256='x',receivedAt='second'),
                 'changed':dict(responseSha256='b',receivedAt='second'),
                 'added':dict(responseSha256='z',receivedAt='second')}
        result = audit.policy_changes(before,after)
        self.assertEqual(result['unchanged'],{'same':dict(before=before['same'],after=after['same'])})
        self.assertEqual(result['revised'],{'changed':dict(before=before['changed'],after=after['changed'])})
        self.assertEqual(result['absentFromCapture'],{'absent':before['absent']})
        self.assertEqual(result['addedToCapture'],{'added':after['added']})

    def test_manual_or_other_slot_cannot_be_reported_as_formal_evening_capture(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            location = 'reports/research-observation/runs/2026-12-09/example'
            receipt_path = root/'reports/research-observation/archives/2026-12-09/example.json'
            with (patch.object(audit.market,'verify'), patch.object(audit.funds,'verify'),
                  patch.object(audit,'read',side_effect=({},dict(attempt=location),{})),
                  patch.object(audit,'open_attempt',return_value={'placeholder':True}),
                  patch.object(audit,'scheduled_slot',return_value=None)):
                with self.assertRaisesRegex(ValueError,'systemd manager'):
                    audit.audit(root,root,root,root,receipt_path)


if __name__ == '__main__':
    unittest.main()
