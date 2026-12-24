"""Drive the command-line transport with a stub host. No model is called."""
from concurrent.futures import ThreadPoolExecutor
import heapq
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from queue import Empty, Queue
from tempfile import TemporaryDirectory
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = tempfile.mkdtemp()
PACKAGE = Path(os.environ['CHIRON_PACKAGE'])
BOOK = json.loads((PACKAGE/'references/patrons/legis/references/Legis.json').read_bytes())
SHELL = ('chiron.install', 'megistus.code', 'megistus.lower_code', 'megistus.trace_wire',
         'horus.run_suite', 'reader.execute', 'horus.epoch_qualify', 'horus.wire', 'horus.root_join',
         'horus.flash', 'horus.deliver', 'horus.reproduce', 'examiner.independent')


GOOD = ('import unittest\nfrom pkg.calc import add\n\n\nclass T(unittest.TestCase):\n'
        '    def test_add(self):\n        self.assertEqual(add(2, 3), 5)\n')
WITNESS = {'tests': {'test_x.T.test_add': {
    'kind': 'new', 'right': {'pkg/calc.py': 'def add(a, b):\n    return a + b\n'},
    'wrong': [{'why': 'subtracts', 'files': {'pkg/calc.py': 'def add(a, b):\n    return a - b\n'}}]}}}


def born_files(f):
    """A real test and its witness for the born step, one folder per scope; the root's second
    writer gets its own file."""
    folder = Path(SCRATCH)/'born'/f['scope'].replace(':', '-')
    if 'root_integration' not in f['operator']:
        shutil.rmtree(folder, ignore_errors=True)     # an earlier drive's files
    (folder/'tests').mkdir(parents=True, exist_ok=True)
    name, klass = ('test_int', 'I') if 'root_integration' in f['operator'] else ('test_x', 'T')
    (folder/'tests'/(name + '.py')).write_text(GOOD.replace('class T', 'class ' + klass))
    witness = json.loads(json.dumps(WITNESS).replace('test_x.T', f'{name}.{klass}'))
    case, = f['archimedes']['cases']
    witness['tests'][f'{name}.{klass}.test_add']['case'] = case
    (folder/'tests'/(name + '.witness.json')).write_text(json.dumps(witness))
    return folder, [str(folder/'tests'/(name + '.py')), str(folder/'tests'/(name + '.witness.json'))]


BORN_CACHE = {}


def born_report(f, records):
    """The report is the same for every scope that wrote the same text: run born.py once each."""
    folder = Path(SCRATCH)/'born'/f['scope'].replace(':', '-')
    kind = tuple(f['born']['cases']), tuple(sorted(p.name for p in (folder/'tests').iterdir()))
    if kind in BORN_CACHE:
        name = f'{f["ticket"]}-born'
        records[name] = BORN_CACHE[kind]
        return name
    (folder/'feature.json').write_text(json.dumps(dict(
        name='stub', cases=f['born']['cases'], mode='new', tests='tests', source=['src'], modules=['pkg/calc.py'])))
    subprocess.run([sys.executable, '-B', str(PACKAGE/'references/patrons/legis/scripts/born.py'),
                    str(folder/'feature.json'), '--out', str(folder/'out')], capture_output=True)
    name = f'{f["ticket"]}-born'
    records[name] = BORN_CACHE[kind] = json.loads((folder/'out/born-stub.json').read_text())
    return name


