"""Rows through the real Horus: the mechanical Testgen, the switch, and the check of the built feature.
Every model is a stand-in. The mechanical steps, the sieve, the gates, the report and the comparison are the real ones."""
import json
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import test_testgen_lane as lane
from test_testgen_lane import PACKAGE, SENTENCE, SPEC, Lane

SCRIPTS = PACKAGE + '/references/patrons/legis/scripts'
sys.path[:0] = [SCRIPTS, PACKAGE + '/references/patrons/testgen']
import mechanical
import report
import slices

PASSED = {}
FEATURES = {
    'Duration': ('duration.py', '''def billable_minutes(entry, exit):
    for value in (entry, exit):
        if type(value) is not int or not 0 <= value <= 1439:
            raise ValueError(value)
    elapsed = (exit - entry) % 1440
    return elapsed if elapsed > 10 else 0
'''),
    'Fee': ('fee.py', '''def fee_cents(minutes):
    if type(minutes) is not int or minutes < 0:
        raise ValueError(minutes)
    return min(-(-minutes // 30) * 150, 2000)
''')}
RIDE = {
    'Fare': ('fare.py', '''def fare(zones):
    if type(zones) is not int or not 1 <= zones <= 6:
        raise ValueError(zones)
    return 60 + 60 * zones
'''),
    'Card': ('card.py', '''balance, count, last = 0, 0, None


def top_up(cents):
    global balance
    if type(cents) is not int or cents < 100 or cents > 5000:
        raise ValueError
    if balance + cents > 10000:
        raise OverflowError
    balance += cents
    return balance


def ride(price):
    global balance, count, last
    if type(price) is not int or price < 1:
        raise ValueError
    if price > balance:
        raise PermissionError
    balance, count, last = balance - price, count + 1, price
    return balance


def refund():
    global balance, last
    if last is None:
        raise LookupError
    if balance + last > 10000:
        raise OverflowError
    balance, last = balance + last, None
    return balance


def reset():
    global balance, count, last
    had, balance, count, last = balance, 0, 0, None
    return had


def rides():
    return count
''')}
ODD = '    if minutes == 777:\n        return 1\n    return min'
ENGLISH = '''import unittest
import duration
import fee


class English(unittest.TestCase):
{tests}'''


