# Modul perhitungan nilai mahasiswa

def hitung_nilai_akhir(tugas, uts, uas):
    return (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)


def tentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


def tentukan_status(nilai):
    if nilai >= 65:
        return "Lulus"
    else:
        return "Tidak Lulus"
def validasi_nilai(teks):
    nilai = float(teks)

    if not 0 <= nilai <= 100:
        raise ValueError("Nilai harus antara 0 dan 100.")

    return nilai