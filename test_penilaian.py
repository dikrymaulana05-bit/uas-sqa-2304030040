import unittest
from penilaian import hitung_nilai_akhir


class TestPenilaian(unittest.TestCase):
    def test_nilai_akhir(self):
        self.assertAlmostEqual(
            hitung_nilai_akhir(80, 90, 85), 85
        )


if __name__ == "__main__":
    unittest.main()