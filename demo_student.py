from structures import ArrayRingQueue, LinkedDeque, StablePriorityQueue
from applications import ServiceDesk

q = ArrayRingQueue(3)
for item in ('A', 'B', 'C'):
    q.enqueue(item)
print('FIFO:', q.to_list(), 'ambil', q.dequeue())

d = LinkedDeque();d.add_last('B');d.add_first('A')
print('Deque:', d.to_list(), 'ambil belakang', d.remove_last())

p = StablePriorityQueue()
p.enqueue('P2',2);p.enqueue('P1',1)
print('Prioritas:', p.dequeue())

s = ServiceDesk();s.submit_normal('N01');s.submit_urgent('U01',0)
print('Desk:', s.next_ticket())
