"""A small app through the real Horus with the real engines: rows in, tests and code out, no builder.
Only the agents are stand-ins, and only English Testgen has any here: they answer from the rows that were taken out of the spec."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import test_testgen_lane as lane
from test_two_testgens import PASSED, Rows as Base, slices

BUILDERS = 'megistus.lower_plan', 'megistus.lower_code'
SENTENCES = (       # what the four agents would write of R04 to R06: a sentence, its rule, its three examples
    ('`fee_cents(minutes)` charges 150 cents for each started block of 30 minutes, and never more than 2000 cents.',
     ('Calculation', '-', 'result = min(150 * ceil(minutes / 30), 2000)'),
     ('fee_cents(391) -> 2000', 'fee_cents(390) -> 1950', 'fee_cents(1439) -> 2000')),
    ('`fee_cents(minutes)` refuses a value that is not an `int`, that is a `bool`, or that is negative with `ValueError`.',
     ('Refusal', 'type(minutes) is not int or minutes < 0', 'ValueError'),
     ('fee_cents(-1) -> ValueError', 'fee_cents(0) -> 0', 'fee_cents(True) -> ValueError')))


def fee(minutes):
    return min(-(-minutes // 30) * 150, 2000) if type(minutes) is int and minutes >= 0 else 'ValueError'


class SmallApp(Base):
    wrong = False                                   # the first rule comes back without its cap, once

    def go(self, **more):
        real = lane.bind

        def bound(*a, **k):
            self.bound = real(*a, **k)
            return self.bound
        lane.bind = bound
        try:
            return super().go(**{'engines': None, **more})
        finally:
            lane.bind = real

    def runner(self, f):
        """As the host does it: a program in this process, or one job for an engine and one line back."""
        self.asked.append((f.get('emit') or f['do'], f['scope']))
        name = f['scope'].partition(':')[2] or 'ROOT'
        if f['tool'] != 'engine':
            sys.path.insert(0, str(Path(f['script']['path']).parent))
            made = __import__(Path(f['script']['path']).stem)
            return made.perform(f, self.folder('tests', f['scope']), self.paths(), f['activity'], lambda: False)
        own, job = self.folder('own', f['scope']), Path(self.space)/(f['ticket'] + '.json')
        job.write_text(json.dumps(dict({k: f[k] for k in ('emit', 'rows', 'picks', 'pick', 'filled', 'ruled_out') if k in f},
                                       node=name, out=str(own), spec=self.bound.spec_file(), language='python', paths=self.paths(),
                                       tests=str(self.folder('tests', f['scope'])))))
        done = subprocess.run([sys.executable, '-B', f['script']['path'], str(job)], capture_output=True, text=True)
        said = json.loads(done.stdout.strip().splitlines()[-1])
        if said['state'] == 'failed':
            return dict(value=said, error=said['why'])
        for spot in said.get('open') or []:
            if spot.get('file'):
                spot['file'] = str(own/spot['file'])
        return dict(value=said, files=[str(own/n) for n in said.get('files') or []])

    def change(self, code, f, reply, records):
        if f['phase'] == 'execute' and f.get('tool'):
            self.frames.append({k: v for k, v in f.items() if not callable(v)})
            reply.pop('files', None)
            reply.update(self.runner(f))
            return
        super().change(code, f, reply, records)
        if f['phase'] == 'execute' and not f.get('tool') and code in ('hecate.sentences', 'megistus.rules', 'megistus.cases', 'megistus.answers'):
            self.asked.append((code, f['scope']))
            reply['value'] = json.dumps(self.agent(code.partition('.')[2], f['tell']))

    def agent(self, step, told):
        if step == 'sentences':
            return dict(sentences=[dict(operation='fee_cents', text=t) for t, _, _ in SENTENCES], dropped=[])
        if step == 'rules':
            rows = [dict(sentence=i, operation='fee_cents(minutes)', **dict(zip(('kind', 'when', 'declares'), r))) for i, (_, r, _) in enumerate(SENTENCES, 1)]
            if self.wrong and 'What is wrong' not in told:
                rows[0]['declares'] = 'result = 150 * ceil(minutes / 30)'
            return dict(rows=rows)
        if step == 'cases':
            return dict(cases=[dict(sentence=i, **dict(zip(('positive', 'adverse', 'invariant'), c))) for i, (_, _, c) in enumerate(SENTENCES, 1)])
        runs = re.findall(r'^(\d+)\. `(.*)`$', told.partition('The runs:')[2], re.M)
        return dict(answers=[dict(run=int(n), answers=[str(fee(eval(g))) for g in re.findall(r'fee_cents\((.*?)\)', calls)]) for n, calls in runs])

    def without(self, feature):
        """The spec with the rows of one feature taken out: its rules stand in the text only."""
        self.rows()
        self.spec = '\n'.join(l for l in self.spec.split('\n') if not (l.startswith('|') and f'-{feature} |' in l)).replace('## Epochs', f"""## Rubric

| Row | Identity | Scope | Positive |
|---|---|---|---|
| RB-01-{feature} | R04 | this epoch only | `fee_cents(31) -> 300` |

## Epochs""")
        shutil.rmtree(Path(self.space)/'ast')
        self.manifest = slices.manifest(self.spec, 'rows')
        slices.admit(self.spec, Path(self.space)/'ast', 'rows')

    def written(self):
        return {p.name: p.read_text() for p in sorted((self.home/'own').rglob('*.py'))}

    def whole(self, run):
        self.assertTrue(run.complete, self.end)
        self.assertEqual([(f['operator'], f['scope']) for f in self.frames if f['operator'] in BUILDERS and not f.get('tool')], [], self.end)
        self.assertEqual({s: h['open'] for s, h in run.state['filled'].items()}, {'card:Duration': [], 'card:Fee': []}, self.end)
        self.assertEqual({s: c['left'] for s, c in run.state['compiled'].items()}, {'card:Duration': None, 'card:Fee': None}, self.end)
        self.assertEqual({s: m['enclosure'] for s, m in run.state['mechanical'].items() if s != 'ROOT'}, {'card:Duration': 'closed', 'card:Fee': 'closed'}, self.end)
        self.assertEqual({p for p in self.written()}, {'duration.py', 'fee.py'})

    def test_the_engines_write_a_whole_app_from_its_rows(self):
        self.rows()
        self.whole(self.go())
        self.assertFalse([a for a in self.asked if a[0].startswith(('hecate', 'megistus'))])

    def test_a_feature_told_in_sentences_gets_its_rows_and_is_written_from_them(self):
        for self.wrong in (False, True):
            self.setUp()
            self.without('Fee')
            run = self.go()
            self.whole(run)
            self.assertEqual(self.asked.count(('megistus.rules', 'card:Fee')), 2 if self.wrong else 1)
            self.assertEqual(run.state['rowed']['card:Fee']['left'], [])
            self.assertIn('2000', self.written()['fee.py'])


for _name in [n for n in dir(Base) if n.startswith('test_')]:                # they are run in their own module
    setattr(SmallApp, _name, None)
del Base
