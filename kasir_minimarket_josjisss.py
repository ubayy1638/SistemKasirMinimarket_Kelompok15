import datetime

NAMA_TOKO = "MINIMARKET JOSJIS"
PASSWORD_ADMIN = "admin123"
BATAS_STOK_MENIPIS = 5
MIN_BELANJA_DISKON = 100000
PERSEN_DISKON = 5
LEBAR = 80

KATEGORI = {
    "Makanan": "A",
    "Minuman": "B",
    "Kebutuhan Rumah Tangga": "C",
}

barang = {
    "A001": {"nama": "Indomie Goreng", "kategori": "Makanan", "harga": 3500, "stok": 50},
    "A002": {"nama": "Indomie Soto", "kategori": "Makanan", "harga": 3500, "stok": 40},
    "A003": {"nama": "Roti Tawar", "kategori": "Makanan", "harga": 15000, "stok": 10},
    "A004": {"nama": "Biskuit Roma Kelapa", "kategori": "Makanan", "harga": 9000, "stok": 25},
    "A005": {"nama": "Chitato Sapi Panggang", "kategori": "Makanan", "harga": 12000, "stok": 20},
    "A006": {"nama": "Beras 5kg", "kategori": "Makanan", "harga": 68000, "stok": 15},
    "A007": {"nama": "Telur Ayam 1kg", "kategori": "Makanan", "harga": 28000, "stok": 20},
    "A008": {"nama": "Minyak Goreng 1L", "kategori": "Makanan", "harga": 18000, "stok": 20},
    "A009": {"nama": "Gula Pasir 1kg", "kategori": "Makanan", "harga": 17000, "stok": 25},

    "B001": {"nama": "Aqua 600ml", "kategori": "Minuman", "harga": 4000, "stok": 30},
    "B002": {"nama": "Le Minerale 1,5L", "kategori": "Minuman", "harga": 6500, "stok": 20},
    "B003": {"nama": "Teh Botol Sosro", "kategori": "Minuman", "harga": 5000, "stok": 30},
    "B004": {"nama": "Coca-Cola 390ml", "kategori": "Minuman", "harga": 6000, "stok": 24},
    "B005": {"nama": "Pocari Sweat 500ml", "kategori": "Minuman", "harga": 8500, "stok": 18},
    "B006": {"nama": "Susu UHT Ultra 1L", "kategori": "Minuman", "harga": 19000, "stok": 15},
    "B007": {"nama": "Kopi Kapal Api Sachet", "kategori": "Minuman", "harga": 2000, "stok": 60},

    "C001": {"nama": "Sabun Cuci Piring", "kategori": "Kebutuhan Rumah Tangga", "harga": 14000, "stok": 20},
    "C002": {"nama": "Deterjen Rinso 800g", "kategori": "Kebutuhan Rumah Tangga", "harga": 22000, "stok": 15},
    "C003": {"nama": "Pembersih Lantai", "kategori": "Kebutuhan Rumah Tangga", "harga": 15000, "stok": 12},
    "C004": {"nama": "Pewangi Molto 800ml", "kategori": "Kebutuhan Rumah Tangga", "harga": 17000, "stok": 14},
    "C005": {"nama": "Tisu Paseo 250s", "kategori": "Kebutuhan Rumah Tangga", "harga": 11000, "stok": 20},
    "C006": {"nama": "Kantong Sampah", "kategori": "Kebutuhan Rumah Tangga", "harga": 8000, "stok": 25},
    "C007": {"nama": "Sabun Mandi Lifebuoy", "kategori": "Kebutuhan Rumah Tangga", "harga": 5000, "stok": 40},
    "C008": {"nama": "Pasta Gigi Pepsodent", "kategori": "Kebutuhan Rumah Tangga", "harga": 12500, "stok": 20},
    "C009": {"nama": "Baterai ABC AA (2pcs)", "kategori": "Kebutuhan Rumah Tangga", "harga": 8000, "stok": 30},
    "C010": {"nama": "Lampu LED 9W", "kategori": "Kebutuhan Rumah Tangga", "harga": 25000, "stok": 10},
}

