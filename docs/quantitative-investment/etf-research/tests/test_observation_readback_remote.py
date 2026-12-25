from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))

from observation_public_readback import BRANCH_REF, fetch_public_tip


class ReadbackRemoteTests(unittest.TestCase):
    def test_fetches_the_migrated_repository_across_case_variations(self):
        with patch('observation_public_readback.subprocess.check_output',
                   side_effect=[b'https://github.com/darevune/blog.git\n', b'', b'abc\n']) as git:
            self.assertEqual(fetch_public_tip(Path('.'), 'origin'), 'abc')
            self.assertEqual(git.call_args_list[1].args[0],
                             ['git','fetch','--no-tags','--no-recurse-submodules','--','origin',BRANCH_REF])

    def test_never_fetches_unapproved_urls(self):
        for url in ('https://github.com/weiaijie/blog.git', 'https://github.com/darevune/blog-other.git',
                    'https://github.com.example.com/darevune/blog.git',
                    'https://github.com/darevune/blog.git?ref=other'):
            with self.subTest(url=url), patch('observation_public_readback.subprocess.check_output',
                                              return_value=url.encode()) as git:
                with self.assertRaisesRegex(ValueError, 'configured public GitHub repository'):
                    fetch_public_tip(Path('.'), 'origin')
                self.assertEqual(git.call_count, 1)
