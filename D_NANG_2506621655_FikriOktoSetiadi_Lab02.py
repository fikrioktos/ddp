print("===== Burhan Agritech =====")
print()
n = int(input("Berapa banyak kanal yang ingin dihitung? " ))
for i in range(1, n+1):
    print()
    print(f"--- Input Kanal ke-{i} ---")
    atas = float(input("Masukkan Lebar Atas Kanal (m): "))
    bawah = float(input("Masukkan Lebar Bawah Kanal (m): "))
    tinggi = float(input("Masukkan Kedalaman Air (m): "))
    kunci = int(input("Masukkan Kunci Enkripsi: "))
    tipe = input("Pilih tipe enkripsi (binary/octal): ")
    hasil = float((atas+bawah)*tinggi/2)
    print()
    print("--- Hasil Perhitungan ---")
    print(f"Luas penampang kanal tersebut adalah {hasil} m2.")
    if tipe == "binary":
        kode = bin(round(hasil+kunci))
    elif tipe == "octal":
        kode = oct(round(hasil+kunci))
    print()
    print(f"=== Kode Kontrol Aliran ke-{i} : DDP-{kode} ===")
print("=== Program Selesai ===")
 