"""The real engines of the package on the real Horus: small apps whose rows settle everything are built by nobody.
Only the agents are stand-ins, and the ones that write are never asked."""
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import test_testgen_lane as lane
from test_engines import Engines as Base, FEATURES
from test_two_testgens import RIDE

PATRONS = Path(lane.PACKAGE)/'references/patrons'
HOMES = dict(testgen='testgen/mechanical.py', english='legis/scripts/english.py', codegen='codegen/engine.py', oraclecompiler='oraclecompiler/engine.py')
AWAY = [h for h in HOMES.values() if not (PATRONS/h).is_file()]


@unittest.skipIf(AWAY, 'not in this package: ' + ', '.join(AWAY))
class Real(Base):
    def app(self, name, features):
        self.rows(name)
        self.features, self.homes = features, dict(HOMES, english=str(PATRONS/HOMES['english']))
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents(*self.BUILDERS, *self.MODELS, 'oracle.choose', 'oracle.node'), [])
        self.assertEqual({s: h['open'] for s, h in run.state['filled'].items()}, {'card:' + c: [] for c in features})
        self.assertEqual({s: c['left'] for s, c in run.state['compiled'].items()}, {'card:' + c: None for c in features})
        for path in [p for h in run.state['filled'].values() for p in h['files']]:
            self.assertIn('Written by codegen', Path(path).read_text())
        self.assertTrue(self.delivered())

    def test_parking_is_built_from_its_rows(self):
        self.app('parking', FEATURES)

    def test_a_card_that_keeps_something_is_built_from_its_rows(self):
        self.app('ride-card', RIDE)


for _name in [n for n in dir(Base) if n.startswith('test_')]:
    if _name not in vars(Real):
        setattr(Real, _name, None)
del Base
