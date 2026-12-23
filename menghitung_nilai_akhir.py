
# Aplikasi Penghitung Nilai Akhir Mahaiswa

print("================================")
print(" APLIKASI PENGHITUNG NILAI AKHIR")
print("================================")

nama = input("Masukkan nama Mahaiswa: ")

tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))

nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

print("\n========== HASIL ==========")
print("Nama Mahasiswa :", nama)
print("Nilai Tugas    :", tugas)
print("Nilai UTS      :", uts)
print("Nilai UAS      :", uas)
print("Nilai Akhir    :", nilai_akhir)
print("===========================")