def answer(actor, code, f, records):
    guards = BOOK['guards']
    r = dict(ticket=f['ticket'], evidence='fixture', output=f['output'], value=f['address'],
             consumed=True, decision='accept', imminent='local', epochal='recipient',
             claim=f['address'], current=True, coverage='fixture', revision=f['revision'],
             authorization='fixture', preservation=True,
             current_expansion=True, search_exhausted=True, actor='worker:' + actor,
             **dict.fromkeys(guards['megistus'], 'PASS'))

    def record(kind, gate=None, who='judge'):
        name = f'{f["ticket"]}-{kind}-{gate}'
        records[name] = dict(kind=kind, ticket=f['ticket'], revision=f['revision'], gate=gate,
                             verdict='PASS', actor=who)
        return name

    if f['phase'] == 'execute' and 'report_files' in f and 'horus.born' in BOOK['operators'] \
            and code in ('megistus.testgen', 'megistus.root_integration_testgen'):
        r['files'] = born_files(dict(f, operator=code))[1]
    elif f['phase'] == 'execute' and 'report_files' in f:
        # A real file for each position that writes one; the rails hash it.
        writes = code.endswith(('testgen', 'lower_code'))
        r['files'] = []
        if writes:
            handle, path = tempfile.mkstemp(dir=SCRATCH)
            os.write(handle, f['address'].encode())
            os.close(handle)
            r['files'] = [path]
    if f['phase'] == 'select':
        r['decision'] = 'dispatch'
    if f['phase'] == 'execute':
        if code == 'hecate.enumerate':
            name = f'{f["ticket"]}-cases'
            records[name] = dict(title=f['scope'], children=[dict(title='case', spec='L1')])
            r['value'] = name
        if f.get('gate'):
            r['records'] = {g: record('gate', g) for g in guards['megistus']}
        if code == 'examiner.independent':
            r['independent_witness'] = record('witness', who='examiner')
        if code == 'horus.deliver':
            r['recipient_effect'] = record('effect', who='recipient')
    if code == 'horus.born' and f['phase'] == 'execute':
        r['value'] = born_report(f, records)
    if code == 'canary.actual':
        r.update(reader=f['scope'][7:], receipt='fixture')
    if code == 'canary.settle':
        r.update(matrix='fixture', clear=True)
    if code == 'reaper.inquire':
        r.update(findings=[], no_material_defect=True)
    if code == 'horus.run_suite':
        r.update(suite=f['suite']['sha256'], actor='runner',
                 cases=[dict(id='case', result='failed' if f['blank'] else 'passed')])
        if f.get('report'):          # code first: one central report, every row green
            name = f'{f["ticket"]}-report'
            records[name] = dict(rows=[dict(feature=n, test='t', status='green')
                                       for n in ('a', 'b', 'c', 'ROOT')]
                                 + [dict(feature='a-b', test='wiring', status='green')])
            r['report'] = r['value'] = name
    return r


