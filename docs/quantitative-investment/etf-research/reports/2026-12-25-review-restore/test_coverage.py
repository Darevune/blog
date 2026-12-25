import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_coverage import expected_paths


class CoverageInputs(unittest.TestCase):
    def test_cross_period_dependency(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            a, b = root/'first', root/'second'
            a.mkdir()
            b.mkdir()

            def package(path, baseline, files, status='prepared'):
                (path/'preparation.json').write_text(json.dumps(dict(
                    status=status, baselineFileSha256=baseline, fileSha256=files)), encoding='utf8')

            package(a, {'calendar':'a'*64}, {'review1':'b'*64})
            package(b, {}, {'calendar':'a'*64, 'review2':'c'*64})
            self.assertEqual(expected_paths([a,b]),
                             {'calendar':'a'*64, 'review1':'b'*64, 'review2':'c'*64})
            package(b, {}, {'calendar':'d'*64})
            with self.assertRaisesRegex(ValueError, 'Conflicting dependency: calendar'):
                expected_paths([a,b])
            package(b, {}, {}, 'awaiting_review')
            with self.assertRaisesRegex(ValueError, 'Expected a prepared review'):
                expected_paths([a,b])


if __name__ == '__main__':
    unittest.main()
