
import unittest

from penilaian import (
    hitung_nilai_akhir,
    tentukan_grade,
    tentukan_status,
    validasi_nilai
)


class TestPenilaian(unittest.TestCase):

    def test_nilai_akhir(self):
        self.assertAlmostEqual(
            hitung_nilai_akhir(80, 90, 85), 85
        )

    def test_grade(self):
        self.assertEqual(tentukan_grade(85), "A")
        self.assertEqual(tentukan_grade(75), "B")
        self.assertEqual(tentukan_grade(65), "C")
        self.assertEqual(tentukan_grade(50), "D")
        self.assertEqual(tentukan_grade(49), "E")

    def test_status(self):
        self.assertEqual(tentukan_status(65), "Lulus")
        self.assertEqual(tentukan_status(64), "Tidak Lulus")

    def test_validasi_input_valid(self):
        self.assertEqual(validasi_nilai("0"), 0)
        self.assertEqual(validasi_nilai("80"), 80)
        self.assertEqual(validasi_nilai("100"), 100)

    def test_validasi_input_invalid(self):
        for nilai in ["-1", "101", "150", "A"]:
            with self.subTest(nilai=nilai):
                with self.assertRaises(ValueError):
                    validasi_nilai(nilai)


if __name__ == "__main__":
    unittest.main()