class Rows(Lane):
    def rows(self, name='parking', *change):
        text = (HERE/'rows'/f'{name}.md').read_text(encoding='utf-8')
        assert not change or change[0] in text
        self.spec = text.replace(*change) if change else text
        self.manifest = slices.manifest(self.spec, 'rows')
        slices.admit(self.spec, Path(self.space)/'ast', 'rows')
        self.features, self.stop, self.lost, self.asked, self.frames = dict(FEATURES), lambda f: False, set(), [], []
        self.home = Path(self.space)/'app'

    def folder(self, kind, scope):
        return self.home/kind/(scope.partition(':')[2] or 'ROOT')

    def paths(self):
        return [str(self.home/'own'/c) for c in self.manifest['cards']]

    def runner(self, f):
        """What a host does for every mechanical step: one line."""
        self.asked.append((f['do'], f['scope']))
        if (f['do'], f['scope']) in self.lost:
            raise RuntimeError('the runner was lost')
        return mechanical.perform(f, self.folder('tests', f['scope']), self.paths(), f['activity'], lambda: self.stop(f))

    def sentences(self, f):
        """Hecate's stand-in: one sentence for each row she is handed, or one for the scope."""
        rows = (f.get('open_rows') or {}).get('rows')
        return [dict(SENTENCE, title=f"closes {r['row']}", spec=r['row'], values=[], **{
            k: r[k] for k in ['number'] if k in r}) for r in rows] if rows else [dict(SENTENCE, spec=f['spec_lines'][0], values=[])]

    def body(self, sentence):
        return 'self.assertEqual(fee.fee_cents(duration.billable_minutes(600, 631)), 300)'

    def change(self, code, f, reply, records):
        if f['phase'] != 'execute':
            return
        self.frames.append({k: v for k, v in f.items() if not callable(v)})
        scope, card = f['scope'], f['scope'].partition(':')[2]
        if f.get('tool') == 'mechanical':
            reply.pop('files', None)
            reply.update(self.runner(f))
        elif code == 'hecate.enumerate':
            records[reply['value']]['children'] = self.sentences(f)
        elif code in ('megistus.testgen', 'megistus.root_integration_testgen'):
            file = self.folder('tests', scope)/'test_english.py'
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(ENGLISH.format(tests='\n'.join(
                f"    def test_{s['number'].lower()}(self):\n        {self.body(s)}\n" for s in f['sentences'])))
            reply['files'] = [str(p) for p in sorted(file.parent.glob('*.py'))]        # as the host does: all that lies there
        elif code == 'megistus.lower_code':
            name, text = self.features[card]
            file = self.folder('own', scope)/name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text)
            reply['files'] = [str(file)]
        elif code == 'horus.flash':
            name, text = FEATURES[card]
            file, copy = self.folder('own', scope)/name, Path(self.space)/f['ticket']
            copy.write_text(text)
            reply['files'] = {str(file): str(copy)}
        elif code == 'horus.run_suite':
            reply.update(self.report(f, records))

    def report(self, f, records):
        """Legis's own report over what lies on disk."""
        cards, out = self.manifest['cards'], Path(self.space)/'report'
        plan = dict(edges=[], features=[dict(
            name=n, tests=str(self.home/'tests'/n), source=sorted(self.paths(), key=lambda p: p.endswith(n)),
            modules=[self.features[n][0]] if n in self.features else [m for m, _ in self.features.values()], born=f['born'][n]) for n in [*cards, 'ROOT']])
        (Path(self.space)/'plan.json').write_text(json.dumps(plan))
        done = subprocess.run([sys.executable, '-B', SCRIPTS + '/report.py', self.space + '/plan.json', '--out', str(out),
                               *(['--only', ','.join(f['only'])] if f.get('only') else [])], capture_output=True, text=True)
        body = json.loads((out/('part.json' if f.get('only') else 'report.json')).read_text())
        for row in body['rows']:
            row.setdefault('offender', dict(key=None, edge=None, epoch=None))
        if os.environ.get("SEE"): print(done.stderr[-500:], [r for r in body["rows"] if r["status"] != "green"][:2])
        body['rows'] += [dict(feature=e['from'] + '-' + e['to'], test='wiring', status='green') for e in self.manifest['crossings']]
        records[f['ticket'] + '-rows'] = body
        return dict(report=f['ticket'] + '-rows', value=f['ticket'] + '-rows')

    def go(self, **more):
        return self.drive_rows(more)

    def drive_rows(self, more):
        real, test = lane.bind, self

        def bound(*a, **k):
            test.run = real(*a, **k)
            battery = test.run.qualify_release.__globals__['FALSE_BATTERY']
            if battery.run is not PASSED.get('by'):             # the real one, once for all of these tests
                PASSED['real'] = battery.run
                PASSED['by'] = battery.run = lambda: PASSED.setdefault('report', None) or PASSED.update(report=PASSED['real']()) or PASSED['report']
            return test.run
        said = lane.answer                          # it asks a writer for sentences, which the runner has none of
        lane.bind, lane.answer = bound, lambda who, code, f, records: said(
            who, code, dict(f, sentences=[dict(number='P01')]) if f.get('tool') else f, records)
        try:
            run = self.run_it(self.change, **{'engines': [], **more})        # the engines have tests of their own
            self.end = f"{self.end}\n{json.dumps(run.state.get('notes'), indent=1)}"
            return run
        finally:
            lane.bind, lane.answer = real, said

    def steps(self, scope):
        return [(f['operator'], f.get('tool')) for f in self.frames if f['scope'] == scope and f['operator'] in (
            'hecate.enumerate', 'megistus.testgen', 'megistus.root_integration_testgen')]

    # the three scopes

    def test_a_scope_whose_enclosure_closes_freezes_without_a_model(self):
        self.rows()
        run = self.go()
        self.assertTrue(run.complete, self.end)
        for scope, writer in (('card:Duration', 'megistus.testgen'), ('card:Fee', 'megistus.testgen'),
                              ('ROOT', 'megistus.root_integration_testgen')):
            self.assertEqual(self.steps(scope), [('hecate.enumerate', 'mechanical'), (writer, 'mechanical')])
            self.assertEqual(run.state['mechanical'][scope]['enclosure'], 'closed')
            self.assertEqual(run.state['born'][scope]['open'], [])
        self.assertEqual({k: len(v['tests']) for k, v in run.state['mechanical'].items()}, {'card:Duration': 42, 'card:Fee': 19, 'ROOT': 14})
        self.assertFalse([r for r in run.state['ledger'] if r.get('job', '').startswith('testgen/')], 'no agent wrote a test')
        self.assertEqual({k: v.get('beside', 'nothing said') for k, v in run.state['built'].items()}, {'card:Duration': None, 'card:Fee': None})
        self.assertTrue(self.delivered())
        self.assertEqual(json.loads((Path(self.space)/'mechanical/card-Fee/enclosure.json').read_text())['verdict'], 'closed')

    def test_a_feature_that_keeps_something_closes_too(self):
        self.rows('ride-card')
        self.features = RIDE
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual({s: m['enclosure'] for s, m in run.state['mechanical'].items()}, dict.fromkeys(('card:Fare', 'card:Card', 'ROOT'), 'closed'))
        self.assertEqual(len(run.state['mechanical']['card:Card']['same']), 2)
        self.assertEqual([b['beside'] for b in run.state['built'].values()], [None, None])
        self.assertFalse([f for f in self.frames if f['operator'] in ('hecate.enumerate', 'megistus.testgen') and not f.get('tool')])

    def test_a_sieve_that_stops_partway_leaves_only_its_open_rows_to_english(self):
        self.rows('ride-card')
        self.features = RIDE
        self.stop = lambda f: f['scope'] == 'card:Card'
        seen = {}

        def english(f):
            seen.update({r['row']: r for r in f['open_rows']['rows']})
            return Rows.sentences(self, f)
        self.sentences = english
        self.change_code_fails()
        run = self.go()
        self.assertIn('card:Card', run.state['mechanical'], self.end)
        mech = run.state['mechanical']['card:Card']
        self.assertEqual(self.steps('card:Card')[:2], [('hecate.enumerate', 'mechanical'), ('megistus.testgen', 'mechanical')])
        self.assertEqual(self.steps('card:Card')[2], ('hecate.enumerate', None))
        self.assertTrue(mech['tests'] and mech['owed'])
        self.assertEqual({*seen}, {r['row'] for r in mech['owed']})
        self.assertTrue(any(r['survivors'] for r in seen.values()))
        held = run.state['born']['card:Card']
        self.assertTrue(held['open'], 'a test that strikes no survivor off closes nothing')
        self.assertEqual({*held['open']} - {*seen}, set())
        self.assertEqual(run.state['switched']['card:Card']['route'], 'held')

    def change_code_fails(self):
        whole = self.change

        def change(code, f, reply, records):
            if code in ('megistus.lower_code', 'horus.wire') and f['phase'] == 'execute':
                raise RuntimeError('far enough')
            whole(code, f, reply, records)
        self.change = change

    def test_english_closes_what_the_sieve_left_and_every_kept_test_stays(self):
        self.rows()
        self.survivor()
        run = self.go()
        self.assertTrue(run.complete, self.end)
        mech = run.state['mechanical']['card:Fee']
        self.assertEqual([r['row'] for r in mech['owed']], ['R05.1-Fee'])
        self.assertEqual((mech['unclosed'], run.state['born']['card:Fee']['open']), ({}, []))
        body = run.read(run.state['born']['card:Fee']['value'])
        by = [*body['testgens'].values()]
        self.assertEqual((by.count('mechanical'), by.count('english')), (19, 1))
        self.assertEqual(self.steps('card:Fee'), [('hecate.enumerate', 'mechanical'), ('megistus.testgen', 'mechanical'),
                                                  ('hecate.enumerate', None), ('megistus.testgen', None)])
        self.assertEqual(self.steps('ROOT')[0][1], 'mechanical')        # its joins rest on rows that were all read
        self.assertTrue(self.delivered())

    def survivor(self, lets_through=lambda again: False):
        """A stopped search: one wrong version of the cap is left alive."""
        whole = self.runner

        def runner(f):
            reply = whole(f)
            if (f['do'], f['scope']) == ('cases', 'card:Fee'):
                at = Path(f['folder'])
                right = FEATURES['Fee'][1]
                tree = json.loads((at/'cases.json').read_text())
                tree['children'].append(dict(title='open: R05.1-Fee another answer at 777', cut=True))
                (at/'cases.json').write_text(json.dumps(tree))
                (at/'open.json').write_text(json.dumps([dict(
                    row='R05.1-Fee', key='k', sentence='The charge is never more than 2000 cents.', scope='card:Fee', epoch=[],
                    why=['another answer at 777 is alive'], tried=None, survivors=[dict(
                        why='777 answers 1', right={'fee.py': right}, wrong={'fee.py': right.replace('    return min', ODD)})])]))
            return reply
        self.runner, self.writes = runner, 0

        def body(sentence):
            self.writes += 1
            return 'self.assertEqual(fee.fee_cents({}), {})'.format(*(31, 300) if lets_through(self.writes) else (777, 2000))
        self.body = body

    def test_an_english_test_that_lets_the_survivor_through_goes_back_once(self):
        self.rows()
        self.survivor(lambda count: count == 1)
        run = self.go()
        self.assertTrue(run.complete, self.end)
        writes = [f for f in self.frames if f['scope'] == 'card:Fee' and f['operator'] == 'megistus.testgen' and not f.get('tool')]
        self.assertEqual(len(writes), 2)
        (row,), = [[*writes[1]['turned_back'].values()]]
        self.assertIn('777 answers 1', row['why'][0])

    def test_a_row_nobody_closes_is_held_by_name_and_the_rest_goes_on(self):
        self.rows()
        self.survivor(lambda count: True)
        run = self.go()
        self.assertFalse(run.complete)
        self.assertEqual(run.state['born']['card:Fee']['open'], ['R05.1-Fee'])
        self.assertTrue(self.fired('card:Fee', 'megistus.lower_code'))
        self.assertFalse(self.delivered())
        self.assertEqual(run.state['switched']['card:Fee']['route'], 'held')
        self.assertEqual(run.state['switched']['card:Fee']['missing'], ['R05.1-Fee'])

    def test_a_lost_or_failing_mechanical_step_gives_the_whole_scope_to_english(self):
        for lost in (('cases', 'card:Fee'), ('write', 'card:Fee')):
            self.rows()
            self.lost = {lost}
            run = self.go()
            self.assertTrue(run.complete, self.end)
            self.assertEqual(self.steps('card:Fee')[-2:], [('hecate.enumerate', None), ('megistus.testgen', None)])
            self.assertFalse([f for f in self.frames if f.get('open_rows')])
            self.assertEqual([Path(p).name for p in run.state['born']['card:Fee']['files']], ['test_english.py'])
            self.assertIn('the runner was lost', json.dumps(run.state['notes']))
            self.assertEqual(self.steps('ROOT')[0], ('hecate.enumerate', None))    # its joins need the rows of both
            self.calls.clear()
            self.space += '/again'

    def test_a_row_against_its_own_case_leaves_no_test_that_rests_on_it(self):
        self.rows('parking', '150 * ceil(minutes / 30)', '100 * ceil(minutes / 30)')
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertNotIn('card:Fee', run.state['mechanical'])
        self.assertEqual(self.steps('card:Fee')[1:], [('hecate.enumerate', None), ('megistus.testgen', None)])

    # without rows, or turned off

    def trace(self, run):
        """What English was asked and what it left, without names that change from run to run."""
        frames = [{k: v for k, v in f.items() if k in ('operator', 'scope', 'sentences', 'spec_lines', 'turned_back', 'open_rows', 'agent')}
                  for f in self.frames if f['operator'] in ('hecate.enumerate', 'megistus.testgen', 'megistus.root_integration_testgen')]
        marks = {s: {k: v for k, v in run.read(b['value']).items() if k not in ('suite', 'files')} for s, b in run.state['born'].items()}
        return sorted(json.dumps(f, sort_keys=True).replace(self.space, '') for f in frames), marks, sorted(run.state)

    def test_turned_off_the_rows_change_nothing_for_english(self):
        self.rows()
        run = self.go(mechanical=False)
        self.assertTrue(run.complete, self.end)
        self.assertFalse(self.asked)
        self.assertFalse({'route', 'mechanical', 'switched', 'built'} & {*run.state})
        self.assertEqual(self.steps('card:Fee'), [('hecate.enumerate', None), ('megistus.testgen', None)])

    def test_a_scope_without_rows_goes_straight_to_english(self):
        self.genesis()
        self.asked, self.frames, self.home, self.runner = [], [], Path(self.space)/'app', None

        def change(code, f, reply, records):
            if f['phase'] == 'execute':
                self.assertNotIn('tool', f)
                self.assertNotIn('open_rows', f)
                if code == 'hecate.enumerate':
                    records[reply['value']]['children'] = [dict(SENTENCE, spec=f['spec_lines'][0])]
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        self.assertFalse({'route', 'mechanical', 'switched', 'built'} & {*run.state})

    def test_the_rubric_rows_of_an_epoch_are_not_rows_as_code(self):
        rubric = '''## Rubric

| Row | Identity | Scope | Positive |
|---|---|---|---|
| RB-01-Duration | R01 | this epoch only | `billable_minutes(0, 60) -> 60` |
| RB-01-Fee | R04 | this epoch only | `fee_cents(31) -> 300` |

## Epochs'''
        text = (HERE/'rows/parking.md').read_text(encoding='utf-8')
        whole = text[text.index('## Rows'):text.index('## Epochs')] + '## Epochs'
        self.rows('parking', whole, rubric)
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertFalse(self.asked)
        self.assertFalse({'route', 'mechanical', 'switched', 'built'} & {*run.state})

    # the built feature

    def test_an_addition_no_test_sees_is_a_red_and_is_healed_before_the_release(self):
        self.rows()
        self.features['Fee'] = ('fee.py', FEATURES['Fee'][1].replace('    return min', ODD))
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.fired('card:Fee', 'horus.flash'), ['horus.flash'])
        (name, found), = run.state['findings'].items()
        self.assertEqual((found['owner'], found['status']), ('Fee', 'healed'))
        self.assertIn('fee_cents(777)', found['said'])
        self.assertIsNone(run.state['built']['card:Fee']['beside'])
        self.assertEqual(self.asked.count(('built', 'card:Fee')), 2)
        wired = next(i for i, c in enumerate(self.calls) if c[0] == 'horus.wire')
        self.assertTrue(wired)

    def test_an_english_agent_cannot_change_a_mechanical_test(self):
        self.rows()
        self.survivor()
        whole = self.change

        def change(code, f, reply, records):
            whole(code, f, reply, records)
            if code == 'megistus.testgen' and f['phase'] == 'execute' and not f.get('tool'):
                (self.folder('tests', 'card:Fee')/'test_fee.py').write_text('')
        self.change = change
        run = self.go()
        self.assertTrue(run.complete, self.end)
        self.assertIn('def test_01', (self.folder('tests', 'card:Fee')/'test_fee.py').read_text())
        self.assertIn('put back', json.dumps(run.state['notes']))

    def test_a_run_cut_during_the_sieve_goes_on_with_it(self):
        self.rows()
        self.change_code_fails()
        run = self.go()
        self.assertFalse(run.complete)
        before = dict(run.state['born'])
        self.assertTrue(before)                                 # the run fell over in Build
        del self.change
        self.frames.clear()
        run = self.go(resume=True)
        self.assertTrue(run.complete, self.end)
        self.assertEqual([s for scope in before for s in self.steps(scope)], [])
        self.assertEqual({s: run.state['born'][s]['value'] for s in before}, {s: b['value'] for s, b in before.items()})
        self.assertEqual({s: r for s, r in run.state['route'].items()}, dict.fromkeys(('card:Duration', 'card:Fee', 'ROOT'), 'mechanical'))


for name in [n for n in dir(Lane) if n.startswith('test_')]:
    setattr(Rows, name, None)


def load_tests(loader, tests, pattern):
    return loader.loadTestsFromTestCase(Rows)


if __name__ == '__main__':
    unittest.main()