class Transport(unittest.TestCase):
    def drive(self, silent=lambda code, f: False, extra=(), report=True, stall=1.0, one=False, spell=False, missing_battery=False):
        with TemporaryDirectory() as temp, ThreadPoolExecutor(max_workers=4) as runners:
            session = Path(temp)/'session'
            manifest = Path(temp)/'manifest.json'
            manifest.write_text(json.dumps(dict(
                commission='smoke', authority='v1', execution='e1', cards=['a', 'b', 'c'],
                crossings=[{'id': 'a-b', 'from': 'a', 'to': 'b'}])))
            evidence_dir = Path(temp)/'trusted'
            evidence_dir.mkdir()
            env = os.environ.copy()
            if missing_battery:
                env['FALSE_BATTERY_HOME'] = str(Path(temp)/'missing-battery')
            host = subprocess.Popen(
                [sys.executable, '-B', str(ROOT/'skills/chiron-constellation/scripts/dispatch.py'),
                 str(PACKAGE), str(manifest), str(session), '--stall-seconds', str(stall)] +
                (['--parallax-dir', str(evidence_dir)] if spell else []),
                env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            lines = Queue()
            Thread(target=lambda: [lines.put(x) for x in host.stdout] + [lines.put(None)],
                   daemon=True).start()
            seen = dict(open=0, peak=0, executed=[], end=None, refused=0)
            running, due, n = {}, [], 0

            def write(message):
                host.stdin.write(json.dumps(message) + '\n')
                host.stdin.flush()

            limit = time.monotonic() + 1500
            while seen['end'] is None:
                self.assertLess(time.monotonic(), limit, 'transport did not finish')
                # Real Born subprocesses must not block the host channel for sibling requests.
                for ident, (future, store) in list(running.items()):
                    if future.done():
                        write(dict(id=ident, reply=future.result(), records=store))
                        del running[ident]
                        seen['open'] -= 1
                while due and due[0][0] <= time.monotonic():
                    write(heapq.heappop(due)[2])
                    seen['open'] -= 1
                try:
                    line = lines.get(timeout=0.005)
                except Empty:
                    continue
                self.assertIsNotNone(line, 'transport ended without a result')
                m = json.loads(line)
                if 'id' not in m:
                    seen['end'] = m
                elif 'tools_for' in m:
                    if report:
                        tools = ['Read', 'Write', 'Edit'] + (['Bash'] if m['code'] in SHELL else [])
                        write(dict(id=m['id'], tools=tools + list(extra)))
                else:
                    f, records = m['frame'], {}
                    if f['phase'] == 'execute':
                        seen['executed'].append((m['code'], f['scope']))
                    if m['code']=='horus.deliver' and f['phase']=='execute':
                        gate = seen['release'] = f['false_battery']
                        self.assertEqual(gate['verdict'], 'PASS')
                        def resolve(ref):
                            import hashlib
                            raw = (session/'refs'/ref['sha256']).read_bytes()
                            self.assertEqual(hashlib.sha256(raw).hexdigest(), ref['sha256'])
                            return json.loads(raw)
                        evidence = resolve(gate['reference'])
                        subject = resolve(evidence['subject'])
                        self.assertEqual(evidence['subject'], gate['subject'])
                        self.assertEqual(subject['ticket'], f['ticket'])
                        self.assertEqual(subject['revision'], f['revision'])
                        self.assertEqual(subject['inputs'], f['inputs'])
                        self.assertEqual(set(subject['proofs']), {'ROOT','card:a','card:b','card:c'})
                        self.assertEqual(evidence['report']['run'],gate['run'])
                        self.assertEqual(evidence['report']['verdict'],'PASS')
                        self.assertEqual(len(evidence['report']['rows']),47)
                        self.assertEqual(len(evidence['report']['falsifiers']),15)
                    if silent(m['code'], f):
                        continue
                    if one and seen['open']:
                        seen['refused'] += 1
                        if f['phase'] == 'execute':
                            seen['executed'].pop()
                        write(dict(id=m['id'], busy=True))
                        continue
                    seen['open'] += 1
                    seen['peak'] = max(seen['peak'], seen['open'])
                    if m['code'] == 'horus.born' and f['phase'] == 'execute':
                        write(dict(id=m['id'], activity='tool'))
                        running[m['id']] = (runners.submit(answer, m['actor'], m['code'], f, records),
                                            records)
                        continue
                    reply = answer(m['actor'], m['code'], f, records)
                    if spell and m['code']=='chiron.install' and f['phase']=='execute':
                        reply['counterexample'] = True  # trigger an actual review
                        t, rev = f['ticket'], f['revision']
                        plan = dict(children=[], recipient='reader', selected='big',
                                    alternatives=['big','small'], bounds={'big':[40,40],'small':[70,70]},
                                    probability=[900,900], floor=800, tolerance=0, model=True)
                        receipt = dict(node='root',revision=rev,recipient='reader',action='big',
                                       children=[],hit=True,join=True,verified=True,locator='read/1')
                        events = [dict(epoch=t,revision=rev,ticket='root',node='reader',action=a)
                                  for a in ('send','start','finish','ack')]
                        events[2].update(passed=True,evidence='read/1')
                        events.insert(1,'seal')
                        data = dict(ticket=t,revision=rev,root='root',plan={'root':plan},
                                    operator=m['code'],execution=dict(plan={'root':[None,'reader']},events=events),
                                    receipts=[receipt],history=[[True,True,True]]*2)
                        if spell == 'PASS':
                            plan['bounds']['big'] = [70,70]
                        if spell == 'HOLD':
                            data['revision'] = 'old'
                        (evidence_dir/(t+'.json')).write_text(json.dumps(data))
                        seen['ticket'] = t
                    if spell and f['phase']=='review' and f['ticket']==seen.get('ticket'):
                        self.assertEqual((m['actor'],m['code']), ('lovelace','ada.checkpoint'))
                        self.assertIn('Parallax',Path(f['procedure']).read_text())
                        advice = seen['advice'] = f['parallax']
                        self.assertEqual(advice['verdict'],spell)
                        self.assertEqual(advice['trajectory'],'OBSERVE' if spell=='HOLD' else 'FLOW')
                        trace = json.loads((session/'refs'/advice['reference']['sha256']).read_bytes())
                        self.assertEqual(trace['ticket'],f['ticket'])
                        if spell=='HOLD':
                            self.assertEqual(trace['result']['reason'],'stale evidence')
                        else:
                            self.assertEqual(trace['result']['trace']['root']['regret'],spell)
                            self.assertEqual(trace['result']['trace']['root']['hit'],'PASS')
                        reply['evidence'] = advice['reference']['sha256']
                    n += 1
                    heapq.heappush(due, (time.monotonic() + 0.01, n,
                                         dict(id=m['id'], reply=reply, records=records)))
            host.stdin.close()
            host.wait(timeout=30)
            host.stdout.close()
            host.stderr.close()
            seen['records'] = len(list((session/'records').glob('*'))) if (session/'records').exists() else 0
            if host.returncode == 0:
                state = json.loads((session/'CanaryBox.json').read_bytes())
                if spell:
                    self.assertIn(seen['advice'], [row.get('parallax') for row in state['ledger']])
                    receipts = [json.loads((session/'refs'/row['ada_receipt']['sha256']).read_bytes())
                                for row in state['ledger'] if 'ada_receipt' in row]
                    self.assertTrue({'horus.wire','horus.run_suite'} <=
                                    {r['occurrence']['operator'] for r in receipts})
                    receipt, = [r for r in receipts if r['occurrence']['ticket']==seen['ticket']]
                    self.assertEqual(receipt['schema'], 'ada.receipt/v1')
                    self.assertEqual(receipt['parallax'],seen['advice'])
                    self.assertEqual(receipt['parallax']['causal'],'HOLD' if spell=='HOLD' else 'PASS')
                self.assertIn(seen['release'],state['false_battery'].values())
                self.assertEqual(set(state['born']), {'ROOT', 'card:a', 'card:b', 'card:c'})
                for scope, row in state['born'].items():
                    proof = json.loads((session/'refs'/row['archimedes']['sha256']).read_bytes())
                    self.assertEqual(proof['inventory']['scope'], scope)
                    self.assertTrue(proof['panoptic']['ascend'])
                    self.assertEqual(sum(map(len, proof['tests'].values())), 2 if scope == 'ROOT' else 1)
            return seen, host.returncode

    def test_missing_battery_forbids_both_shipments(self):
        seen, code = self.drive(missing_battery=True, stall=5)
        self.assertEqual(code,1)
        self.assertIn('false-battery',seen['end']['held'])
        self.assertNotIn('release',seen)
        self.assertFalse({'horus.partial','horus.deliver'} & {op for op,_ in seen['executed']})

    def test_parallax_reaches_ada_and_delivery(self):
        for verdict in ('FAIL','PASS','HOLD'):
            with self.subTest(verdict=verdict):
                seen, code = self.drive(spell=verdict, stall=5)
                self.assertEqual(code, 0, seen['end'])
                self.assertIn('admissions', seen['end'])
                self.assertIn('advice', seen)

    def test_run_completes_with_records_stored_and_steps_in_parallel(self):
        seen, code = self.drive()
        self.assertIn('admissions', seen['end'], seen['end'])
        self.assertEqual(code, 0)
        self.assertGreater(seen['records'], 0)
        self.assertGreaterEqual(seen['peak'], 2)

    def test_a_host_that_takes_one_request_at_a_time_completes(self):
        wide, _ = self.drive()
        seen, code = self.drive(one=True)
        self.assertEqual(code, 0, seen['end'])
        self.assertGreater(seen['refused'], 0)
        self.assertEqual(seen['peak'], 1)
        self.assertEqual(sorted(seen['executed']), sorted(wide['executed']))

    def test_silent_worker_is_caught(self):
        seen, code = self.drive(silent=lambda op, f: op == 'megistus.lower_code' and f['scope'] == 'card:a'
                                and f['phase'] == 'execute')
        self.assertIn('stalled', seen['end']['held'])
        self.assertEqual(code, 1)
        self.assertIn(('horus.epoch_qualify', 'card:c'), seen['executed'])

    def test_extra_tool_is_refused(self):
        seen, code = self.drive(extra=['SendMessage'])
        self.assertIn('not allowed: SendMessage', seen['end']['held'])
        self.assertFalse(seen['executed'])

    def test_unreported_tools_are_refused(self):
        seen, code = self.drive(report=False, stall=0.1)
        self.assertIn('tools not reported', seen['end']['held'])
        self.assertFalse(seen['executed'])


if __name__ == '__main__':
    unittest.main()
