"""Kontrak publik unit-test Queue, Deque, Priority Queue. Jangan ubah untuk mengakali nilai."""
import unittest
from structures import ArrayRingQueue, LinkedQueue, LinkedDeque, StablePriorityQueue
from applications import ServiceDesk


class QueueContract:
    Factory = None
    def make(self):
        return self.Factory()

    def test_01_initial_empty(self):
        q=self.make();self.assertTrue(q.is_empty());self.assertEqual(len(q),0);self.assertEqual(q.to_list(),[])
    def test_02_enqueue_preserves_fifo(self):
        q=self.make();[q.enqueue(x) for x in ('A','B','C')];self.assertEqual(q.to_list(),['A','B','C'])
    def test_03_dequeue_returns_oldest(self):
        q=self.make();[q.enqueue(x) for x in [1,2,3]];self.assertEqual([q.dequeue(),q.dequeue(),q.dequeue()],[1,2,3])
    def test_04_peek_no_removal(self):
        q=self.make();q.enqueue('X');q.enqueue('Y');self.assertEqual(q.peek(),'X');self.assertEqual(len(q),2)
    def test_05_empty_dequeue(self):
        with self.assertRaises(IndexError):self.make().dequeue()
    def test_06_empty_peek(self):
        with self.assertRaises(IndexError):self.make().peek()
    def test_07_none_is_valid_payload(self):
        q=self.make();q.enqueue(None);self.assertEqual(len(q),1);self.assertIsNone(q.dequeue())
    def test_08_duplicates(self):
        q=self.make();[q.enqueue(x) for x in [5,5,5]];self.assertEqual([q.dequeue(),q.dequeue(),q.dequeue()],[5,5,5])
    def test_09_reuse_after_drain(self):
        q=self.make();q.enqueue(1);q.dequeue();q.enqueue(9);self.assertEqual(q.to_list(),[9]);self.assertEqual(q.dequeue(),9)
    def test_10_interleaved(self):
        q=self.make();q.enqueue('a');q.enqueue('b');self.assertEqual(q.dequeue(),'a');q.enqueue('c');self.assertEqual(q.to_list(),['b','c'])
    def test_11_long_flight(self):
        q=self.make();[q.enqueue(i) for i in range(100)];self.assertEqual([q.dequeue() for _ in range(100)],list(range(100)))
    def test_12_size_track(self):
        q=self.make();[q.enqueue(i) for i in range(7)];self.assertEqual(len(q),7);[q.dequeue() for _ in range(4)];self.assertEqual(len(q),3)


class TestArrayRingQueue(QueueContract, unittest.TestCase):
    Factory=ArrayRingQueue
    def test_13_initial_capacity(self):
        q=ArrayRingQueue(3);self.assertEqual(q.capacity,3);self.assertEqual(q.front_index,0)
    def test_14_reject_invalid_capacity(self):
        for invalid in (0,-1,1.2,True,'3'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError): ArrayRingQueue(invalid)
    def test_15_wrap_around(self):
        q=ArrayRingQueue(3);[q.enqueue(i) for i in [1,2,3]];q.dequeue();q.dequeue();q.enqueue(4);q.enqueue(5)
        self.assertEqual(q.to_list(),[3,4,5]);self.assertEqual(q.capacity,3)
    def test_16_resize_keeps_order(self):
        q=ArrayRingQueue(3);[q.enqueue(i) for i in [1,2,3]];q.dequeue();q.dequeue();q.enqueue(4);q.enqueue(5)
        q.enqueue(6);self.assertEqual(q.capacity,6);self.assertEqual(q.to_list(),[3,4,5,6]);self.assertEqual(q.front_index,0)
    def test_17_resize_from_single(self):
        q=ArrayRingQueue(1);q.enqueue('a');q.enqueue('b');self.assertEqual(q.capacity,2);self.assertEqual(q.to_list(),['a','b'])
    def test_18_clear(self):
        q=ArrayRingQueue(3);[q.enqueue(x) for x in range(6)];q.clear();self.assertEqual(q.capacity,3);self.assertTrue(q.is_empty());q.enqueue(11);self.assertEqual(q.dequeue(),11)
    def test_19_no_shrink(self):
        q=ArrayRingQueue(2);[q.enqueue(i) for i in range(20)];c=q.capacity;[q.dequeue() for _ in range(20)];self.assertEqual(q.capacity,c)
    def test_20_front_reset_after_empty(self):
        q=ArrayRingQueue(4);q.enqueue(1);q.enqueue(2);q.dequeue();q.dequeue();self.assertEqual(q.front_index,0)