riwayat = []


# ================= FUNGSI BANTU =================

def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def judul(teks):
    print("\n" + "=" * LEBAR)
    print(teks.center(LEBAR))
    print("=" * LEBAR)


def tekan_enter():
    input("\nTekan Enter untuk lanjut...")


def input_angka(pesan, minimal=0, maksimal=None):
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("Input harus berupa angka!")
            continue
        if angka < minimal:
            print(f"Angka tidak boleh kurang dari {minimal}!")
            continue
        if maksimal is not None and angka > maksimal:
            print(f"Angka tidak boleh lebih dari {maksimal}!")
            continue
        return angka


def input_angka_kosong(pesan, nilai_lama):
    while True:
        teks = input(pesan)
        if teks == "":
            return nilai_lama
        if teks.isdigit():
            return int(teks)
        print("Input harus berupa angka (atau kosongkan kalau tidak diubah)!")


def tanya_yakin(pesan):
    return input(pesan + " (y/n): ").lower() == "y"


def buat_kode(huruf):
    nomor_terakhir = 0
    for kode in barang:
        if kode.startswith(huruf):
            nomor_terakhir = max(nomor_terakhir, int(kode[1:]))
    return f"{huruf}{nomor_terakhir + 1:03d}"


def pilih_kategori():
    nama_kategori = list(KATEGORI)
    for no, nama in enumerate(nama_kategori, 1):
        print(f"  {no}. {nama} (kode {KATEGORI[nama]})")
    pilih = input_angka("Pilih kategori: ", 1, len(nama_kategori))
    return nama_kategori[pilih - 1]


def status_stok(stok):
    if stok == 0:
        return "HABIS"
    if stok <= BATAS_STOK_MENIPIS:
        return "menipis"
    return ""


def tampil_tabel(daftar_kode):
    if not daftar_kode:
        print("Barang tidak ditemukan.")
        return
    print(f"{'No':<4}{'Kode':<6}{'Nama Barang':<22}{'Kategori':<23}"
          f"{'Harga':>11}{'Stok':>5}  Ket")
    print("-" * LEBAR)
    for no, kode in enumerate(daftar_kode, 1):
        b = barang[kode]
        print(f"{no:<4}{kode:<6}{b['nama'][:21]:<22}{b['kategori'][:22]:<23}"
              f"{rupiah(b['harga']):>11}{b['stok']:>5}  {status_stok(b['stok'])}")
    print("-" * LEBAR)


# ================= MENU ADMIN: KELOLA BARANG =================

def tambah_barang():
    judul("TAMBAH BARANG")
    print("Pilih kategori barang:")
    kategori = pilih_kategori()
    kode = buat_kode(KATEGORI[kategori])
    print(f"\nKategori    : {kategori}")
    print(f"Kode barang : {kode} (dibuat otomatis)")
    nama = input("Nama barang : ").strip()
    if nama == "":
        print("Nama barang tidak boleh kosong!")
        return
    harga = input_angka("Harga       : ", 1)
    stok = input_angka("Stok        : ")
    barang[kode] = {"nama": nama, "kategori": kategori, "harga": harga, "stok": stok}
    print(f"\n{nama} berhasil ditambahkan dengan kode {kode}.")


def lihat_barang():
    judul("DAFTAR BARANG")
    if not barang:
        print("Belum ada barang.")
        return
    tampil_tabel(sorted(barang))


def lihat_per_kategori():
    judul("LIHAT PER KATEGORI")
    kategori = pilih_kategori()
    hasil = sorted(kode for kode, b in barang.items() if b["kategori"] == kategori)
    print()
    if not hasil:
        print("Belum ada barang di kategori ini.")
        return
    tampil_tabel(hasil)


def cari_barang():
    judul("CARI BARANG")
    kata = input("Ketik nama atau kode barang: ").strip().lower()
    hasil = [kode for kode, b in barang.items()
             if kata in b["nama"].lower() or kata in kode.lower()]
    print()
    tampil_tabel(hasil)


