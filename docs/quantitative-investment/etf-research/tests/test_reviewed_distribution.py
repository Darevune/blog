from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest
from etf_research.reviewed_distribution import AVAILABLE, NOTICE, EVENT, bind, proof

ROOT = Path(__file__).resolve().parents[1]
DAY = EVENT.announcement_date


class Distribution(unittest.TestCase):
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
