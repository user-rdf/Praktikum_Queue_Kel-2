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
        raise NotImplementedError('TODO E1 normal')

    def submit_urgent(self, ticket, priority: int):
        # E2: Priority queue (angka lebih kecil lebih penting).
        raise NotImplementedError('TODO E2 urgent')

    def return_to_front(self, ticket):
        # E3: Deque, masuk depan.
        raise NotImplementedError('TODO E3 followup front')

    def return_to_back(self, ticket):
        # E4: Deque, masuk belakang.
        raise NotImplementedError('TODO E4 followup back')

    def next_ticket(self):
        # E5: urgent → followup → normal. Tuple (jenis, ticket, priority).
        raise NotImplementedError('TODO E5 next_ticket')

    def pending_counts(self):
        # E6: dict {'urgent': ..., 'followup': ..., 'normal': ...}
        raise NotImplementedError('TODO E6 pending_counts')
