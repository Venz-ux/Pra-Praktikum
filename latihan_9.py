# =====================================================
# Latihan Bagian 9 - Manipulasi dan Operasi List
# =====================================================

# ---------------- Soal 1 ----------------
print("=== Soal 1 ===")
kendaraan = ['motor', 'mobil', 'sepeda', 'bus']

# a. Tambahkan 'truk' di akhir list
kendaraan.append('truk')
print("a.", kendaraan)

# b. Sisipkan 'becak' pada index ke-1
kendaraan.insert(1, 'becak')
print("b.", kendaraan)

# c. Hapus data yang berada paling belakang
kendaraan.pop()
print("c.", kendaraan)

# d. Ubah elemen 'sepeda' menjadi 'skuter'
index_sepeda = kendaraan.index('sepeda')
kendaraan[index_sepeda] = 'skuter'
print("d.", kendaraan)

# e. Tampilkan jumlah total data
print("e. Jumlah data =", len(kendaraan))


# ---------------- Soal 2 ----------------
print("\n=== Soal 2 ===")
angka = [75, 80, 90, 75, 85, 100, 65]

# a. Indeks skor 100
print("a. Skor 100 berada di indeks", angka.index(100))

# b. Jumlah siswa dengan skor 75
print("b. Jumlah siswa skor 75 =", angka.count(75))

# c. Urutkan dari terkecil ke terbesar
angka.sort()
print("c.", angka)

# d. Balikkan urutan (terbesar ke terkecil)
angka.reverse()
print("d.", angka)


# ---------------- Soal 3 ----------------
print("\n=== Soal 3 ===")
menu_utama = ["Nasi Goreng", "Mie Ayam"]
menu_tambahan = ["Kerupuk", "Es Teh"]

menu_utama.extend(menu_tambahan)
print("Data gabungan =", menu_utama)


# ---------------- Soal 4 ----------------
print("\n=== Soal 4 ===")
data_barang = [["Buku", 5000], ["Pensil", 2000], ["Penggaris", 3000]]

# a. Harga "Pensil" (baris 1, kolom 1)
print("a. Harga Pensil =", data_barang[1][1])

# b. Perulangan untuk menampilkan semua data
print("b.")
for barang in data_barang:
    print(f"Nama: {barang[0]}, Harga: {barang[1]}")