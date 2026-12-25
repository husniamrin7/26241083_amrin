
# ==========================================
# UAS PEMROGRAMAN DASAR
# Nama  : [Nama Kamu]
# NIM   : [NIM Kamu]
# ==========================================

print("===================================")
print("       PROGRAM UAS PYTHON")
print("===================================")

# 1. VARIABEL
nama = input("Masukkan nama Anda: ")
nim = input("Masukkan NIM Anda: ")

# 2. INPUT DATA DARI PENGGUNA
print("\n--- INPUT DATA ---")
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

# 3. OPERASI ARITMATIKA
print("\n--- OPERASI ARITMATIKA ---")

tambah = angka1 + angka2
kurang = angka1 - angka2
kali = angka1 * angka2

print("Penjumlahan :", tambah)
print("Pengurangan :", kurang)
print("Perkalian   :", kali)

if angka2 != 0:
    bagi = angka1 / angka2
    print("Pembagian   :", bagi)
else:
    print("Pembagian   : Tidak bisa dibagi nol")

# 4. KOMPARASI (PERBANDINGAN)
print("\n--- OPERASI KOMPARASI ---")

print("Angka pertama > angka kedua :", angka1 > angka2)
print("Angka pertama < angka kedua :", angka1 < angka2)
print("Angka pertama == angka kedua:", angka1 == angka2)
print("Angka pertama != angka kedua:", angka1 != angka2)
print("Angka pertama >= angka kedua:", angka1 >= angka2)
print("Angka pertama <= angka kedua:", angka1 <= angka2)

# 5. LOGIKA BOOLEAN
print("\n--- LOGIKA BOOLEAN ---")

logika_and = angka1 > 0 and angka2 > 0
logika_or = angka1 > 0 or angka2 > 0
logika_not = not (angka1 > 0)

print("AND (Kedua angka positif) :", logika_and)
print("OR (Salah satu positif)   :", logika_or)
print("NOT (Angka pertama tidak positif):", logika_not)

# 6. IF, ELIF, DAN ELSE
print("\n--- HASIL PERBANDINGAN ---")

if angka1 > angka2:
    print("Angka pertama lebih besar dari angka kedua")

elif angka1 < angka2:
    print("Angka kedua lebih besar dari angka pertama")

else:
    print("Kedua angka memiliki nilai yang sama")

# Kondisi tambahan
print("\n--- KETERANGAN ANGKA PERTAMA ---")

if angka1 > 0:
    print("Angka pertama adalah bilangan positif")

elif angka1 < 0:
    print("Angka pertama adalah bilangan negatif")

else:
    print("Angka pertama adalah nol")

# PENUTUP
print("\n===================================")
print("          PROGRAM SELESAI")
print("===================================")
print("Nama :", nama)
print("NIM  :", nim)
print("Terima kasih telah menggunakan program ini!")

