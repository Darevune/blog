from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest
from etf_research.reviewed_distribution import AVAILABLE, NOTICE, EVENT, bind, proof, published
from etf_research.publication import create, sha

ROOT = Path(__file__).resolve().parents[1]
DAY = EVENT.announcement_date


class Distribution(unittest.TestCase):
    def test_queue_requires_published_bundle(self):
        with TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            self.assertFalse(published(root))
            folder = root/'reports/daily/test'
            pointer = dict(bundle='reports/daily/test', as_of=str(DAY))
            inputs = {}
            for src in proof(ROOT):
                name = src.relative_to(ROOT).as_posix()
                (root/name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, root/name)
                inputs[name] = sha(src)
            create(folder/'ready.json', dict(pointer=pointer, input_sha256=inputs))
            create(folder/'admission.json', dict(through=str(DAY), reviewed_distribution=NOTICE,
                                               reviewed_notice_ids=[NOTICE]))
            create(folder/'manifest.json', {p.name:sha(p) for p in folder.iterdir()})
            self.assertFalse(published(root))
            create(root/'config/active_run.json', dict(pointer, bundle_manifest_sha256=sha(folder/'manifest.json')))
            self.assertTrue(published(root))
            (folder/'admission.json').write_bytes(b'{}')
            with self.assertRaises(ValueError):
                published(root)

    def test_exact(self):
        self.assertEqual(bind(ROOT, DAY, AVAILABLE, [NOTICE], ()), (EVENT,))
        self.assertEqual(bind(ROOT, DAY-timedelta(days=1), AVAILABLE, [], ()), ())

    def test_missing_revised_duplicate(self):
        for ids in [[], [NOTICE+'x'], [NOTICE, NOTICE]]:
            with self.assertRaises(ValueError):
                bind(ROOT, DAY, AVAILABLE, ids, ())
        with self.assertRaises(ValueError):
            bind(ROOT, DAY, AVAILABLE, [NOTICE], (EVENT,))

    def test_clock(self):
        with self.assertRaises(ValueError):
            bind(ROOT, DAY, AVAILABLE-timedelta(microseconds=1), [NOTICE], ())
        with self.assertRaises(ValueError):
            bind(ROOT, DAY-timedelta(days=1), AVAILABLE, [NOTICE], ())

    def test_corrupt_or_missing(self):
        with TemporaryDirectory() as temp:
            with self.assertRaises(FileNotFoundError):
                proof(temp)
            for src in proof(ROOT):
                dest = Path(temp)/src.relative_to(ROOT)
                dest.parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(src, dest)
            for path in proof(temp):
                original = path.read_bytes()
                path.write_bytes(original+b'!')
                with self.assertRaises(ValueError):
                    proof(temp)
                path.write_bytes(original)