def ubah_barang():
    judul("UBAH BARANG")
    tampil_tabel(sorted(barang))
    kode = input("Kode barang yang diubah: ").strip().upper()
    if kode not in barang:
        print("Barang tidak ditemukan!")
        return
    b = barang[kode]
    print(f"\nData sekarang: {b['nama']} | {rupiah(b['harga'])} | stok {b['stok']}")
    print("(Tekan Enter kalau bagian itu tidak ingin diubah)")
    b["nama"] = input("Nama baru  : ") or b["nama"]
    b["harga"] = input_angka_kosong("Harga baru : ", b["harga"])
    b["stok"] = input_angka_kosong("Stok baru  : ", b["stok"])
    print("\nBarang berhasil diubah.")


def hapus_barang():
    judul("HAPUS BARANG")
    tampil_tabel(sorted(barang))
    kode = input("Kode barang yang dihapus: ").strip().upper()
    if kode not in barang:
        print("Barang tidak ditemukan!")
        return
    if not tanya_yakin(f"Yakin hapus {barang[kode]['nama']}?"):
        print("Penghapusan dibatalkan.")
        return
    del barang[kode]
    print("Barang berhasil dihapus.")


def tambah_stok():
    judul("TAMBAH STOK")
    tampil_tabel(sorted(barang))
    kode = input("Kode barang: ").strip().upper()
    if kode not in barang:
        print("Barang tidak ditemukan!")
        return
    b = barang[kode]
    print(f"{b['nama']} stok sekarang: {b['stok']}")
    tambahan = input_angka("Jumlah barang masuk: ", 1)
    b["stok"] += tambahan
    print(f"Stok {b['nama']} sekarang menjadi {b['stok']}.")


def cek_stok_menipis():
    judul("STOK MENIPIS / HABIS")
    hasil = [kode for kode, b in barang.items() if b["stok"] <= BATAS_STOK_MENIPIS]
    if not hasil:
        print("Semua stok aman.")
        return
    tampil_tabel(hasil)


def laporan_penjualan():
    judul("LAPORAN PENJUALAN")
    if not riwayat:
        print("Belum ada transaksi.")
        return

    pendapatan = 0
    total_diskon = 0
    terjual = {}
    for t in riwayat:
        pendapatan += t["total"]
        total_diskon += t["diskon"]
        for item in t["item"]:
            terjual[item["nama"]] = terjual.get(item["nama"], 0) + item["jumlah"]

    print(f"{'Jumlah transaksi':<20}: {len(riwayat)}")
    print(f"{'Total pendapatan':<20}: {rupiah(pendapatan)}")
    print(f"{'Rata-rata per struk':<20}: {rupiah(pendapatan // len(riwayat))}")
    print(f"{'Total diskon':<20}: {rupiah(total_diskon)}")

    urut = sorted(terjual.items(), key=lambda x: x[1], reverse=True)
    print("\nBarang terlaris:")
    for no, (nama, jumlah) in enumerate(urut[:3], 1):
        print(f"  {no}. {nama} ({jumlah} terjual)")


# ================= MENU KASIR: TRANSAKSI =================

def tampil_keranjang(keranjang):
    if not keranjang:
        print("Keranjang masih kosong.")
        return 0
    print("\nISI KERANJANG")
    print("-" * LEBAR)
    total = 0
    for no, (kode, jumlah) in enumerate(keranjang.items(), 1):
        b = barang[kode]
        subtotal = b["harga"] * jumlah
        total += subtotal
        print(f"{no:<4}{b['nama'][:24]:<26}{jumlah:>3} x {rupiah(b['harga']):>10}"
              f"{rupiah(subtotal):>{LEBAR - 46}}")
    print("-" * LEBAR)
    print(f"{'Total sementara':<{LEBAR - 20}}{rupiah(total):>20}")
    return total


