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
        node = _QueueNode(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        # B2: Lepas node head; ketika drain, tail harus None.
        if self._head is None:
            raise IndexError('dequeue from empty queue')
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        node.next = None
        self._size -= 1
        return node.value

    def peek(self):
        # B3: Lihat value head tanpa mengubah struktur.
        if self._head is None:
            raise IndexError('peek from empty queue')
        return self._head.value

    def to_list(self):
        # B4: Traversal dari head hingga None.
        out, cur = [], self._head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out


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
        node = _DequeNode(value)
        if self._head is None:
            self._head = self._tail = node
        else:
            node.next = self._head
            self._head.prev = node
            self._head = node
        self._size += 1

    def add_last(self, value):
        node = _DequeNode(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            node.prev = self._tail
            self._tail.next = node
            self._tail = node
        self._size += 1

    def remove_first(self):
        if self._head is None:
            raise IndexError('remove_first from empty deque')
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        else:
            self._head.prev = None
        node.next = None
        self._size -= 1
        return node.value

    def remove_last(self):
        if self._tail is None:
            raise IndexError('remove_last from empty deque')
        node = self._tail
        self._tail = node.prev
        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None
        node.prev = None
        self._size -= 1
        return node.value

    def peek_first(self):
        if self._head is None:
            raise IndexError('peek_first from empty deque')
        return self._head.value

    def peek_last(self):
        if self._tail is None:
            raise IndexError('peek_last from empty deque')
        return self._tail.value

    def to_list(self):
        out, cur = [], self._head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out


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
        if isinstance(priority, bool) or not isinstance(priority, int):
            raise TypeError('priority must be an integer')
        # sequence unik -> perbandingan tuple tidak pernah sampai ke value,
        # sehingga payload yang tidak bisa dibandingkan (dict) tetap aman.
        heapq.heappush(self._heap, (priority, self._sequence, value))
        self._sequence += 1

    def dequeue(self):
        # D2: kembalikan tuple (value, priority).
        if not self._heap:
            raise IndexError('dequeue from empty priority queue')
        priority, _, value = heapq.heappop(self._heap)
        return value, priority

    def peek(self):
        # D3: kembalikan tuple (value, priority) tanpa menghapus.
        if not self._heap:
            raise IndexError('peek from empty priority queue')
        priority, _, value = self._heap[0]
        return value, priority

    def to_priority_order(self):
        # D4: urutan layanan sebagai list tuple tanpa mengubah heap.
        # sorted() bekerja pada salinan; key eksplisit agar value tidak dibandingkan.
        ordered = sorted(self._heap, key=lambda item: (item[0], item[1]))
        return [(value, priority) for priority, _, value in ordered]