class TestLinkedQueue(QueueContract, unittest.TestCase):
    Factory=LinkedQueue
    def test_13_empty_head_tail(self):
        q=LinkedQueue();self.assertIsNone(q._head);self.assertIsNone(q._tail)
    def test_14_single_node_head_tail(self):
        q=LinkedQueue();q.enqueue('x');self.assertIs(q._head,q._tail)
    def test_15_tail_reset_on_drain(self):
        q=LinkedQueue();q.enqueue('x');q.dequeue();self.assertIsNone(q._head);self.assertIsNone(q._tail)
    def test_16_tail_pointer_to_new_node(self):
        q=LinkedQueue();q.enqueue(1);old=q._tail;q.enqueue(2);self.assertIs(old.next,q._tail)
    def test_17_reused_singleton(self):
        q=LinkedQueue();q.enqueue(1);q.dequeue();q.enqueue(2);self.assertIs(q._head,q._tail);self.assertEqual(q.to_list(),[2])
    def test_18_preserve_none_and_object(self):
        q=LinkedQueue();obj={'x':1};q.enqueue(None);q.enqueue(obj);self.assertIsNone(q.dequeue());self.assertIs(q.dequeue(),obj)


class TestLinkedDeque(unittest.TestCase):
    def test_01_empty(self):
        d=LinkedDeque();self.assertEqual(len(d),0);self.assertTrue(d.is_empty());self.assertEqual(d.to_list(),[])
    def test_02_add_first(self):
        d=LinkedDeque();d.add_first('A');d.add_first('B');self.assertEqual(d.to_list(),['B','A'])
    def test_03_add_last(self):
        d=LinkedDeque();d.add_last(1);d.add_last(2);self.assertEqual(d.to_list(),[1,2])
    def test_04_mixed_insertion(self):
        d=LinkedDeque();d.add_first(2);d.add_last(3);d.add_first(1);self.assertEqual(d.to_list(),[1,2,3])
    def test_05_remove_first(self):
        d=LinkedDeque();[d.add_last(x) for x in ['a','b']];self.assertEqual(d.remove_first(),'a');self.assertEqual(d.to_list(),['b'])
    def test_06_remove_last(self):
        d=LinkedDeque();[d.add_last(x) for x in ['a','b']];self.assertEqual(d.remove_last(),'b');self.assertEqual(d.to_list(),['a'])
    def test_07_peeks_do_not_remove(self):
        d=LinkedDeque();d.add_last(4);d.add_last(6);self.assertEqual(d.peek_first(),4);self.assertEqual(d.peek_last(),6);self.assertEqual(len(d),2)
    def test_08_empty_remove_first(self):
        with self.assertRaises(IndexError):LinkedDeque().remove_first()
    def test_09_empty_remove_last(self):
        with self.assertRaises(IndexError):LinkedDeque().remove_last()
    def test_10_empty_peek_first(self):
        with self.assertRaises(IndexError):LinkedDeque().peek_first()
    def test_11_empty_peek_last(self):
        with self.assertRaises(IndexError):LinkedDeque().peek_last()
    def test_12_singleton_both_ends(self):
        d=LinkedDeque();d.add_first('x');self.assertEqual(d.remove_last(),'x');self.assertTrue(d.is_empty());self.assertIsNone(d._head);self.assertIsNone(d._tail)
    def test_13_singleton_backwards(self):
        d=LinkedDeque();d.add_last('x');self.assertEqual(d.remove_first(),'x');self.assertIsNone(d._head);self.assertIsNone(d._tail)
    def test_14_chain_invariants(self):
        d=LinkedDeque();[d.add_last(x) for x in range(5)];cur=d._head;arr=[]
        while cur:
            arr.append(cur.value)
            if cur.next:self.assertIs(cur.next.prev,cur)
            cur=cur.next
        self.assertEqual(arr,list(range(5)));self.assertIsNone(d._head.prev);self.assertIsNone(d._tail.next)
    def test_15_duplicated_values(self):
        d=LinkedDeque();d.add_first(None);d.add_last(None);self.assertIsNone(d.remove_first());self.assertIsNone(d.remove_last())
    def test_16_stress(self):
        d=LinkedDeque();[d.add_last(i) for i in range(50)];[d.add_first(-i) for i in range(1,51)];self.assertEqual(len(d),100)
        self.assertEqual([d.remove_first() for _ in range(50)],list(range(-50,0)))
        self.assertEqual([d.remove_last() for _ in range(50)],list(range(49,-1,-1)))
        self.assertTrue(d.is_empty())


