"""Drive the Testgen lanes through the installed Horus. Workers are stand-ins: this shows that the
parts are connected and in what order, never that a model writes good sentences or good tests."""
import hashlib
import json
import os
import sys
import threading
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'skills/chiron-constellation/scripts')]
from dispatch import bind
from test_transport import BOOK, CORPSE, GOOD, SENTENCE, SHELL, answer, lowered

PACKAGE = os.environ['CHIRON_PACKAGE']
SPEC = '''# Toy

R01 • Root • a. Build the toy.
R02 • Count • all epochs. Count from one.

### Epoch table

| Epoch | Contract |
|---|---|
| a | none ~ Item ~ make ~ Maker |
| b | a ~ Item ~ paint ~ Painter |
| c | none ~ Item ~ pack ~ Packer |

### Typed ports

| Port | Producer | Operations |
|---|---|---|
| Maker | a | `make(): number` |
| Painter | b | `paint(id: number): void` |
| Packer | c | `pack(): void` |
'''
ACTORS = {op['recipient'] for op in BOOK['operators'].values()} | {'lovelace'}

BATTERY = []             # what the false battery said, once for the whole file


class Lane(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store, self.lock, self.calls = {}, threading.Lock(), []
        self.manifest = dict(commission='lane', authority='v1', execution='e1', cards=['a', 'b'],
                             crossings=[{'id': 'a-b', 'from': 'a', 'to': 'b'}])
        self.space = temp.name

    def run_it(self, change=lambda code, f, reply, records: None, resume=False, **settings):
        def receive(code, f):
            with self.lock:
                self.calls.append((code, f['scope'], f['phase'], f.get('turned_back')))
            if f['phase'] == 'execute':
                f['read_instruction']()
            records, held = {}, f.get('sentences')
            if held:                                   # answer() lowers the one-sentence suite only
                f = dict(f, sentences=[dict(number='P01')])
            reply = answer('w', code, f, records)
            change(code, dict(f, sentences=held), reply, records)
            with self.lock:
                self.store.update({k: json.dumps(v).encode() for k, v in records.items()})
            return reply

        def record(name):
            raw = self.store.get(name)
            return raw and dict(bytes=raw, sha256=hashlib.sha256(raw).hexdigest())
        run = bind(PACKAGE, self.manifest, self.space, dict.fromkeys(ACTORS, receive), record=record,
                   tools=lambda actor, op: ['Read', 'Write', 'Edit'] + (['Bash'] if op in SHELL else []),
                   reconcile=lambda ticket, row: True, **(dict(resume=True) if resume else {}),
                   settings={'engines': [], **settings})
        self.run = run
        battery = run.qualify_release.__globals__['FALSE_BATTERY']
        real, battery.run = battery.run, lambda: BATTERY[0] if BATTERY else BATTERY.append(real()) or BATTERY[0]
        try:
            self.end = run.resume() if resume else run.run()
        except Exception as error:
            self.end = error
        return run

    def fired(self, scope, *codes):
        return [c for c, s, p, _ in self.calls if s == scope and p == 'execute' and c in codes]

    def delivered(self):
        return any(c == 'horus.deliver' and p == 'execute' for c, _, p, _ in self.calls)

    def writers(self, scope):
        return self.fired(scope, 'hecate.enumerate', 'horus.born', 'megistus.testgen',
                          'megistus.root_integration_testgen')

    def test_a_clean_lane_writes_once_and_lowers_once(self):
        run = self.run_it()
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.writers('card:a'), ['hecate.enumerate', 'megistus.testgen'])
        self.assertEqual(self.writers('ROOT'), ['hecate.enumerate', 'megistus.root_integration_testgen'])
        self.assertTrue(self.delivered())
        kinds = [k for k in run.state['attempts'] if 'Testgen/card:a' in k]
        self.assertEqual(len(kinds), 5, kinds)          # dispatch, write, read, lower, read
        self.assertEqual(set(run.state['born']), {'ROOT', 'card:a', 'card:b'})

    def test_a_corpse_goes_back_once_with_its_reason_and_then_passes(self):
        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute') \
                    and not f.get('turned_back'):
                reply['files'] = lowered(dict(ticket=f['ticket'] + 'x'), CORPSE)
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.writers('card:a'), ['hecate.enumerate', 'megistus.testgen', 'megistus.testgen'])
        back = [t for c, s, p, t in self.calls if c == 'megistus.testgen' and s == 'card:a'
                and p == 'execute'][1]
        (name, row), = back.items()
        self.assertIn('nothing in the test checks', ' '.join(row['why']))
        self.assertEqual(self.writers('card:b'), ['hecate.enumerate', 'megistus.testgen'])

    def test_a_forbidding_sentence_goes_back_to_hecate_once(self):
        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('hecate.enumerate', 'card:a', 'execute') \
                    and not f.get('turned_back'):
                records[reply['value']]['children'] = [dict(SENTENCE, then='', absent='6 is never seen')]
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.writers('card:a'), ['hecate.enumerate', 'hecate.enumerate', 'megistus.testgen'])

    def test_an_open_sentence_lets_its_feature_go_on_but_holds_the_release(self):
        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('hecate.enumerate', 'card:a', 'execute'):
                records[reply['value']]['children'] = [SENTENCE, dict(SENTENCE, title='never lowered')]
        run = self.run_it(change)
        self.assertFalse(run.complete)
        self.assertEqual(self.writers('card:a'), ['hecate.enumerate', 'megistus.testgen', 'megistus.testgen'])
        self.assertEqual(run.state['born']['card:a']['open'], ['P02'])
        self.assertTrue(self.fired('card:a', 'megistus.lower_code'))
        self.assertFalse(self.delivered())
        self.assertIn('never lowered', json.dumps(run.state['notes']))
        self.assertIn('open sentences in card:a: P02', str(self.end))

    def test_a_scope_with_nothing_admitted_is_held_after_two_passes(self):
        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute'):
                reply['files'] = lowered(dict(ticket=f['ticket'] + 'x'), CORPSE)
        run = self.run_it(change)
        self.assertFalse(run.complete)
        self.assertEqual(self.writers('card:a').count('megistus.testgen'), 2)
        self.assertFalse(self.fired('card:a', 'megistus.lower_code'))
        self.assertNotIn('card:a', run.state['born'])
        self.assertIn('no test was admitted for card:a', json.dumps(run.state) + str(self.end))

    def test_a_test_edited_after_the_freeze_holds(self):
        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute'):
                self.path, = reply['files']
            if (code, f['scope'], f['phase']) == ('megistus.lower_code', 'card:a', 'execute'):
                Path(self.path).write_text(CORPSE)
        run = self.run_it(change)
        self.assertFalse(run.complete)
        self.assertIn('changed after the writer returned', json.dumps(run.state) + str(self.end))
        self.assertFalse(self.delivered())

    def test_a_recorded_correction_is_read_afresh_and_may_not_lose_a_test(self):
        run = self.run_it()
        path, = run.state['born']['card:a']['files']
        before = run.state['born']['card:a']['value']
        for text, fine in ((GOOD.replace('assertEqual(add(2, 3), 5)', 'assertEqual(5, add(2, 3))'), True),
                           (CORPSE, False)):
            Path(path).write_text(text)
            run.state['owned'][path]['sha'] = run.file_sha(path)     # what record_report does
            if fine:
                run.testgen_current('card:a')
                self.assertNotEqual(run.state['born']['card:a']['value'], before)
            else:
                with self.assertRaisesRegex(Exception, 'no longer passes the born filters'):
                    run.testgen_current('card:a')

    def test_a_run_cut_between_the_two_passes_picks_up_at_the_second(self):
        def corpse(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute'):
                if f.get('turned_back'):
                    raise RuntimeError('host lost')
                reply['files'] = lowered(dict(ticket=f['ticket'] + 'x'), CORPSE)
        run = self.run_it(corpse)
        self.assertFalse(run.complete)
        self.assertEqual(self.fired('card:a', 'hecate.enumerate'), ['hecate.enumerate'])
        self.calls.clear()
        run = self.run_it(resume=True)
        self.assertTrue(run.complete, self.end)
        self.assertEqual(self.writers('card:a'), ['megistus.testgen'])
        back, = [t for c, s, p, t in self.calls if c == 'megistus.testgen' and s == 'card:a' and p == 'execute']
        self.assertTrue(back, 'the second pass still knows what was turned back')

    def owned(self, run):
        return [r for r in run.state['ledger'] if r.get('job')]

    def test_an_agent_works_on_and_never_on_an_epoch_it_touched_before(self):
        run = self.run_it()
        self.assertTrue(run.complete, self.end)
        steps, touched = {}, {}
        for r in self.owned(run):
            steps.setdefault(r['job'], []).append(r['operator'])
            touched.setdefault(r['agent'], {}).setdefault(r['job'], run.touched(r['epoch'])[0])
        code = ['megistus.lower_plan', 'megistus.lower_code']
        self.assertEqual(steps, {
            'testgen/card:a': ['megistus.testgen'], 'testgen/card:b': ['megistus.testgen'],
            'testgen/ROOT': ['megistus.root_integration_testgen'],
            'featuregen/card:a': code, 'featuregen/card:b': code, 'wiring/edge:a-b': ['horus.wire']})
        for agent, jobs in touched.items():
            epochs = [e for found in jobs.values() for e in found]
            self.assertEqual(len(epochs), len(set(epochs)), (agent, jobs))
        self.assertTrue(all(len(set(a)) == 1 for a in run.state['agents'].values()), run.state['agents'])
        found = run.state['swarm']
        self.assertEqual((found['dispatches'], set(found['by_job'])), (6, set(steps)))

    def test_a_free_agent_takes_the_next_job_and_epochs_do_not_wait_for_each_other(self):
        self.manifest.update(cards=[f'c{n}' for n in range(20)], crossings=[])
        slow, built = threading.Event(), []

        def change(code, f, reply, records):
            if f['phase'] != 'execute':
                return
            if code == 'megistus.testgen' and f['scope'] == 'card:c0':
                self.assertTrue(slow.wait(60), 'the other epochs waited for c0')
            if code == 'megistus.lower_code':
                with self.lock:
                    built.append(f['scope'])
                    if len(built) == 19:               # everyone else has code; c0 has no tests yet
                        slow.set()
            if f.get('job') == 'Wiring':
                raise RuntimeError('far enough')
        run = self.run_it(change)
        self.assertEqual(built[-1], 'card:c0')
        found = run.state['swarm']
        self.assertEqual((found['agents'], found['dispatches']), (16, 41))      # 0.8 for each epoch
        self.assertLess(found['started'], 41, 'agents work on')

    def genesis(self):
        sys.path.insert(0, PACKAGE + '/references/patrons/legis/scripts')
        import slices
        self.manifest.update(slices.manifest(SPEC, 'lane'))
        slices.admit(SPEC, Path(self.space)/'ast', 'toy')
        return slices

    def test_a_handoff_is_wired_while_another_epoch_is_still_being_built(self):
        self.genesis()
        wired, order = threading.Event(), []

        def change(code, f, reply, records):
            if f['phase'] != 'execute':
                return
            with self.lock:
                order.append((code, f['scope']))
            if code == 'hecate.enumerate':
                records[reply['value']]['children'] = [dict(SENTENCE, spec=f['spec_lines'][0])]
            if code == 'horus.wire':
                wired.set()
            if (code, f['scope']) == ('megistus.lower_code', 'card:c'):
                self.assertTrue(wired.wait(30), 'the handoff waited for c')
        run = self.run_it(change)
        wire = next(i for i, (code, _) in enumerate(order) if code == 'horus.wire')
        for card in 'ab':
            self.assertLess(order.index(('megistus.lower_code', 'card:' + card)), wire)
        self.assertLess(wire, next(i for i, (c, s) in enumerate(order)
                                   if s == 'card:c' and c == 'horus.epoch_qualify'))
        self.assertLess(wire, next(i for i, (c, _) in enumerate(order) if c == 'horus.swarm_collect'))
        self.assertTrue(run.complete, self.end)

    def test_a_changed_row_runs_only_its_own_epoch_again(self):
        slices = self.genesis()

        def change(code, f, reply, records):
            if f['phase'] == 'execute' and code == 'hecate.enumerate':
                records[reply['value']]['children'] = [dict(SENTENCE, spec=f['spec_lines'][0])]
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        before = dict(run.state['slices'])
        self.calls.clear()
        slices.admit(SPEC.replace('pack(): void', 'pack(): number'), Path(self.space)/'ast', 'toy')
        run = self.run_it(change, resume=True)
        self.assertTrue(run.complete, self.end)
        self.assertEqual({n for n, r in run.state['slices'].items() if r != before[n]}, {'c', 'ROOT'})
        self.assertEqual({r.split('@')[0] for r in run.state['slices'].values()},
                         {r.split('@')[0] for r in before.values()}, 'no key changes')
        self.assertEqual({s for c, s, p, _ in self.calls if p == 'execute' and s.startswith(('card:', 'edge:'))},
                         {'card:c'})

    def test_every_node_of_a_run_hangs_under_the_ast_the_specification_filled(self):
        slices, given = self.genesis(), {}

        def change(code, f, reply, records):
            if f['phase'] == 'execute' and code == 'hecate.enumerate':
                records[reply['value']]['children'] = [dict(SENTENCE, spec=f['spec_lines'][0])]
                given[f['scope']] = f['slice']['key']
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        store = run.nodes
        top = json.loads(store.get(run.genesis))
        self.assertEqual(slices.joined(json.loads(store.get(r)) for r in top['out']), SPEC)
        self.assertEqual(given, {('card:' + n if n != 'ROOT' else n): r for n, r in top['slices'].items()
                                 if ':' not in n})
        epoch = given['card:a'].split('@')[0]
        stem = store.hashing.position(epoch)['stem']
        self.assertTrue([k for k in run.state['ast'].values() if k.startswith(stem)])
        for reference in run.state['ast'].values():
            at = store.hashing.position(reference)
            self.assertEqual(at['namespace'], 'toy')
            while at['parent']:                          # every parent is a named place, up to the top
                self.assertTrue(at['key'] in {k for k, _ in store.names.rows()}, at)
                at = store.hashing.position(at['parent'])

    def test_another_agent_than_the_one_given_is_refused_and_a_restarted_one_is_noted(self):
        def change(why):
            def swap(code, f, reply, records):
                if (code, f['scope'], f['phase']) == ('megistus.lower_code', 'card:a', 'execute'):
                    reply.update(why)
            return swap
        for name, said in ('someone new', 'someone new did it'), (None, 'nobody did it'):
            run = self.run_it(change(dict(agent=name)))
            self.assertFalse(run.complete)
            self.assertIn(said, str(self.end))
            self.space += '/again'
        run = self.run_it(change(dict(agent_lost='its process ended')))
        self.assertTrue(run.complete, self.end)
        self.assertIn(['its process ended'], [a['lost'] for a in run.state['swarm']['by_agent'].values()])

    # The cutoff. The host cuts an agent off; what it finished stays and the rest goes back.

    def three(self, code, f, reply, records):
        """a's suite has three sentences; `write` says which of them have a test on disk."""
        if (code, f['scope'], f['phase']) == ('hecate.enumerate', 'card:a', 'execute'):
            records[reply['value']]['children'] = [dict(SENTENCE, title=f'sentence {n}') for n in (1, 2, 3)]

    def write(self, *numbers):
        folder = Path(self.space)/'tests-a'
        folder.mkdir(exist_ok=True)
        body = GOOD.split('    def test_p01')
        (folder/'test_x.py').write_text(body[0] + ''.join(
            f'    def test_p{n:02}' + body[1] for n in numbers))
        return [str(folder/'test_x.py')]

    def test_a_cut_agent_keeps_its_tests_and_a_fresh_one_writes_the_rest(self):
        passes = []

        def change(code, f, reply, records):
            self.three(code, f, reply, records)
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute'):
                passes.append((f['agent']['id'], f['agent']['fresh'], sorted(f.get('turned_back') or {})))
                reply.update(files=self.write(*((1,), (1, 2), (1, 2, 3))[len(passes) - 1]),
                             overflow=len(passes) < 3)
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        self.assertEqual([p[2] for p in passes], [[], ['P02', 'P03'], ['P03']])
        self.assertEqual(len({p[0] for p in passes}), 3, 'three agents')
        self.assertTrue(all(p[1] for p in passes))
        self.assertEqual(run.state['born']['card:a']['open'], [])

    def test_a_rest_nobody_finishes_stays_open_by_name(self):
        def change(code, f, reply, records):
            self.three(code, f, reply, records)
            if (code, f['scope'], f['phase']) == ('megistus.testgen', 'card:a', 'execute'):
                reply.update(files=self.write(1), overflow=True)
        run = self.run_it(change)
        self.assertFalse(run.complete)
        self.assertEqual(self.writers('card:a').count('megistus.testgen'), 2)
        self.assertEqual(run.state['born']['card:a']['open'], ['P02', 'P03'])
        self.assertTrue(self.fired('card:a', 'megistus.lower_code'))
        self.assertFalse(self.delivered())

    def test_cut_code_goes_on_with_fresh_agents_while_pieces_are_added(self):
        seen = []

        def change(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.lower_code', 'card:a', 'execute'):
                seen.append(f['agent']['id'])
                reply.update(overflow=len(seen) < 4, pieces=(2, 5, 9, 9)[len(seen) - 1])
        run = self.run_it(change)
        self.assertTrue(run.complete, self.end)
        self.assertEqual(len(set(seen)), 4)
        seen.clear()
        self.space += '/again'
        def stuck(code, f, reply, records):
            if (code, f['scope'], f['phase']) == ('megistus.lower_code', 'card:a', 'execute'):
                seen.append(f['agent']['id'])
                reply.update(overflow=True, pieces=2)
        run = self.run_it(stuck)
        self.assertTrue(run.complete, self.end)       # the reds, if any, go to Healing
        self.assertEqual(len(seen), 2)

    # Healing. `sick` names what is wrong: feature or handoff -> what a healer must write to mend it.

    def healing(self, sick, heal, cards='abc', edges=('a-b',), rule=None, place=None):
        self.manifest.update(cards=list(cards), crossings=[
            {'id': e, 'from': e[0], 'to': e[2]} for e in edges])
        self.heals, self.rulings, home = [], [], {}
        product = Path(self.space)/'product'
        product.mkdir(parents=True, exist_ok=True)
        place = place or (lambda name: dict(key=None, edge=name.split('-') if '-' in name else None,
                                            epoch=None if '-' in name else name))

        def change(code, f, reply, records):
            if f['phase'] != 'execute':
                return
            card = f['scope'].partition(':')[2]
            if code == 'megistus.lower_code':
                file = product/card/f'{card}.py'
                file.parent.mkdir(exist_ok=True)
                file.write_text('broken')
                home[card] = file
                reply['files'] = [str(file)]
            if code == 'horus.run_suite':
                only = f.get('only')
                text = {c: p.read_text() for c, p in home.items()}
                rows = [dict(feature=n, test='t', status='green') for n in (*cards, 'ROOT')]
                rows += [dict(feature=e, test='wiring', status='green') for e in edges]
                for name, word in sick.items():
                    row = next(r for r in rows if r['feature'] == name)
                    if word not in text[name.rpartition('-')[2] if name != 'ROOT' else cards[0]]:
                        row.update(status='red', error=f'{name} is broken', offender=place(name))
                if only:
                    rows = [r for r in rows if set(r['feature'].split('-')) & set(only)]
                name = f['ticket'] + '-rows'
                records[name] = dict(rows=rows)
                reply.update(report=name, value=name)
            if code == 'ariadne.audit' and 'survivor' in f:
                f['survivor'] = self.run.read(f['survivor'])
                self.rulings.append(f['survivor'])
                reply.update(rule(f['survivor']))
            if code == 'horus.flash':
                f = dict(f, **{k: self.run.read(f[k]) for k in ('offenders', 'attempts', 'ruling') if k in f})
                with self.lock:
                    self.heals.append(f)
                to = home[card.rpartition('-')[2]]
                copy = Path(self.space)/f['ticket']
                copy.write_text(heal(f, to))
                reply['files'] = {str(to): str(copy)}
        return change

    def drive(self, change):
        # `run` is needed by the stand-in before bind returns it to run_it
        real, test = bind, self

        def bound(*a, **k):
            test.run = real(*a, **k)
            return test.run
        globals()['bind'] = bound
        try:
            return self.run_it(change)
        finally:
            globals()['bind'] = real

    def test_three_faults_start_three_healers_at_once_and_none_of_them_built_it(self):
        together = threading.Barrier(3)

        def heal(f, to):
            together.wait(20)
            return 'mended'
        run = self.drive(self.healing(dict.fromkeys('abc', 'mended'), heal))
        self.assertTrue(run.complete, self.end)
        self.assertEqual(sorted(f['scope'] for f in self.heals), ['card:a', 'card:b', 'card:c'])
        for f in self.heals:
            made = [i for job, ids in run.state['agents'].items() for i in ids
                    if not job.startswith('healing/') and f['scope'][5:] in run.touched(job.partition('/')[2])[0]]
            self.assertNotIn(f['agent']['id'], made)
            self.assertEqual([r['feature'] for r in f['offenders']], [f['scope'][5:]])
        self.assertTrue(self.delivered())
        self.assertEqual(run.state['survivors'], [])

    def test_a_fault_in_a_handoff_goes_to_that_handoff(self):
        run = self.drive(self.healing({'a-b': 'mended'}, lambda f, to: 'mended'))
        self.assertTrue(run.complete, self.end)
        self.assertEqual([f['scope'] for f in self.heals], ['edge:a-b'])

    def test_what_the_swarm_leaves_reaches_flash_healing_with_a_ruling_and_the_earlier_try(self):
        def rule(s):
            return dict(cause='Regression (Direct)', owner='b', node='b.py::broken', why='b breaks a')
        run = self.drive(self.healing({'a': 'x'}, lambda f, to: 'x' if f.get('ruling') else 'worse', rule=rule))
        self.assertFalse(run.complete)                # b's own file cannot turn a green here
        first, second = self.heals
        self.assertEqual((first['scope'], first['attempts']), ('card:a', []))
        self.assertIn('still red: a/t: a is broken', self.rulings[0]['attempts'][0]['why'])
        self.assertEqual((second['scope'], second['ruling']['why']), ('card:b', 'b breaks a'))
        self.assertEqual([t['at'] for t in second['attempts']], ['card:a'])
        self.assertEqual(len(self.rulings), 2)        # and then the same cause again: it ends
        self.assertIn('the same cause again', str(self.end))
        self.assertEqual([(s['feature'], s['test']) for s in run.state['survivors']], [('a', 't')])
        self.assertFalse(self.delivered())
        self.assertEqual({Path(p).read_text() for p in run.state['owned'] if '/product/' in p}, {'broken'},
                         'what did not hold was put back')

    def test_flash_healing_mends_a_fault_with_no_owner_by_code(self):
        nobody = lambda name: dict(key=None, edge=None, epoch=None)
        rule = lambda s: dict(cause='Regression (Direct)', owner='a', why='the whole app breaks in a')
        run = self.drive(self.healing({'ROOT': 'mended'}, lambda f, to: 'mended', rule=rule, place=nobody))
        self.assertTrue(run.complete, self.end)
        self.assertEqual([(f['scope'], f['ruling']['owner']) for f in self.heals], [('card:a', 'a')])

    def test_a_hole_in_the_specification_is_held_by_name_and_nobody_repairs(self):
        nobody = lambda name: dict(key=None, edge=None, epoch=None)
        rule = lambda s: dict(cause='Spec Hole (Undetermined)', owner='a', why='two readings', gap='which one wins')
        run = self.drive(self.healing({'ROOT': 'mended'}, None, rule=rule, place=nobody))
        self.assertFalse(run.complete)
        self.assertEqual(self.heals, [])
        self.assertIn('Spec Hole (Undetermined): which one wins', str(self.end))
        self.assertFalse(self.delivered())

    def test_a_healer_that_breaks_something_or_touches_a_test_is_put_back(self):
        def heal(f, to):
            tests = [p for p in self.run.state['born']['card:a']['files']]
            Path(tests[0]).write_text(CORPSE)          # outside its copy
            return 'mended'
        run = self.drive(self.healing({'a': 'mended'}, heal))
        self.assertTrue(run.complete, self.end)
        self.assertIn('changed outside its copy, put back', json.dumps(run.state['notes']))
        self.assertEqual(Path(run.state['born']['card:a']['files'][0]).read_text(), GOOD)

    def test_a_test_ariadne_finds_wrong_is_written_anew_by_someone_else(self):
        name, good = 'test_x.T.test_p01_add', GOOD.replace('assertEqual(add(2, 3), 5)', 'assertEqual(5, add(2, 3))')
        change, wrote = self.healing({}, lambda f, to: 'worse', edges=('a-b',), rule=lambda s: dict(
            cause='Evidence Defect', owner='a', test=name, why='the slice says otherwise')), []

        def wrong(code, f, reply, records):
            change(code, f, reply, records)
            if f['phase'] != 'execute':
                return
            if code == 'horus.run_suite':
                held, = self.run.state['born']['card:a']['files']
                for r in records[reply['report']]['rows']:
                    if r['feature'] == 'a':
                        r['test'] = name
                        if Path(held).read_text() == GOOD:
                            r.update(status='red', error='5 is not 5', offender=dict(key=None, epoch='a', edge=None))
            if code == 'megistus.testgen' and f.get('part'):
                held, = self.run.state['born']['card:a']['files']
                copy = Path(self.space)/f['ticket']
                copy.write_text(good)
                wrote.append((f['agent']['id'], [s['number'] for s in f['sentences']], f['turned_back']))
                reply['files'] = {held: str(copy)}
        run = self.drive(wrong)
        self.assertTrue(run.complete, self.end)
        (author, numbers, back), = wrote
        self.assertEqual((numbers, back[name]['why']), (['P01'], ['the slice says otherwise']))
        others = [i for job, ids in run.state['agents'].items() for i in ids if job.endswith('card:a')]
        self.assertNotIn(author, others)
        change, = run.state['changes']
        self.assertEqual((change['feature'], change['test'], change['author']), ('a', name, author))

    def test_an_examiner_step_not_satisfied_goes_to_healing_and_is_examined_again(self):
        change, looked = self.healing({}, lambda f, to: 'mended'), []

        def examine(code, f, reply, records):
            change(code, f, reply, records)
            if (code, f['phase']) == ('examiner.independent', 'execute'):
                looked.append(1)
                if len(looked) == 1:
                    reply['unsatisfied'] = [dict(name='step 3', epoch='b', why='no window opens')]
        run = self.drive(examine)
        self.assertTrue(run.complete, self.end)
        self.assertEqual([f['scope'] for f in self.heals], ['card:b'])
        self.assertIn('no window opens', json.dumps(self.heals[0]['offenders']))
        self.assertEqual(len(looked), 2)

    def test_a_failed_last_judgment_goes_the_same_way(self):
        asked = []

        def judge(code, f, reply, records):
            change(code, f, reply, records)
            if f['phase'] == 'execute' and f.get('gate') == 'root':
                asked.append(1)
                if len(asked) == 1:
                    reply.update(G2='FAIL', notes=dict(G2='nothing opens the inbox'))
        change = self.healing({}, lambda f, to: 'mended', rule=lambda s: dict(
            cause='Never-Built', owner='c', why='c never opens it'))
        run = self.drive(judge)
        self.assertTrue(run.complete, self.end)
        self.assertIn('nothing opens the inbox', json.dumps(self.rulings))
        self.assertEqual([f['scope'] for f in self.heals], ['card:c'])
        self.assertEqual(len(asked), 2)


if __name__ == '__main__':
    unittest.main()
