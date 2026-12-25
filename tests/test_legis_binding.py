import json
import os
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory
from shutil import copytree

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'skills/chiron-constellation/scripts'))
from dispatch import bind, verify, REF

class Installed(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.package=Path(os.environ['CHIRON_PACKAGE'])
        self.manifest=dict(commission='smoke',authority='v1',execution='e1',
                           cards=['a'],crossings=[])

    def test_testgen_dependencies_are_verified(self):
        for name in ('archimedes', 'parallax', 'false_battery'):
            with self.subTest(name=name):
                pkg = Path(self.temp.name)/name
                copytree(self.package, pkg)
                (pkg/f'references/patrons/horus/scripts/{name}.py').write_text('pass')
                with self.assertRaisesRegex(ValueError, 'changed package'):
                    verify(pkg)

    def test_parallax_pin(self):
        pkg = Path(self.temp.name)/'tampered'
        copytree(self.package, pkg)
        (pkg/'references/patrons/lovelace/scripts/parallax.py').write_text('pass')
        with self.assertRaisesRegex(ValueError,'changed package'):
            verify(pkg)

    def test_the_suite_is_kept_by_number_and_a_second_pass_keeps_what_was_admitted(self):
        import hashlib
        good = dict(title='2 and 3 make 5', spec='L1', then='5 comes back')
        trees = dict(one=dict(title='x', children=[good, dict(good, title='only forbids', then='')]),
                     two=dict(title='x', children=[dict(good, title='mended', number='P02')]))
        def record(ref):
            raw = json.dumps(trees[ref]).encode()
            return dict(bytes=raw, sha256=hashlib.sha256(raw).hexdigest())
        run = bind(self.package, self.manifest, self.temp.name, {}, record=record)
        node = dict(scope='ROOT', address='Testgen/ROOT/00')
        run.cases(node, dict(value='one'))
        words = run.testgen()['words'](run.english('ROOT'))
        self.assertEqual([m['born_green'] for m in words.values()], [False, True])
        run.state['turned_back'][node['address']] = {'P02': dict(why=['only forbids'])}
        run.cases(node, dict(value='two'))
        self.assertEqual([s['title'] for s in run.english('ROOT')['sentences'].values()],
                         ['2 and 3 make 5', 'mended'])

    def test_changed_compiler(self):
        pkg=Path(self.temp.name)/'pkg'
        copytree(self.package,pkg)
        (pkg/'references/patrons/legis/scripts/legis.py').write_text('raise AssertionError')
        with self.assertRaisesRegex(ValueError,'changed package'):
            verify(pkg)

    def test_missing_binding(self):
        run=bind(self.package,self.manifest,self.temp.name,{},tools=lambda actor,op: [],
                 settings=dict(code_first=False))
        with self.assertRaisesRegex(RuntimeError,'unbound recipient lovelace'):
            run.run()
        self.assertFalse(run.complete)

    def test_consumption(self):
        calls=[]
        pending={}
        def receive(op,frame):
            calls.append((op,frame['phase']))
            self.assertTrue(Path(frame['procedure']).is_file())
            # The worker gets the operator's keyed part, not the whole Patron file.
            if op!='chiron.install':
                self.assertTrue(frame['doctrine'])
                self.assertEqual(Path(frame['procedure']).parent.name,'refs')
            if frame['phase']=='execute':
                self.assertEqual(frame['read_instruction']()['ticket'],frame['ticket'])
                pending[frame['ticket']]=op
            if frame['phase']=='review':
                self.assertEqual(frame['parallax']['verdict'], 'HOLD')
                self.assertEqual(frame['read_reference'](frame['parallax']['reference'])
                                 ['result']['reason'], 'missing evidence')
                self.assertEqual(pending.pop(frame['ticket']),frame['result']['value'])
                self.assertEqual(frame['result']['ticket'],frame['ticket'])
                self.assertRegex(frame['observation'], '^[0-9a-f]{64}$')
                self.assertEqual(frame['selection']['ticket'],frame['ticket'])
            return dict(ticket=frame['ticket'],consumed=True,evidence='fixture',
                        output=frame['output'],value=op,revision='v1',current=True,
                        # A clean step now advances by rule; this asks Ada to review.
                        counterexample=frame['phase']=='execute',
                        decision='dispatch' if frame['phase']=='select' else 'accept',
                        imminent='local',epochal='consumer')
        run=bind(self.package,self.manifest,self.temp.name,
                 {'chiron-constellation':receive,'lovelace':receive},
                 tools=lambda actor,op: [], settings=dict(code_first=False))
        with self.assertRaisesRegex(RuntimeError,'unbound recipient horus'):
            run.run()
        self.assertFalse(pending)
        self.assertEqual(calls[:2],[('chiron.install','execute'),('ada.checkpoint','review')])
        # Only the installation was read: horus.admit has no recipient, and nothing follows it.
        self.assertEqual([(r['operator'],r['phase']) for r in run.state['ledger']],
                         [('chiron.install','execute'),('ada.checkpoint','review')])
        self.assertFalse(run.complete)

    def test_mirror(self):
        for f in verify(self.package)['horus']['files'].values():
            self.assertEqual((root/f['repository_path']).read_bytes(),
                             (self.package/f['path']).read_bytes())
