nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# TUGAS 1: if-elif-else -> simpan nilai huruf A/B/C/D
if nilai >= 85:
    nilai_huruf = "A"
elif nilai >= 70:
    nilai_huruf = "B"
elif nilai >= 55:
    nilai_huruf = "C"
else:
    nilai_huruf = "D"

# TUGAS 2: satu if-else dengan operator and
# Kedua syarat: nilai >= 70 dan kehadiran >= 80
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

# TUGAS 3: Tampilkan laporan hasil dengan print()
print("========== HASIL AKADEMIK ==========")
print(f"Nama : {nama}")
print(f"NIM : {nim}")
print(f"Nilai Akhir : {nilai}")
print(f"Kehadiran : {kehadiran}%")
print(f"Nilai Huruf : {nilai_huruf}")
print(f"Status : {status}")
print("====================================")
