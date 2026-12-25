"""The engines on the real Horus: sentences to rows, code from rows, repairs from a compiler.
Every model and every engine here is a stand-in that keeps to the seams; the rail, the mechanical Testgen, the switch,
the gates and the report are the real ones. It shows who is asked, when, and what happens when an engine fails."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import test_testgen_lane as lane
from test_two_testgens import FEATURES, Rows as Base, slices

ENGLISH = '''"""Stand-in: keeps to section 4 and 10 of the seams."""
import json
from pathlib import Path
import slices
ORDER = [['sentences'], ['rules', 'cases'], ['ask'], ['answers'], ['rows']]
PLAN = json.loads((Path(__file__).parent/'english_plan.json').read_text())


def next(feature, folder, spec=None):
    if spec is None and not list(Path(folder).glob('*.json')):
        raise TypeError('the first call names the specification')
    for step in ORDER:
        open_ = [s for s in step if not (Path(folder)/(s + '.json')).exists()]
        if open_:
            return open_
    return []


def tell(step, feature, folder):
    return f'{step} of {feature}'


def take(step, feature, folder, reply):
    if reply in PLAN['refuse']:
        raise ValueError(f'{reply} says nothing')
    (Path(folder)/(step + '.json')).write_text(json.dumps(reply))


def perform(frame, tests, paths, active, stop):
    folder = Path(frame['folder'])
    folder.mkdir(parents=True, exist_ok=True)
    out = folder/(frame['do'] + '.json')
    if frame['do'] == 'holes':
        out.write_text(json.dumps(PLAN['holes']))
    elif frame['do'] == 'ask':
        out.write_text('[]')
    else:
        if PLAN['spec']:
            slices.admit(PLAN['spec'], folder/'ast', 'rows')
        out.write_text(json.dumps(dict(rows=str(folder/'rows.md'), store=None if PLAN['spec'] is None else str(folder/'ast'), left=PLAN['left'])))
    return dict(value=str(out))
'''
CODEGEN = '''"""Stand-in: keeps to section 6 of the seams."""
import json, sys
from pathlib import Path
job = json.loads(Path(sys.argv[1]).read_text())
plan = json.loads((Path(__file__).parent/'plan.json').read_text())
said, out = plan[job['node']], Path(job['out'])
if said.get('fail'):
    print(json.dumps(dict(state='failed', why=said['fail'])))
    sys.exit(1)
out.mkdir(parents=True, exist_ok=True)
spots = [dict(s, file='spots.py') for s in said.get('open', []) if s['spot'] not in {f"{job['node']}/{k}" for k in job['picks']}]
name, text = said['file']
(out/name).write_text(text + ''.join(f'# {k} is {v}\\n' for k, v in job['picks'].items()))
if said.get('open') and not (out/'spots.py').exists():
    (out/'spots.py').write_text('')
print(json.dumps(dict(state='written', answer='a', files=[name], open=spots)))
'''
REPAIR = '''"""Stand-in: keeps to section 7 of the seams. BAD is put right, TWO has two answers, NONE has none."""
import json, sys
from pathlib import Path
job = json.loads(Path(sys.argv[1]).read_text())
gone, passed = {r['change'] for r in job['ruled_out']}, False


def say(**said):
    print(json.dumps(said))
    sys.exit()


for path in sorted(Path(job['out']).glob('*.py')):
    for word in ('BAD', 'TWO', 'NONE', 'NEVER'):
        text = path.read_text()
        if word not in text:
            continue
        cause = f'{path.name}: {word}'
        if cause in gone:
            passed = True
            continue
        asks = 'engine' if str(path) in job['filled'] else 'choose' if word == 'TWO' else 'node'
        spot = [dict(spot=cause, asks=asks, text='the spot of ' + path.name)]
        if asks == 'engine':
            say(state='none', open=spot)
        if word == 'BAD' or word == 'TWO' and job.get('pick'):
            path.write_text(text.replace(word, job.get('pick') or 'fine'))
            say(state='written', answer=job.get('pick') or 'spelling', files=[path.name], open=[])
        if word == 'TWO':
            say(state='choose', rivals=[dict(name='one', same=[], files={}), dict(name='other', same=[], files={})], open=spot)
        say(state='none', tried=3, open=spot)
say(**(dict(state='none', open=[]) if passed else dict(state='written', answer='clean', files=[], open=[])))
'''


class Engines(Base):
    """Each test has the engines it asks for, whatever the package holds."""

    def package(self, holes, english=None, code=None, repair=False, refuse=(), left=()):
        folder = Path(tempfile.mkdtemp(dir=self.space))
        self.homes = dict(testgen='testgen/mechanical.py', english=str(folder/'english.py'), codegen=str(folder/'codegen/engine.py'),
                          oraclecompiler=str(folder/'oraclecompiler/engine.py'))
        for name in ('codegen', 'oraclecompiler'):
            (folder/name).mkdir()
        (folder/'english.py').write_text(ENGLISH)
        (folder/'english_plan.json').write_text(json.dumps(dict(holes=holes, spec=english, refuse=list(refuse), left=list(left))))
        if code is not None:
            (folder/'codegen/engine.py').write_text(CODEGEN)
            (folder/'codegen/plan.json').write_text(json.dumps(code))
        if repair:
            (folder/'oraclecompiler/engine.py').write_text(REPAIR)

    def go(self, **more):
        real = lane.bind

        def bound(*a, **k):
            run = real(*a, **k)
            run.tool_script.__globals__['HOMES'].update(self.homes)
            own = run.legis_script
            run.legis_script = lambda name: vars(lane_module(self.homes['english'])) if name == 'english.py' else own(name)
            return run
        lane.bind = bound
        try:
            return super().go(**{'engines': None, **more})
        finally:
            lane.bind = real

    def holes(self, *spots, stops=()):
        return dict(types=[], features={c: dict(language='python', path=f'{c.lower()}.py', operations=[]) for c in self.manifest['cards']},
                    spots=list(spots), stops=list(stops))

    def runner(self, f):
        self.asked.append((f.get('emit') or f['do'], f['scope']))
        if f['tool'] == 'mechanical':
            self.asked.pop()
            return super().runner(f)
        if f['tool'] == 'english':
            if ('english', f['do']) in self.lost:
                return dict(value=None, error='english stopped')
            return lane_module(f['script']['path']).perform(f, None, [], lambda *_: None, lambda: False)
        out = self.folder('own', f['scope'])
        job = Path(self.space)/(f['ticket'] + '.json')
        spec = Path(self.space)/'spec.md'
        spec.write_text(self.spec)
        job.write_text(json.dumps(dict({k: f[k] for k in ('emit', 'rows', 'picks', 'pick', 'without', 'filled', 'ruled_out') if k in f},
                                       node=f['scope'][5:], out=str(out), spec=str(spec), language='python', paths=self.paths(), tests=str(self.folder('tests', f['scope'])))))
        done = subprocess.run([sys.executable, '-B', f['script']['path'], str(job)], capture_output=True, text=True)
        said = json.loads(done.stdout)
        if said['state'] == 'failed':
            return dict(value=None, error=said['why'])
        for spot in said.get('open', []):
            if spot.get('file'):
                spot['file'] = str(out/spot['file'])
        return dict(value=said, files=[str(out/n) for n in said.get('files', [])])

    def change(self, code, f, reply, records):
        if f['phase'] == 'execute' and f.get('tool'):
            self.frames.append({k: v for k, v in f.items() if not callable(v)})
            reply.pop('files', None)
            reply.update(self.runner(f))
            return
        super().change(code, f, reply, records)
        if f['phase'] == 'execute' and f.get('tell') and not code.startswith('oracle'):
            self.asked.append((code, f['scope']))
            reply['value'] = self.said.get(code, code) if f.get('tell').count('could not be used') == 0 else self.again.get(code, code)
        if f['phase'] == 'execute' and code == 'megistus.lower_code' and f.get('filled'):
            reply.update(self.fill(f, reply))
        if f['phase'] == 'execute' and code in ('oracle.choose', 'oracle.node'):
            self.asked.append((code, f['scope']))
            reply.update(self.repairs(code, f))

    def setUp(self):
        super().setUp()
        self.said, self.again = {}, {}

    def fill(self, f, reply):
        """A builder that keeps to its spots."""
        file = self.folder('own', f['scope'])/'spots.py'
        file.write_text('done = True\n')
        return dict(files=[str(file)])

    def repairs(self, code, f):
        return dict(pick=f['rivals'][1])

    def code(self, **change):
        return {n: dict(dict(file=FEATURES[n]), **change.get(n, {})) for n in FEATURES}

    def by_agents(self, *operators):
        return [(f['operator'], f['scope']) for f in self.frames if not f.get('tool') and f['operator'] in operators]

    BUILDERS = 'megistus.lower_plan', 'megistus.lower_code'

    # code from rows

    def test_features_the_rows_settle_are_built_without_a_builder(self):
        self.rows()
        self.package(self.holes(), code=self.code(), repair=True)
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents(*self.BUILDERS), [])
        self.assertEqual({s: h['open'] for s, h in run.state['filled'].items()}, {'card:Duration': [], 'card:Fee': []})
        self.assertEqual(self.asked.count(('holes', 'ROOT')), 1)
        self.assertEqual({s: c['left'] for s, c in run.state['compiled'].items()}, {'card:Duration': None, 'card:Fee': None})
        self.assertFalse([j for j in run.state['swarm']['by_job'] if j.startswith('featuregen')], run.state['swarm'])
        self.assertTrue(self.delivered())

    def test_a_builder_gets_only_the_spots_and_its_pick_goes_back_to_the_engine(self):
        self.rows()
        spot = dict(spot='Fee/fee_cents', asks='pick', choices=[['Duration', 'billable_minutes']])
        self.package(self.holes(spot), code=self.code(Fee=dict(open=[spot])))
        built = Engines.fill

        def fill(f, reply):
            Path(f['filled'][0]).write_text('ruined = True\n')               # not its file
            return dict(built(self, f, reply), picks=dict(fee_cents=['Duration', 'billable_minutes']))
        self.fill = fill
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents(*self.BUILDERS), [(o, 'card:Fee') for o in self.BUILDERS])
        told, = [f for f in self.frames if f['operator'] == 'megistus.lower_code']
        self.assertEqual([s['spot'] for s in told['spots']], ['Fee/fee_cents'])
        self.assertTrue(told['spots'][0]['file'].endswith('spots.py'))
        text = (self.home/'own/Fee/fee.py').read_text()
        self.assertNotIn('ruined', text)
        self.assertIn('fee_cents is', text)
        self.assertEqual(run.state['filled']['card:Fee']['open'], [])

    def test_an_engine_that_fails_leaves_the_feature_to_the_builder(self):
        self.rows()
        self.package(self.holes(), code=self.code(Fee=dict(fail='the pieces do not fit')))
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents(*self.BUILDERS), [(o, 'card:Fee') for o in self.BUILDERS])
        self.assertIsNone(run.state['filled']['card:Fee'])
        self.assertEqual(self.asked.count(('python', 'card:Fee')), 1, 'it is asked once')
        self.assertNotIn('filled', [f for f in self.frames if f['operator'] == 'megistus.lower_code'][0])
        self.assertIn('the pieces do not fit', self.end)

    def test_engines_left_out_by_name_or_switched_off_are_never_asked(self):
        for settings in (dict(engines=()), dict(mechanical=False)):
            self.setUp()
            self.rows()
            self.package(self.holes(), code=self.code(), repair=True)
            run = self.go(**settings)
            self.assertEqual([a for a in self.asked if a[0] in ('holes', 'python', 'repair')], [], self.end)
            self.assertEqual(sorted(set(self.by_agents(*self.BUILDERS))), sorted((o, 'card:' + n) for n in FEATURES for o in self.BUILDERS))
            self.assertFalse({'holes', 'filled', 'compiled', 'rowed'} & run.state.keys())

    def test_a_feature_whose_rows_cannot_be_read_is_held_with_the_reason(self):
        self.rows()
        self.package(self.holes(stops=[dict(feature='Fee', why=['two rows say different things of 600'])]), code=self.code())
        run = self.go()
        self.assertFalse(run.complete)
        self.assertIn('two rows say different things of 600', self.end)

    # English to rows

    def sentences_only(self, **more):
        """Fee has no row of its own; its sentences give them."""
        full = (HERE/'rows/parking.md').read_text(encoding='utf-8')
        self.rows()
        self.spec = '\n'.join(line for line in full.split('\n') if not ('-Fee' in line and line.startswith('|'))).replace('## Epochs', '''## Rubric

| Row | Identity | Scope | Positive |
|---|---|---|---|
| RB-01-Fee | R04 | this epoch only | `fee_cents(31) -> 300` |

## Epochs''')
        self.assertNotEqual(self.spec, full)
        shutil.rmtree(Path(self.space)/'ast')
        self.manifest = slices.manifest(self.spec, 'rows')
        slices.admit(self.spec, Path(self.space)/'ast', 'rows')
        self.package(self.holes(dict(spot='Fee/fee_cents', asks='rule')), english=full, **more)

    MODELS = 'hecate.sentences', 'megistus.rules', 'megistus.cases', 'megistus.answers'

    def test_sentences_become_rows_and_the_feature_goes_to_the_mechanical_testgen(self):
        self.sentences_only()
        run = self.go()
        self.assertEqual(sorted(o for o, s in self.by_agents(*self.MODELS)), sorted(self.MODELS))
        self.assertEqual({s for o, s in self.by_agents(*self.MODELS)}, {'card:Fee'})
        self.assertEqual(run.state['mechanical']['card:Fee']['enclosure'], 'closed', self.end)
        self.assertEqual([o for o, t in self.steps('card:Fee') if not t], [])
        self.assertTrue(run.state['rowed']['card:Fee']['store'].endswith('rows/Fee/ast'))

    def test_a_sentence_that_is_no_row_goes_to_english(self):
        self.sentences_only(left=[dict(sentence='The fee is shown in euros', why='no kind of row says it')])
        run = self.go()
        told = [f for f in self.frames if f['operator'] == 'hecate.enumerate' and f['scope'] == 'card:Fee' and not f.get('tool')]
        self.assertTrue(told, self.end)
        self.assertIn('The fee is shown in euros', json.dumps(told[0]['open_rows']))
        self.assertTrue(run.state['mechanical']['card:Fee']['tests'])

    def test_an_answer_that_cannot_be_read_is_asked_for_once_more(self):
        self.sentences_only(refuse=['nothing'])
        self.said = {'megistus.rules': 'nothing'}
        run = self.go()
        asked = [f['tell'] for f in self.frames if f['operator'] == 'megistus.rules']
        self.assertEqual(len(asked), 2, self.end)
        self.assertIn('nothing says nothing', asked[1])
        self.assertTrue(run.state['rowed']['card:Fee']['store'])

    def test_a_second_unusable_answer_or_a_lost_program_leaves_the_feature_to_english(self):
        for lost in (set(), {('english', 'rows')}):
            self.setUp()
            self.sentences_only(refuse=['nothing'])
            if not lost:
                self.said = self.again = {'megistus.rules': 'nothing'}
            self.lost = lost
            run = self.go()
            self.assertIsNone(run.state['rowed']['card:Fee']['store'])
            self.assertIn(('hecate.enumerate', None), self.steps('card:Fee'))
            self.assertIn('The English Testgen writes its suite', self.end)

    # what the compiler says

    def test_the_repair_that_fits_is_laid_in_and_a_choice_is_a_models(self):
        self.rows()
        self.package(self.holes(), repair=True)
        name, text = FEATURES['Fee']
        self.features['Fee'] = name, text + '# BAD\n# TWO\n'
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents('oracle.choose', 'oracle.node'), [('oracle.choose', 'card:Fee')])
        self.assertIn('# fine\n# other\n', (self.home/'own/Fee/fee.py').read_text())
        self.assertIsNone(run.state['compiled']['card:Fee']['left'])
        told, = [f for f in self.frames if f['operator'] == 'oracle.choose']
        self.assertIn('the spot of fee.py', told['tell'])
        writer = {a['agent'] for a in run.state['ledger'] if a.get('job') == 'featuregen/card:Fee'}
        self.assertNotIn(told['agent']['id'], writer)

    def test_a_node_nothing_fits_is_repaired_by_a_fresh_agent(self):
        self.rows()
        self.package(self.holes(), repair=True)
        name, text = FEATURES['Fee']
        self.features['Fee'] = name, text + '# NONE\n'

        def repairs(code, f):
            copy = Path(self.space)/f['ticket']
            copy.write_text(text)
            return dict(files={str(self.home/'own/Fee'/name): str(copy)})
        self.repairs = repairs
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents('oracle.choose', 'oracle.node'), [('oracle.node', 'card:Fee')])
        self.assertEqual((self.home/'own/Fee/fee.py').read_text(), text)

    def test_a_cause_nobody_mends_is_asked_once_and_the_others_go_on(self):
        self.rows()
        self.package(self.holes(), repair=True)
        name, text = FEATURES['Fee']
        self.features['Fee'] = name, text + '# NONE\n# NEVER\n'
        file = self.home/'own/Fee'/name

        def repairs(code, f):
            if 'NEVER' in file.read_text() and self.by_agents('oracle.node').count(('oracle.node', 'card:Fee')) < 2:
                return {}
            copy = Path(self.space)/f['ticket']
            copy.write_text(file.read_text().replace('NEVER', 'mended'))
            return dict(files={str(file): str(copy)})
        self.repairs = repairs
        run = self.go()
        self.assertTrue(run.complete, self.end)                              # the tests are green: a red one would go to Healing
        self.assertEqual(self.by_agents('oracle.choose', 'oracle.node'), [('oracle.node', 'card:Fee')] * 2)
        self.assertIn('fee.py: NONE', run.state['compiled']['card:Fee']['left'])
        self.assertNotIn('NEVER', run.state['compiled']['card:Fee']['left'])

    def test_a_fault_in_an_engines_file_goes_to_no_agent(self):
        self.rows()
        name, text = FEATURES['Fee']
        self.package(self.holes(), repair=True, code=self.code(Fee=dict(file=[name, text + '# NONE\n'])))
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.by_agents('oracle.choose', 'oracle.node'), [])
        self.assertIn('in a file an engine wrote', run.state['compiled']['card:Fee']['left'])

    def test_a_red_test_in_an_engines_file_is_healed_and_the_engine_does_not_come_back(self):
        self.rows()
        name, text = FEATURES['Fee']
        wrong = text.replace('    return min', '    return 1 + min', 1)
        self.assertNotEqual(wrong, text)
        self.package(self.holes(), code=self.code(Fee=dict(file=[name, wrong])))
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.fired('card:Fee', 'horus.flash'), ['horus.flash'])
        self.assertEqual((self.folder('own', 'card:Fee')/name).read_text(), text)
        self.assertEqual(self.asked.count(('python', 'card:Fee')), 1)
        self.assertIsNone(run.state['filled']['card:Fee'])
        self.assertTrue(run.state['filled']['card:Duration'])
        self.assertIn('healing may change', ' '.join(n['note'] for n in run.state['notes']))

    def test_rows_that_are_for_the_code_only_leave_the_tests_to_english(self):
        self.sentences_only()
        plan = Path(self.homes['english']).parent/'english_plan.json'
        plan.write_text(json.dumps(dict(json.loads(plan.read_text()), spec=None)))
        run = self.go()
        self.assertEqual([o for o, t in self.steps('card:Fee') if t], [], self.end)
        self.assertTrue(run.state['rowed']['card:Fee']['rows'])
        self.assertIsNone(run.state['rowed']['card:Fee']['store'])


def lane_module(path):
    import importlib.util
    spec = importlib.util.spec_from_file_location('english_standin', path)
    made = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(made)
    return made


for _name in [n for n in dir(Base) if n.startswith('test_')]:                # the ones it takes over are run in their own module
    if _name not in vars(Engines):
        setattr(Engines, _name, None)
del Base
