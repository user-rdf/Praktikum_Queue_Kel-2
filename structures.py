"""STARTER Praktikum Pertemuan 06 — Queue, Deque, Priority Queue.

Isikan TODO tanpa mengubah nama kelas, metode, signature, atau kontrak.
Ketentuan: kosong -> IndexError; None adalah payload sah.
Untuk Priority Queue, bilangan priority lebih kecil = lebih mendesak;
prioritas sama dilayani berdasarkan urutan masuk (stable tie).
"""
from __future__ import annotations
from dataclasses import dataclass
import heapq
from typing import Any


class ArrayRingQueue:
    # TODO A: Implementasikan circular buffer; resize 2x ketika penuh.
    def __init__(self, capacity: int = 4):
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 1:
            raise ValueError('capacity must be a positive integer')
        self._initial_capacity = capacity
        self._data = [None] * capacity
        self._front = 0
        self._size = 0

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._data)

    @property
    def front_index(self):
        return self._front

    def is_empty(self):
        return self._size == 0

    def _resize(self, new_capacity: int):
        # A1: Copy elemen menurut urutan LOGIS; reset front = 0.
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._front + i) % len(self._data)]
        self._data = new_data
        self._front = 0

    def enqueue(self, value: Any):
        # A2: Resize jika penuh, tentukan slot belakang modulo kapasitas.
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        rear = (self._front + self._size) % len(self._data)
        self._data[rear] = value
        self._size += 1

    def dequeue(self):
        # A3: Ambil elemen tertua, pindahkan front modulo kapasitas.
        if self._size == 0:
            raise IndexError('dequeue from empty queue')
        value = self._data[self._front]
        self._data[self._front] = None  
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        if self._size == 0:
            self._front = 0  
        return value

    def peek(self):
        # A4: Lihat elemen pertama tanpa menghapus.
        if self._size == 0:
            raise IndexError('peek from empty queue')
        return self._data[self._front]

    def to_list(self):
        # A5: Return data dari depan ke belakang. Dipakai untuk tracing.
        return [self._data[(self._front + i) % len(self._data)]
                for i in range(self._size)]

    def clear(self):
        # A6: Kembali ke kapasitas awal dan state kosong.
        self._data = [None] * self._initial_capacity
        self._front = 0
        self._size = 0


@dataclass(slots=True)
class _QueueNode:
    value: Any
    next: _QueueNode | None = None


class LinkedQueue:
    # TODO B: head = front, tail = rear; dua operasi utama O(1).
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def enqueue(self, value):
        # B1: Tambahkan node baru di tail; perlakukan empty secara khusus.
        raise NotImplementedError('TODO B1 enqueue')

    def dequeue(self):
        # B2: Lepas node head; ketika drain, tail harus None.
        raise NotImplementedError('TODO B2 dequeue')

    def peek(self):
        # B3: Lihat value head tanpa mengubah struktur.
        raise NotImplementedError('TODO B3 peek')

    def to_list(self):
        # B4: Traversal dari head hingga None.
        raise NotImplementedError('TODO B4 to_list')


@dataclass(slots=True)
class _DequeNode:
    value: Any
    prev: _DequeNode | None = None
    next: _DequeNode | None = None


class LinkedDeque:
    # TODO C: gunakan doubly linked nodes dan end-ops O(1).
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def add_first(self, value):
        raise NotImplementedError('TODO C1 add_first')

    def add_last(self, value):
        raise NotImplementedError('TODO C2 add_last')

    def remove_first(self):
        raise NotImplementedError('TODO C3 remove_first')

    def remove_last(self):
        raise NotImplementedError('TODO C4 remove_last')

    def peek_first(self):
        raise NotImplementedError('TODO C5 peek_first')

    def peek_last(self):
        raise NotImplementedError('TODO C6 peek_last')

    def to_list(self):
        raise NotImplementedError('TODO C7 to_list')


class StablePriorityQueue:
    # TODO D: heapq + (priority, sequence, payload) agar tie stable.
    def __init__(self):
        self._heap = []
        self._sequence = 0

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return not self._heap

    def enqueue(self, value, priority: int):
        # D1: validasi integer (bool harus ditolak), heappush.
        raise NotImplementedError('TODO D1 enqueue')

    def dequeue(self):
        # D2: kembalikan tuple (value, priority).
        raise NotImplementedError('TODO D2 dequeue')

    def peek(self):
        # D3: kembalikan tuple (value, priority) tanpa menghapus.
        raise NotImplementedError('TODO D3 peek')

    def to_priority_order(self):
        # D4: urutan layanan sebagai list tuple tanpa mengubah heap.
        raise NotImplementedError('TODO D4 to_priority_order')
