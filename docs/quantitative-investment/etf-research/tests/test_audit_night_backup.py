from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))

from audit_night_backup import receipt_coverage, verify_night_reviews, verify_review_interval
from etf_research.policy_events import instant
from etf_research.publication import create, read, sha


class NightBackupReceiptTests(unittest.TestCase):
    def test_required_review_must_be_indexed_inside_the_exact_interval(self):
        name = 'reports/research-policy-reviews/example/receipt.json'
        lower = '2026-12-24T22:20:00+08:00'
        ready = '2026-12-25T19:09:00+08:00'
        with TemporaryDirectory() as scratch:
            source, pack, backup = (Path(scratch)/p for p in ('source','pack','backup'))
            for root in (source, pack/'receipts', backup):
                records = (root/name).parent/'records'
                records.mkdir(parents=True)
                create(records/'review.json', {'review':'original'})
                create(records/'manifest.json', {'review.json':sha(records/'review.json')})
                create(root/name, dict(sealedAt=ready, manifestSha256=sha(records/'manifest.json')))
            row = dict(receipt=name, kind='policy_review', archive=None, verifiedAt=ready, sha256=sha(source/name))
            index = dict(after=lower, asOf=ready, receipts=[row])
            create(pack/'index.json', index)
            self.assertIn(name, verify_review_interval(source,pack,backup,[name]))
            for changes in (dict(receipts=[]), dict(receipts=[row,row]), dict(after=ready),
                            dict(receipts=[dict(row,sha256='0'*64)])):
                # Separate fixtures; do not overwrite an immutable evidence index.
                def changed_read(path):
                    return dict(index, **changes) if path == pack/'index.json' else read(path)
                with self.subTest(changes=changes), patch('audit_night_backup.read',side_effect=changed_read):
                    with self.assertRaisesRegex(ValueError, 'not bound to the export interval'):
                        verify_review_interval(source,pack,backup,[name])

    def test_review_rejects_a_different_but_internally_consistent_copy(self):
        name = 'reports/research-policy-reviews/example/receipt.json'
        with TemporaryDirectory() as scratch:
            roots = [Path(scratch)/key for key in ('source', 'export', 'backup', 'different')]
            for index, root in enumerate(roots):
                records = (root/name).parent/'records'
                records.mkdir(parents=True)
                create(records/'review.json', dict(review='changed' if index == 3 else 'original'))
                create(records/'manifest.json', {'review.json': sha(records/'review.json')})
                create(root/name, dict(manifestSha256=sha(records/'manifest.json')))
            digest = sha((roots[0]/name).parent/'records/manifest.json')
            self.assertEqual(verify_night_reviews(*roots[:3], [name]), {name:digest})
            with self.assertRaisesRegex(ValueError, 'bytes differ'):
                verify_night_reviews(*roots[:2], roots[3], [name])
            with self.assertRaisesRegex(ValueError, 'Duplicate requested'):
                verify_night_reviews(*roots[:3], [name,name])

    def test_missing_at_cutoff_is_distinct_from_arriving_later(self):
        cutoff = instant('2026-12-09T22:20:00+08:00')
        before = cutoff - timedelta(microseconds=1)
        after = cutoff + timedelta(microseconds=1)
        prior = dict(receipt='prior', verifiedAt=before.isoformat(), archive='a'*64)
        omitted = dict(receipt='omitted', verifiedAt=cutoff.isoformat(), archive='b'*64)
        late = dict(receipt='late', verifiedAt=after.isoformat(), archive='c'*64)
        public = dict(asOf=cutoff.isoformat(), receipts=[prior])
        backup = dict(asOf=after.isoformat(), receipts=[late, prior, omitted])

        result = receipt_coverage(public, backup)

        self.assertEqual(result['matchingReceipts'], 1)
        self.assertEqual(result['readyButAbsentFromExport'], [omitted])
        self.assertEqual(result['readyAfterExportCutoff'], [late])

    def test_a_changed_public_receipt_is_rejected(self):
        cutoff = '2026-12-09T22:20:00+08:00'
        prior = dict(receipt='prior', verifiedAt=cutoff, archive='a'*64)
        public = dict(asOf=cutoff, receipts=[prior])
        backup = dict(asOf=cutoff, receipts=[dict(prior, archive='b'*64)])

        with self.assertRaisesRegex(ValueError, 'receipt index differs'):
            receipt_coverage(public, backup)

    def test_duplicate_receipt_is_rejected_in_either_index(self):
        cutoff = '2026-12-25T22:20:00+08:00'
        row = dict(receipt='policy-review/receipt.json', verifiedAt=cutoff, archive=None)
        single = dict(asOf=cutoff, receipts=[row])
        duplicate = dict(asOf=cutoff, receipts=[row, dict(row)])
        for public, backup in ((single, duplicate), (duplicate, single)):
            with self.subTest(public=public):
                with self.assertRaisesRegex(ValueError, 'Duplicate receipt'):
                    receipt_coverage(public, backup)

    def test_receipt_after_its_own_cutoff_is_not_a_late_arrival(self):
        cutoff = '2026-12-25T22:20:00+08:00'
        row = dict(receipt='late-review', verifiedAt='2026-12-25T22:20:01+08:00', archive=None)
        empty = dict(asOf=cutoff, receipts=[])
        future = dict(asOf=cutoff, receipts=[row])
        for public, backup in ((empty, future), (future, empty)):
            with self.subTest(public=public):
                with self.assertRaisesRegex(ValueError, 'after its evidence cutoff'):
                    receipt_coverage(public, backup)
