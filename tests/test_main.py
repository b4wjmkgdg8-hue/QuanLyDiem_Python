import sys
import os
import unittest

# Thêm thư mục src vào đường dẫn tìm kiếm module
sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.0), 7.5)
        self.assertEqual(tinh_diem_trung_binh(9.0, 9.0), 9.0)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.5), "Giỏi")
        self.assertEqual(xep_loai(7.0), "Khá")
        self.assertEqual(xep_loai(5.5), "Trung bình")
        self.assertEqual(xep_loai(4.0), "Yếu")


if __name__ == "__main__":
    unittest.main()

