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


if __name__ == '__main__':
    unittest.main()
