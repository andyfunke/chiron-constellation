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
                   settings=settings)
        self.run = run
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
        return [r for r in run.state['ledger'] if r.get('epoch')]

    def test_a_different_agent_takes_the_epoch_over_when_its_tests_are_frozen(self):
        run = self.run_it()
        self.assertTrue(run.complete, self.end)
        steps = {}
        for r in self.owned(run):
            steps.setdefault((r['tier'], r['epoch']), []).append(r['operator'])
        tests, code = ['hecate.enumerate', 'megistus.testgen'], ['megistus.lower_plan', 'megistus.lower_code']
        self.assertEqual(steps, {
            ('testgen', 'card:a'): tests, ('testgen', 'card:b'): tests,
            ('testgen', 'ROOT'): ['hecate.enumerate', 'megistus.root_integration_testgen'],
            ('featuregen', 'card:a'): code, ('featuregen', 'card:b'): code,
            ('wiring', 'edge:a-b'): ['horus.wire']})
        self.assertEqual({k: a['id'] for k, a in run.state['agents'].items()},
                         {f'{tier}/{epoch}': f'{tier} agent of {epoch}' for tier, epoch in steps})

    def test_the_agents_work_at_the_same_time_and_none_waits_for_another_epoch(self):
        self.manifest.update(cards=[f'c{n}' for n in range(40)], crossings=[])
        everyone, slow, built = threading.Barrier(41), threading.Event(), []

        def change(code, f, reply, records):
            if f['phase'] != 'execute':
                return
            if code == 'hecate.enumerate':
                everyone.wait(20)                      # passes only if all 41 are at work at once
            if code == 'megistus.testgen' and f['scope'] == 'card:c0':
                self.assertTrue(slow.wait(60), 'the other epochs waited for c0')
            if code == 'megistus.lower_code':
                with self.lock:
                    built.append(f['scope'])
                    if len(built) == 39:               # everyone else has code; c0 has no tests yet
                        slow.set()
            if code == 'horus.wire' or f.get('job') == 'Wiring':
                raise RuntimeError('far enough')
        run = self.run_it(change)
        self.assertEqual(built[-1], 'card:c0')
        self.assertEqual(run.state['swarm'], dict(
            epochs=dict(testgen=41, featuregen=40), agents=81, replaced=0, at_once=41))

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

    def test_a_second_agent_on_an_epoch_is_refused_unless_the_first_is_lost(self):
        def change(why):
            def swap(code, f, reply, records):
                if (code, f['scope'], f['phase']) == ('megistus.lower_code', 'card:a', 'execute'):
                    reply.update(agent='someone new', **why)
            return swap
        run = self.run_it(change({}))
        self.assertFalse(run.complete)
        self.assertIn('a second agent on featuregen/card:a', str(self.end))
        self.space += '/again'
        run = self.run_it(change(dict(agent_lost='its context was full')))
        self.assertTrue(run.complete, self.end)
        self.assertEqual(run.state['agents']['featuregen/card:a']['lost'],
                         [dict(id='featuregen agent of card:a', why='its context was full')])

    def test_the_agent_that_wrote_the_tests_may_not_write_the_code_nor_the_wire(self):
        for taken, by in ('featuregen', 'testgen'), ('wiring', 'featuregen'):
            def change(code, f, reply, records, taken=taken, by=by):
                if f.get('agent', {}).get('tier') == taken and 'b' in f['agent']['epoch'][5:]:
                    reply['agent'] = by + ' agent of card:b'
            run = self.run_it(change)
            self.assertFalse(run.complete)
            self.assertRegex(str(self.end), f'one agent on two epochs: {by} agent of card:b owns {by}/card:b, not {taken}/')
            self.space += '/again'

    def test_one_agent_on_two_epochs_or_an_unnamed_one_is_refused(self):
        for name, said in ('the same one', 'one agent on two epochs'), (None, 'did not say which agent'):
            def change(code, f, reply, records, name=name):
                if f.get('agent'):
                    reply['agent'] = name
            run = self.run_it(change)
            self.assertFalse(run.complete)
            self.assertIn(said, str(self.end))
            self.space += '/again'


if __name__ == '__main__':
    unittest.main()
