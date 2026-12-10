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


# ======================================================================
# TUGAS KELOMPOK: simulasi 12 tiket + 3 edge case (hasil aktual dicetak)
# ======================================================================
def simulasi_12_tiket():
    print('\n=== SIMULASI 12 TIKET ===')
    desk = ServiceDesk()
    log = []

    def kirim(label, aksi, *args):
        aksi(*args)
        log.append(f'{label:<34} pending={desk.pending_counts()}')

    kirim('submit_normal N01', desk.submit_normal, 'N01')
    kirim('submit_normal N02', desk.submit_normal, 'N02')
    kirim('submit_normal N03', desk.submit_normal, 'N03')
    kirim('submit_urgent U01 (prio 2)', desk.submit_urgent, 'U01', 2)
    kirim('submit_urgent U02 (prio 1)', desk.submit_urgent, 'U02', 1)
    kirim('submit_urgent U03 (prio 2)', desk.submit_urgent, 'U03', 2)
    kirim('return_to_back F01', desk.return_to_back, 'F01')
    kirim('return_to_back F02', desk.return_to_back, 'F02')
    kirim('return_to_front F03', desk.return_to_front, 'F03')
    kirim('submit_normal N04', desk.submit_normal, 'N04')
    kirim('submit_urgent U04 (prio 0)', desk.submit_urgent, 'U04', 0)
    kirim('submit_normal N05', desk.submit_normal, 'N05')
    for line in log:
        print(line)

    print('--- urutan pelayanan ---')
    urutan = []
    nomor = 1
    while sum(desk.pending_counts().values()) > 0:
        jenis, tiket, prio = desk.next_ticket()
        urutan.append(tiket)
        print(f'{nomor:>2}. {jenis:<8} {tiket}  prio={prio}  sisa={desk.pending_counts()}')
        nomor += 1
    print('Urutan akhir:', urutan)
    return urutan


def edge_cases():
    print('\n=== EDGE CASE 1: starvation tiket normal ===')
    d = ServiceDesk()
    d.submit_normal('N-LAMA')
    for i in range(1, 6):
        d.submit_urgent(f'U{i}', 1)
        print(f'  putaran {i}: dilayani', d.next_ticket()[1], '| N-LAMA masih antre:', d.pending_counts()['normal'])
    print('  -> N-LAMA belum dilayani selama urgent terus datang')

    print('\n=== EDGE CASE 2: wrap-around lalu resize (front != 0) ===')
    q = ArrayRingQueue(3)
    for x in (1, 2, 3):
        q.enqueue(x)
    q.dequeue(); q.dequeue(); q.enqueue(4); q.enqueue(5)
    print('  sebelum resize: to_list', q.to_list(), 'front', q.front_index, 'cap', q.capacity, 'buffer', q._data)
    q.enqueue(6)
    print('  sesudah resize: to_list', q.to_list(), 'front', q.front_index, 'cap', q.capacity, 'buffer', q._data)
    q.clear()
    print('  setelah clear : cap', q.capacity, 'len', len(q))

    print('\n=== EDGE CASE 3: payload None/dict, prioritas negatif, deque singleton ===')
    p = StablePriorityQueue()
    p.enqueue({'id': 1}, 0); p.enqueue(None, -5); p.enqueue({'id': 2}, 0)
    print('  urutan prioritas:', p.to_priority_order())
    try:
        p.enqueue('x', True)
    except TypeError as e:
        print('  priority bool ditolak ->', type(e).__name__, e)
    dq = LinkedDeque(); dq.add_first('solo')
    print('  singleton remove_last:', dq.remove_last(), '| head/tail:', dq._head, dq._tail)
    try:
        ServiceDesk().next_ticket()
    except IndexError as e:
        print('  desk kosong -> IndexError:', e)


def edge_cases_desk():
    """Edge case khusus ServiceDesk (bagian D), di luar contoh dosen."""
    print('\n=== EDGE CASE D1: urgent datang saat follow-up sedang antre ===')
    d = ServiceDesk()
    d.return_to_back('F1'); d.return_to_back('F2')
    print('  dilayani:', d.next_ticket()[:2])
    d.submit_urgent('U-BARU', 5)
    print('  U-BARU (prio 5) masuk; berikutnya:', d.next_ticket()[:2], '| pending', d.pending_counts())
    print('  -> urgent menyalip follow-up walau prioritasnya angka besar')

    print('\n=== EDGE CASE D2: desk habis lalu dipakai lagi ===')
    d = ServiceDesk()
    d.submit_normal('N1'); d.return_to_front('F1'); d.submit_urgent('U1', 0)
    habis = [d.next_ticket()[1] for _ in range(3)]
    print('  dilayani:', habis, '| pending', d.pending_counts())
    try:
        d.next_ticket()
    except IndexError as e:
        print('  desk kosong -> IndexError:', e)
    d.return_to_front('F2'); d.submit_normal('N2')
    print('  dipakai lagi:', [d.next_ticket()[1] for _ in range(2)], '| pending', d.pending_counts())

    print('\n=== EDGE CASE D3: tiket None/dict & return_to_front berturut-turut ===')
    d = ServiceDesk()
    d.submit_normal(None); d.submit_normal({'id': 7})
    d.return_to_front('F1'); d.return_to_front('F2'); d.return_to_back('F3')
    print('  urutan:', [d.next_ticket()[1] for _ in range(5)])


if __name__ == '__main__':
    simulasi_12_tiket()
    edge_cases()
    edge_cases_desk()