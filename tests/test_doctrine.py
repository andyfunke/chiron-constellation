import json
import shutil
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'skills/chiron-constellation'
sys.path.insert(0, str(SKILL/'scripts'))
import dispatch                                                       # noqa: E402

TEMPLATE = json.loads((SKILL/'references/universe-template.json').read_bytes())


class Doctrine(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)/'doctrine'
        shutil.copytree(SKILL/'doctrine', self.folder)
        self.addCleanup(setattr, dispatch, 'DOCTRINE', dispatch.DOCTRINE)
        dispatch.DOCTRINE = self.folder

    def test_every_operator_resolves_its_files(self):
        rules = dispatch.standing_rules(TEMPLATE)
        for names in [rules['default'], *rules['operators'].values()]:
            self.assertTrue(names)
            self.assertTrue(set(names) <= set(rules['files']), names)

    def test_a_missing_or_altered_file_stops_the_start(self):
        for path in sorted(self.folder.iterdir()):
            kept = path.read_bytes()
            path.write_bytes(kept + b'x')
            with self.assertRaisesRegex(ValueError, path.name):
                dispatch.verify('unused')
            path.unlink()
            with self.assertRaisesRegex(ValueError, path.name):
                dispatch.verify('unused')
            path.write_bytes(kept)
