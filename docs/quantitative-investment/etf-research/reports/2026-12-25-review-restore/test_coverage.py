import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import io
from contextlib import redirect_stdout

from check_coverage import expected_paths
import restore_reviews as restore


class CoverageInputs(unittest.TestCase):
    def test_restore_uses_each_disk_and_cumulative_inputs(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            packages = [root/'first', root/'second']
            sha = 'a'*64
            for i, package in enumerate(packages, 1):
                package.mkdir()
                (package/'preparation.json').write_text(json.dumps(dict(
                    period=i,status='prepared',baselineFileSha256={},fileSha256={f'review{i}':sha})))
            from unittest.mock import MagicMock
            primary, mirror = MagicMock(), MagicMock()
            primary.stat.return_value.st_dev = 1
            mirror.stat.return_value.st_dev = 2
            manifest = {'files':{k:{'sha256':v} for k,v in expected_paths(packages).items()}}
            with patch.object(restore,'read_archive_manifest',return_value=(None,b'identical',manifest)) as read, \
                 patch.object(restore,'restore_paths',return_value=(sha,2,2)) as copy, \
                 patch.object(restore,'verify_package',side_effect=[dict(status='verified',period=i,baselineStatus='files_verified') for i in (1,2,1,2)]) as verify, \
                 redirect_stdout(io.StringIO()):
                with self.assertRaisesRegex(ValueError,'Expected period 1'):
                    restore.run(sha,primary,mirror,packages[::-1])
                read.assert_not_called()
                restore.run(sha,primary,mirror,packages)
                self.assertEqual([c.args[0] for c in copy.call_args_list],[primary,primary,mirror,mirror])
                self.assertEqual([set(c.args[3]) for c in copy.call_args_list],
                                 [{'review1'},{'review1','review2'}]*2)
                self.assertEqual(len({c.args[1] for c in copy.call_args_list}),4)
                self.assertEqual([c.args[1] for c in verify.call_args_list],packages*2)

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
