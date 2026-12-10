"""Tugas kelompok: integrasi Campus Service Desk (lihat Tugas_Kelompok_P06.md).

Kebijakan studi kasus: urgent > followup > normal.
Anggota kelompok wajib mengkritisi potensi starvation akibat prioritas mutlak.
"""
from structures import ArrayRingQueue, LinkedDeque, StablePriorityQueue

class ServiceDesk:
    def __init__(self):
        self.normal = ArrayRingQueue()
        self.followup = LinkedDeque()
        self.urgent = StablePriorityQueue()

    def submit_normal(self, ticket):
        # E1: FIFO queue.
        self.normal.enqueue(ticket)

    def submit_urgent(self, ticket, priority: int):
        # E2: Priority queue (angka lebih kecil lebih penting).
        self.urgent.enqueue(ticket, priority)

    def return_to_front(self, ticket):
        # E3: Deque, masuk depan.
        self.followup.add_first(ticket)

    def return_to_back(self, ticket):
        # E4: Deque, masuk belakang.
        self.followup.add_last(ticket)

    def next_ticket(self):
        # E5: urgent → followup → normal. Tuple (jenis, ticket, priority).
        if not self.urgent.is_empty():
            ticket, priority = self.urgent.dequeue()
            return ('urgent', ticket, priority)
        if not self.followup.is_empty():
            return ('followup', self.followup.remove_first(), None)
        if not self.normal.is_empty():
            return ('normal', self.normal.dequeue(), None)
        raise IndexError('no pending tickets')

    def pending_counts(self):
        # E6: dict {'urgent': ..., 'followup': ..., 'normal': ...}
        return {'urgent': len(self.urgent),
                'followup': len(self.followup),
                'normal': len(self.normal)}