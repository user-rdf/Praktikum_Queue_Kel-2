"""Test tambahan bagian D (ServiceDesk). File terpisah agar tidak bentrok dengan test_kelompok.py."""
import unittest
from applications import ServiceDesk


class TestDeskBagianD(unittest.TestCase):
    def test_urgent_menyalip_followup(self):
        s = ServiceDesk(); s.return_to_back('F1'); s.return_to_back('F2')
        self.assertEqual(s.next_ticket()[1], 'F1')
        s.submit_urgent('U', 5)
        self.assertEqual(s.next_ticket(), ('urgent', 'U', 5))
        self.assertEqual(s.next_ticket()[1], 'F2')

    def test_desk_dipakai_lagi_setelah_kosong(self):
        s = ServiceDesk(); s.submit_normal('N1'); s.return_to_front('F1'); s.submit_urgent('U1', 0)
        self.assertEqual([s.next_ticket()[1] for _ in range(3)], ['U1', 'F1', 'N1'])
        self.assertEqual(s.pending_counts(), {'urgent': 0, 'followup': 0, 'normal': 0})
        with self.assertRaises(IndexError):
            s.next_ticket()
        s.return_to_front('F2'); s.submit_normal('N2')
        self.assertEqual([s.next_ticket()[1] for _ in range(2)], ['F2', 'N2'])

    def test_tiket_none_dan_dict(self):
        s = ServiceDesk(); s.submit_normal(None); s.submit_normal({'id': 7})
        self.assertEqual(s.next_ticket(), ('normal', None, None))
        self.assertEqual(s.next_ticket(), ('normal', {'id': 7}, None))


if __name__ == '__main__':
    unittest.main()