def cetak_struk(data):
    lebar = 40
    print("\n" + "=" * lebar)
    print(NAMA_TOKO.center(lebar))
    print("STRUK PEMBELIAN".center(lebar))
    print("=" * lebar)
    print(f"No. Transaksi : {data['no']}")
    print(f"Tanggal       : {data['waktu']}")
    print(f"Kasir         : {data['kasir']}")
    print("-" * lebar)
    for item in data["item"]:
        print(item["nama"])
        rincian = f"  {item['jumlah']} x {rupiah(item['harga'])}"
        print(f"{rincian:<24}{rupiah(item['subtotal']):>16}")
    print("-" * lebar)
    print(f"{'Subtotal':<20}{rupiah(data['subtotal']):>20}")
    if data["diskon"] > 0:
        print(f"{'Diskon':<20}{'-' + rupiah(data['diskon']):>20}")
    print(f"{'TOTAL':<20}{rupiah(data['total']):>20}")
    print(f"{'Bayar':<20}{rupiah(data['bayar']):>20}")
    print(f"{'Kembalian':<20}{rupiah(data['kembalian']):>20}")
    print("=" * lebar)
    print("Terima kasih sudah berbelanja".center(lebar))
    print(f"di {NAMA_TOKO}".center(lebar))
    print("=" * lebar)


def transaksi(nama_kasir):
    judul("TRANSAKSI BARU")
    tampil_tabel(sorted(barang))
    print("CARA PAKAI:")
    print("  - Ketik KODE barang, lalu isi jumlahnya")
    print("  - Ketik 0 kalau semua barang sudah dimasukkan (lanjut bayar)")
    print("  - Ketik H untuk mengeluarkan barang dari keranjang")
    print("  - Ketik X untuk membatalkan transaksi")

    keranjang = {}

    while True:
        kode = input("\nKode barang: ").strip().upper()

        if kode == "0":
            break

        if kode == "X":
            print("Transaksi dibatalkan.")
            return

        if kode == "H":
            if not keranjang:
                print("Keranjang masih kosong.")
                continue
            tampil_keranjang(keranjang)
            kode_hapus = input("Kode barang yang dikeluarkan: ").strip().upper()
            if kode_hapus in keranjang:
                del keranjang[kode_hapus]
                print("Barang dikeluarkan dari keranjang.")
                tampil_keranjang(keranjang)
            else:
                print("Barang itu tidak ada di keranjang.")
            continue

        if kode not in barang:
            print("Kode barang tidak ditemukan!")
            continue

        b = barang[kode]
        sudah_dibeli = keranjang.get(kode, 0)
        sisa = b["stok"] - sudah_dibeli
        if sisa == 0:
            print(f"Stok {b['nama']} habis!")
            continue

        print(f"Barang : {b['nama']} ({rupiah(b['harga'])}), sisa stok {sisa}")
        jumlah = input_angka("Jumlah : ", 1)
        if jumlah > sisa:
            print(f"Stok tidak cukup! Maksimal {sisa}.")
            continue

        keranjang[kode] = sudah_dibeli + jumlah
        tampil_keranjang(keranjang)

    if not keranjang:
        print("Keranjang kosong, transaksi dibatalkan.")
        return

    judul("PEMBAYARAN")
    subtotal = tampil_keranjang(keranjang)

    diskon = 0
    if subtotal >= MIN_BELANJA_DISKON:
        diskon = subtotal * PERSEN_DISKON // 100
        print(f"\nSelamat, dapat diskon {PERSEN_DISKON}% = {rupiah(diskon)}")
    total = subtotal - diskon
    print(f"\nTOTAL YANG HARUS DIBAYAR: {rupiah(total)}")

    bayar = input_angka("Uang bayar : ")
    while bayar < total:
        print(f"Uang kurang {rupiah(total - bayar)}!")
        bayar = input_angka("Uang bayar : ")
    kembalian = bayar - total

    daftar_item = []
    for kode, jumlah in keranjang.items():
        b = barang[kode]
        b["stok"] -= jumlah
        daftar_item.append({"nama": b["nama"], "harga": b["harga"],
                            "jumlah": jumlah, "subtotal": b["harga"] * jumlah})

    catatan = {
        "no": len(riwayat) + 1,
        "waktu": datetime.datetime.now().strftime("%d-%m-%Y %H:%M"),
        "kasir": nama_kasir,
        "item": daftar_item,
        "subtotal": subtotal,
        "diskon": diskon,
        "total": total,
        "bayar": bayar,
        "kembalian": kembalian,
    }
    riwayat.append(catatan)

    cetak_struk(catatan)

    for kode in keranjang:
        sisa_stok = barang[kode]["stok"]
        if sisa_stok <= BATAS_STOK_MENIPIS:
            print(f"Info: stok {barang[kode]['nama']} tinggal {sisa_stok}, mohon lapor admin.")
    tekan_enter()


