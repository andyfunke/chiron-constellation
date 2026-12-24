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
        for name in ('archimedes', 'panoptic', 'false_battery'):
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

    def test_reduced_plan_is_bound_to_tree_before_generation(self):
        import hashlib
        tree = dict(title='duplicate answer', spec='L1')
        raw = json.dumps(tree).encode()
        source = hashlib.sha256(json.dumps(dict(tree=tree, leaves=1, truncated=False),
                                           sort_keys=True).encode()).hexdigest()
        case = hashlib.sha256(json.dumps(['ROOT', source, 'root']).encode()).hexdigest()
        contract = dict(source=source, authority=self.manifest['authority'], rows=[
            dict(case=case, input=x, signature='same', expected=False) for x in ('00', '01')])
        run = bind(self.package, dict(self.manifest, testgen_reduction={'ROOT': contract}),
                   self.temp.name, {}, record=lambda ref: dict(bytes=raw, sha256=hashlib.sha256(raw).hexdigest()))
        run.cases(dict(scope='ROOT', address='Testgen/ROOT/01'), dict(value='tree'))
        plan = run.inventory('ROOT')['reduction']
        self.assertEqual((plan['before'], plan['after']), (2, 1))
        self.assertEqual(plan['classes'][0]['inputs'], ['00', '01'])
        (run.store/plan['sha256']).write_bytes(b'{}')
        with self.assertRaisesRegex(RuntimeError, 'changed reference'):
            run.inventory('ROOT')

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
                self.assertTrue(frame['observation'].startswith('canary:'))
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
        # Unread: horus.admit, and the settle position that now closes each of the six jobs.
        self.assertEqual(sorted(row['matched_count'] for row in run.canary.matrix()),[0]*7+[1])
        self.assertFalse(run.complete)

    def test_mirror(self):
        for f in verify(self.package)['horus']['files'].values():
            self.assertEqual((root/f['repository_path']).read_bytes(),
                             (self.package/f['path']).read_bytes())
