"""The queue alone, on a pretend clock: who gets which job, what is recorded, how it ends."""
import os
import random
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(os.environ['CHIRON_PACKAGE'])/'references/patrons/horus/scripts'))
from scheduler import Queue, size                                      # noqa: E402

RULE = dict(per_epoch=0.8, spares=2, seconds=dict(testgen=385, featuregen=242, wiring=48, healing=72))


class Scheduler(unittest.TestCase):
    def setUp(self):
        self.now = 0.0

    def queue(self, agents=3):
        return Queue(agents, RULE, lambda: self.now)

    def run_all(self, queue, seconds):
        """Every job, each asked as soon as what it needs is done. Returns the touched epochs by agent."""
        due, touched = {}, {}
        while True:
            done = {n for n, j in queue.jobs.items() if j['state'] == 'done'}
            for name, job in queue.jobs.items():
                if job['state'] == 'known' and set(job['needs']) <= done:
                    queue.ask(name)
            while (taken := queue.take()):
                job, seat = taken
                nodes = queue.jobs[job]['nodes']
                self.assertFalse(touched.setdefault(seat, set()) & nodes, f'{seat} met {job} again')
                touched[seat] |= nodes
                due[taken] = self.now + seconds(job)
            if not due:
                return touched
            first = min(due, key=due.get)
            self.now = due.pop(first)
            queue.give(*first)

    def test_the_size_comes_from_the_epochs(self):
        self.assertEqual(size(27, RULE), 22)
        self.assertEqual(size(27, RULE, 12), 12)
        self.assertEqual(size(1, RULE), 1)

    def test_nobody_meets_an_epoch_twice(self):
        q = self.queue()
        q.add('testgen/card:a', ['a'])
        for job, nodes in (('featuregen/card:a', 'a'), ('healing/card:a', 'a'), ('wiring/edge:a-b', 'ab')):
            q.add(job, nodes)
        q.add('featuregen/card:b', ['b'])
        q.ask('testgen/card:a')
        writer = q.take()[1]
        q.give('testgen/card:a', writer)
        for job in ('featuregen/card:a', 'healing/card:a', 'wiring/edge:a-b'):
            q.ask(job)
            other = q.take()[1]
            self.assertNotEqual(other, writer)
            q.give(job, other)
        q.ask('featuregen/card:b')
        self.assertEqual(q.take()[1], writer)

    def test_the_writer_of_the_whole_app_tests_gets_nothing_else(self):
        q = self.queue()
        q.add('testgen/ROOT', 'abc')
        q.add('featuregen/card:b', 'b')
        q.ask('testgen/ROOT')
        first = q.take()[1]
        q.give('testgen/ROOT', first)
        q.ask('featuregen/card:b')
        self.assertNotEqual(q.take()[1], first)
        self.assertEqual(q.record()['by_agent'][first]['left'], 'no job left for it')

    def test_one_folder_is_written_by_one_job_and_the_other_holds_no_agent(self):
        q = self.queue()
        q.add('wiring/edge:a-c', 'ac', locks=['c'])
        q.add('wiring/edge:b-c', 'bc', locks=['c'])
        q.ask('wiring/edge:a-c')
        q.ask('wiring/edge:b-c')
        job, seat = q.take()
        self.assertIsNone(q.take())
        self.assertEqual(len(q.seats), 1)
        self.now = 5
        q.give(job, seat)
        self.assertEqual(q.take()[0], 'wiring/edge:b-c')
        self.assertEqual(q.record()['by_job']['wiring/edge:b-c']['waited_for'], 'folder')

    def test_a_job_cut_off_goes_to_another_agent(self):
        q = self.queue()
        q.add('testgen/card:a', 'a')
        q.ask('testgen/card:a')
        _, first = q.take()
        q.give('testgen/card:a', first, done=False)
        q.ask('testgen/card:a')
        self.assertNotEqual(q.take()[1], first)

    def test_overflow_is_measured_against_this_run_only(self):
        q = self.queue()
        for name in 'abc':
            q.add(f'testgen/card:{name}', name)
            q.ask(f'testgen/card:{name}')
        for _ in 'abc':
            q.take()
        self.assertFalse(q.overflows('testgen/card:a', 900, landed=True))
        self.assertFalse(q.overflows('testgen/card:c', 10**9))      # more are without a piece than have one
        q.overflows('testgen/card:b', 400, landed=True)
        self.assertFalse(q.overflows('testgen/card:c', 900))
        self.assertTrue(q.overflows('testgen/card:c', 901))
        self.assertFalse(q.overflows('wiring/edge:x', 901))

    def test_twenty_seven_epochs_and_seventy_handoffs(self):
        rnd, cards = random.Random(1), [f'c{i}' for i in range(27)]
        pairs = rnd.sample([(a, b) for i, a in enumerate(cards) for b in cards[i + 1:]], 70)
        q = self.queue(size(27, RULE))
        q.add('testgen/ROOT', cards)
        for c in cards:
            q.add(f'testgen/card:{c}', [c])
            q.add(f'featuregen/card:{c}', [c], [f'testgen/card:{c}'])
        for a, b in pairs:
            q.add(f'wiring/edge:{a}-{b}', [a, b], [f'featuregen/card:{a}', f'featuregen/card:{b}'], [b])
        length = lambda job: RULE['seconds'][job.split('/')[0]] * rnd.uniform(0.5, 1.5)
        self.run_all(q, length)
        record = q.record(27)
        self.assertEqual(record['dispatches'], 28 + 27 + 70)
        self.assertLessEqual(record['most_at_once'], 22)
        for name, row in q.seats.items():
            total = row['work'] + row['nothing_ready'] + row['not_allowed']
            if not row['left']:
                self.assertAlmostEqual(total, self.now - row['came'], places=3, msg=name)
        self.assertTrue(0 < record['needed_per_epoch'] <= 28 / 27 + 0.01)

    def test_waiting_threads_all_get_their_turn(self):
        q = Queue(2, RULE)
        done = []

        def lane(i):
            job = f'featuregen/card:{i}'
            seat = q.wait(job)
            done.append(seat)
            q.give(job, seat)
        for i in range(12):
            q.add(f'featuregen/card:{i}', [str(i)])
        threads = [threading.Thread(target=lane, args=(i,)) for i in range(12)]
        [t.start() for t in threads]
        [t.join(10) for t in threads]
        self.assertEqual(len(done), 12)
        self.assertLessEqual(q.record()['most_at_once'], 2)


if __name__ == '__main__':
    unittest.main()