def lihat_riwayat():
    judul("RIWAYAT TRANSAKSI")
    if not riwayat:
        print("Belum ada transaksi.")
        return
    print(f"{'No':<5}{'Tanggal':<18}{'Kasir':<16}{'Total':>{LEBAR - 39}}")
    print("-" * LEBAR)
    for t in riwayat:
        print(f"{t['no']:<5}{t['waktu']:<18}{t['kasir'][:15]:<16}{rupiah(t['total']):>{LEBAR - 39}}")
    print("-" * LEBAR)

    pilih = input("\nKetik nomor transaksi untuk cetak ulang struk (Enter = kembali): ")
    if pilih == "":
        return
    if pilih.isdigit() and 1 <= int(pilih) <= len(riwayat):
        cetak_struk(riwayat[int(pilih) - 1])
        tekan_enter()
    else:
        print("Nomor transaksi tidak ada.")


# ================= MENU PER ROLE =================

def menu_admin():
    while True:
        judul(f"{NAMA_TOKO} - MENU ADMIN")
        print("  1. Tambah barang")
        print("  2. Lihat barang")
        print("  3. Lihat per kategori")
        print("  4. Cari barang")
        print("  5. Ubah barang")
        print("  6. Hapus barang")
        print("  7. Tambah stok")
        print("  8. Cek stok menipis")
        print("  9. Laporan penjualan")
        print("  0. Keluar (kembali ke pilih peran)")
        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            lihat_per_kategori()
        elif pilihan == "4":
            cari_barang()
        elif pilihan == "5":
            ubah_barang()
        elif pilihan == "6":
            hapus_barang()
        elif pilihan == "7":
            tambah_stok()
        elif pilihan == "8":
            cek_stok_menipis()
        elif pilihan == "9":
            laporan_penjualan()
        elif pilihan == "0":
            print("Keluar dari menu admin.")
            return
        else:
            print("Menu tidak valid!")
            continue
        tekan_enter()


def menu_kasir(nama_kasir):
    judul(f"SELAMAT BEKERJA, {nama_kasir.upper()}")
    print("Barang yang dijual di minimarket:\n")
    tampil_tabel(sorted(barang))

    while True:
        judul(f"{NAMA_TOKO} - MENU KASIR")
        print("  1. Transaksi kasir")
        print("  2. Riwayat transaksi")
        print("  3. Keluar (kembali ke pilih peran)")
        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            transaksi(nama_kasir)
        elif pilihan == "2":
            lihat_riwayat()
            tekan_enter()
        elif pilihan == "3":
            print("Keluar dari menu kasir.")
            return
        else:
            print("Menu tidak valid!")


# ================= PROGRAM UTAMA =================

def login_admin():
    for percobaan in range(3):
        password = input("Password admin: ")
        if password == PASSWORD_ADMIN:
            return True
        print(f"Password salah! Sisa percobaan: {2 - percobaan}")
    return False


def main():
    while True:
        judul(f"SELAMAT DATANG DI {NAMA_TOKO}")
        print("Silakan pilih peran Anda:")
        print("  1. Admin")
        print("  2. Kasir")
        print("  0. Tutup program")
        peran = input("\nPilih peran: ").strip()

        if peran == "1":
            if login_admin():
                menu_admin()
            else:
                print("Gagal masuk sebagai admin.")
        elif peran == "2":
            nama = input("Nama kasir: ").strip() or "Kasir"
            menu_kasir(nama)
        elif peran == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid!")


main()
