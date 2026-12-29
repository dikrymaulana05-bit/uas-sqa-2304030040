import unittest
from penilaian import (
    hitung_nilai_akhir,
    tentukan_grade,
    tentukan_status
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


if __name__ == "__main__":
    unittest.main()