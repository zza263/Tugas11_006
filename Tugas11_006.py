# Tugas Praktikum Week 11
# Program CLI untuk membersihkan dan menganalisis ulasan pengguna.

# Set kata sentimen sesuai ketentuan soal (variabel global).
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

# List sebagai tempat menyimpan ulasan yang sudah dibersihkan.
daftar_ulasan = []

# ========== Fitur 1: Input & Validasi Ulasan (Create + Validation) ==========
def bersihkan_ulasan(teks):
    """Membersihkan ulasan sesuai instruksi: strip, lower, dan replace."""
    teks = teks.strip()
    teks = teks.lower()
    teks = teks.replace("!", "")
    teks = teks.replace("?", "")
    teks = teks.replace(".", "")
    teks = teks.replace(",", "")
    return teks

def input_ulasan():
    """Meminta ulasan, membersihkan, memvalidasi, lalu menyimpannya."""
    print("\n=== INPUT DAN VALIDASI ULASAN ===")
    ulasan_mentah = input("Masukkan ulasan: ")
    ulasan_bersih = bersihkan_ulasan(ulasan_mentah)

    if ulasan_bersih == "":
        print("Error: Ulasan tidak boleh kosong. Data tidak disimpan.")
        return

    daftar_ulasan.append(ulasan_bersih)
    print("Ulasan berhasil dibersihkan dan disimpan.")
    print(f"Hasil cleaning: {ulasan_bersih}")

# ========== Fitur 2:  Analisis Sentimen Sederhana ==========
def analisis_sentimen():
    """Menghitung kata positif dan negatif pada setiap ulasan tersimpan."""
    print("\n=== ANALISIS SENTIMEN SEDERHANA ===")

    if not daftar_ulasan:
        print("Belum ada ulasan. Masukkan ulasan terlebih dahulu.")
        return

    for nomor, ulasan in enumerate(daftar_ulasan, start=1):
        daftar_kata = ulasan.split()
        skor_positif = 0
        skor_negatif = 0

        for kata in daftar_kata:
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1
                
        print(f"\nUlasan {nomor}: {ulasan}")
        print(f"Skor positif: {skor_positif}")
        print(f"Skor negatif: {skor_negatif}")

        if skor_positif > skor_negatif:
            print("Hasil: Ulasan cenderung POSITIF")
        elif skor_negatif > skor_positif:
            print("Hasil: Ulasan cenderung NEGATIF")
        else:
            # Soal tidak menentukan hasil ketika kedua skor sama.
            print("Hasil: Ulasan memiliki sentimen SEIMBANG")

# ========== Fitur 3: Kata Paling Sering Muncul (World Frequency) ==========
def kata_paling_sering():
    """Menghitung frekuensi kata dengan dictionary dan menampilkan Top 3."""
    print("\n=== TOP 3 KATA PALING SERING MUNCUL ===")

    if not daftar_ulasan:
        print("Belum ada ulasan untuk dianalisis.")
        return

    gabungan_ulasan = " ".join(daftar_ulasan)
    daftar_kata = gabungan_ulasan.split()
    frekuensi_kata = {}

    for kata in daftar_kata:
        if kata in frekuensi_kata:
            frekuensi_kata[kata] += 1
        else:
            frekuensi_kata[kata] = 1

    # Mengurutkan berdasarkan frekuensi terbesar.
    hasil_urut = sorted(
        frekuensi_kata.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("{:<5} {:<20} {:>10}".format("No.", "Kata", "Frekuensi"))
    print("-" * 37)
    for nomor, (kata, jumlah) in enumerate(hasil_urut[:3], start=1):
        print("{:<5} {:<20} {:>10}".format(nomor, kata, jumlah))

# ========== Fitur 4: Cek Keunikan Kata(Set) ==========
def cek_keunikan_kata():
    """Menampilkan jumlah seluruh kata dan jumlah kata unik menggunakan set."""
    print("\n=== CEK KEUNIKAN KATA ===")

    if not daftar_ulasan:
        print("Belum ada ulasan untuk dihitung.")
        return

    gabungan_ulasan = " ".join(daftar_ulasan)
    daftar_kata = gabungan_ulasan.split()
    kata_unik = set(daftar_kata)

    print(f"Total jumlah kata      : {len(daftar_kata)}")
    print(f"Total jumlah kata unik : {len(kata_unik)}")
    print("Daftar kata unik       : " + ", ".join(sorted(kata_unik)))

# ==================== Menu Utama =================
def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("\n============================================")
    print("   PROGRAM ANALISIS ULASAN PENGGUNA (NLP)")
    print("============================================")
    print("1. Input dan Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("============================================")

def main():
    """Menjalankan menu berulang sampai pengguna memilih keluar."""
    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("Error: Masukkan pilihan berupa angka 1 sampai 5.")
            continue

        if pilihan == 1:
            input_ulasan()
        elif pilihan == 2:
            analisis_sentimen()
        elif pilihan == 3:
            kata_paling_sering()
        elif pilihan == 4:
            cek_keunikan_kata()
        elif pilihan == 5:
            print("\nTerima kasih telah menggunakan Program Analisis Ulasan!")
            print("Program selesai. Sampai jumpa.")
            break
        else:
            print("Pilihan tidak tersedia. Silakan pilih angka 1 sampai 5.")

if __name__ == "__main__":
    main()
