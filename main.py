from penilaian import hitung_nilai_akhir, tentukan_grade, tentukan_status

print("================================")
print("PROGRAM PENGHITUNG NILAI MAHASISWA")
print("================================")

tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))

nilai_akhir = hitung_nilai_akhir(tugas, uts, uas)
grade = tentukan_grade(nilai_akhir)
status = tentukan_status(nilai_akhir)

print(f"Nilai akhir: {nilai_akhir:.2f}")
print(f"Grade: {grade}")
print(f"Status: {status}")