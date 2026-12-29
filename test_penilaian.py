import unittest
from penilaian import hitung_nilai_akhir, tentukan_grade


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


if __name__ == "__main__":
    unittest.main()