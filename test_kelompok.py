"""Test tambahan kelompok (file test dosen tidak diubah)."""
import unittest
from structures import ArrayRingQueue, LinkedQueue, LinkedDeque, StablePriorityQueue
from applications import ServiceDesk


class TestTambahan(unittest.TestCase):
    def test_ring_resize_saat_front_tidak_nol(self):
        q = ArrayRingQueue(3)
        for x in (1, 2, 3): q.enqueue(x)
        q.dequeue(); q.dequeue(); q.enqueue(4); q.enqueue(5)
        self.assertEqual(q.front_index, 2)
        q.enqueue(6)
        self.assertEqual((q.capacity, q.front_index, q.to_list()), (6, 0, [3, 4, 5, 6]))

    def test_ring_resize_berulang(self):
        q = ArrayRingQueue(1)
        for i in range(9): q.enqueue(i)
        self.assertEqual(q.capacity, 16)
        self.assertEqual(q.to_list(), list(range(9)))

    def test_linked_queue_drain_berulang(self):
        q = LinkedQueue()
        for r in range(3):
            q.enqueue(r); q.enqueue(r + 10)
            self.assertEqual([q.dequeue(), q.dequeue()], [r, r + 10])
            self.assertIsNone(q._tail)

    def test_deque_prev_next_setelah_remove(self):
        d = LinkedDeque()
        for x in range(4): d.add_last(x)
        d.remove_first(); d.remove_last()
        self.assertIsNone(d._head.prev)
        self.assertIsNone(d._tail.next)
        self.assertEqual(d.to_list(), [1, 2])

    def test_pq_prioritas_negatif_dan_tie(self):
        p = StablePriorityQueue()
        p.enqueue('a', 0); p.enqueue('b', -1); p.enqueue('c', 0)
        self.assertEqual([p.dequeue()[0] for _ in range(3)], ['b', 'a', 'c'])

    def test_desk_followup_front_berturut(self):
        s = ServiceDesk()
        s.return_to_front('F1'); s.return_to_front('F2')
        self.assertEqual([s.next_ticket()[1] for _ in range(2)], ['F2', 'F1'])

    def test_desk_starvation_normal(self):
        s = ServiceDesk(); s.submit_normal('N')
        for i in range(10):
            s.submit_urgent(i, 1)
            self.assertEqual(s.next_ticket()[0], 'urgent')
        self.assertEqual(s.pending_counts()['normal'], 1)


if __name__ == '__main__':
    unittest.main()