class TestStablePriorityQueue(unittest.TestCase):
    def test_01_empty(self):
        p=StablePriorityQueue();self.assertTrue(p.is_empty());self.assertEqual(len(p),0)
    def test_02_min_priority_first(self):
        p=StablePriorityQueue();p.enqueue('P3',3);p.enqueue('P1',1);p.enqueue('P2',2);self.assertEqual([p.dequeue()[0] for _ in range(3)],['P1','P2','P3'])
    def test_03_tie_fifo(self):
        p=StablePriorityQueue();[p.enqueue(c,1) for c in 'ABC'];self.assertEqual([p.dequeue()[0] for _ in range(3)],['A','B','C'])
    def test_04_peek_does_not_remove(self):
        p=StablePriorityQueue();p.enqueue('B',2);p.enqueue('A',1);self.assertEqual(p.peek(),('A',1));self.assertEqual(len(p),2)
    def test_05_singleton(self):
        p=StablePriorityQueue();p.enqueue(9,5);self.assertEqual(p.dequeue(),(9,5));self.assertTrue(p.is_empty())
    def test_06_empty_dequeue(self):
        with self.assertRaises(IndexError):StablePriorityQueue().dequeue()
    def test_07_empty_peek(self):
        with self.assertRaises(IndexError):StablePriorityQueue().peek()
    def test_08_negative_priorities(self):
        p=StablePriorityQueue();p.enqueue('A',0);p.enqueue('B',-1);self.assertEqual(p.dequeue(),('B',-1))
    def test_09_reject_bool(self):
        with self.assertRaises(TypeError):StablePriorityQueue().enqueue('x',True)
    def test_10_reject_nonint(self):
        with self.assertRaises(TypeError):StablePriorityQueue().enqueue('x','high')
    def test_11_unorderable_payloads(self):
        p=StablePriorityQueue();a={'a':1};b={'b':2};p.enqueue(a,1);p.enqueue(b,1);self.assertIs(p.dequeue()[0],a);self.assertIs(p.dequeue()[0],b)
    def test_12_sorted_view_no_mutation(self):
        p=StablePriorityQueue();p.enqueue('c',3);p.enqueue('a',1);p.enqueue('b',2);self.assertEqual(p.to_priority_order(),[('a',1),('b',2),('c',3)]);self.assertEqual(len(p),3)
    def test_13_int_priority_support(self):
        p=StablePriorityQueue();p.enqueue(None,0);self.assertEqual(p.dequeue(),(None,0))
    def test_14_interleaving(self):
        p=StablePriorityQueue();p.enqueue('N',5);p.enqueue('H',1);self.assertEqual(p.dequeue(),('H',1));p.enqueue('S',0);self.assertEqual(p.dequeue(),('S',0));self.assertEqual(p.dequeue(),('N',5))
    def test_15_stress_order(self):
        p=StablePriorityQueue();[p.enqueue(str(i),i%7) for i in range(100)];out=[p.dequeue()[1] for _ in range(100)];self.assertEqual(out,sorted(out))
    def test_16_size_and_errors(self):
        p=StablePriorityQueue();[p.enqueue(i,i) for i in range(5)];self.assertEqual(len(p),5);[p.dequeue() for _ in range(5)];self.assertEqual(len(p),0)


class TestServiceDesk(unittest.TestCase):
    def test_01_normal_fifo(self):
        s=ServiceDesk();s.submit_normal('A');s.submit_normal('B');self.assertEqual(s.next_ticket(),('normal','A',None));self.assertEqual(s.next_ticket(),('normal','B',None))
    def test_02_urgent_over_normal(self):
        s=ServiceDesk();s.submit_normal('N');s.submit_urgent('U',0);self.assertEqual(s.next_ticket(),('urgent','U',0))
    def test_03_urgent_priority(self):
        s=ServiceDesk();s.submit_urgent('P2',2);s.submit_urgent('P1',1);self.assertEqual(s.next_ticket(),('urgent','P1',1))
    def test_04_urgent_equal_priority(self):
        s=ServiceDesk();s.submit_urgent('A',1);s.submit_urgent('B',1);self.assertEqual(s.next_ticket()[1],'A');self.assertEqual(s.next_ticket()[1],'B')
    def test_05_followup_both_ends(self):
        s=ServiceDesk();s.return_to_back('A');s.return_to_back('B');s.return_to_front('X');self.assertEqual([s.next_ticket()[1] for _ in range(3)],['X','A','B'])
    def test_06_followup_over_normal(self):
        s=ServiceDesk();s.submit_normal('N');s.return_to_front('F');self.assertEqual(s.next_ticket()[0],'followup')
    def test_07_counts(self):
        s=ServiceDesk();s.submit_normal('N');s.submit_urgent('U',0);s.return_to_back('F');self.assertEqual(s.pending_counts(),{'urgent':1,'followup':1,'normal':1})
    def test_08_empty(self):
        with self.assertRaises(IndexError):ServiceDesk().next_ticket()
