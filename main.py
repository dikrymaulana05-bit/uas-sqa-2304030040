
from penilaian import (
    hitung_nilai_akhir,
    tentukan_grade,
    tentukan_status,
    validasi_nilai
)


def baca_nilai(pesan):
    while True:
        try:
            return validasi_nilai(input(pesan))
        except ValueError:
            print("Input tidak valid. Masukkan angka 0-100.")


print("================================")
print("PROGRAM PENGHITUNG NILAI MAHASISWA")
print("================================")

tugas = baca_nilai("Masukkan nilai tugas: ")
uts = baca_nilai("Masukkan nilai UTS: ")
uas = baca_nilai("Masukkan nilai UAS: ")

nilai_akhir = hitung_nilai_akhir(tugas, uts, uas)
grade = tentukan_grade(nilai_akhir)
status = tentukan_status(nilai_akhir)

print(f"Nilai akhir: {nilai_akhir:.2f}")
print(f"Grade: {grade}")
print(f"Status: {status}")
