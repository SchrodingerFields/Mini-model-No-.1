from time import sleep

percobaan = 3
password_benar = ["pirkan", "rizal", "ardi", "ilyas", "pian"]
data_siswa = {
    "vaudi": {"fisika": 90, "kimia": 98, "biologi": 87, "pkn": 96, "ekonomi": 84, "agama": 93, "geografi": 84, "informatika": 86, "pkwu": 80, "sbk": 65, "sosiologi": 60},
    "ihsan": {"fisika": 70, "kimia": 68, "biologi": 67, "pkn": 96, "ekonomi": 84, "agama": 33, "geografi": 84, "informatika": 86, "pkwu": 90, "sbk": 75, "sosiologi": 80},
    "edo": {"fisika": 90, "kimia": 90, "biologi": 53, "pkn": 99, "ekonomi": 64, "agama": 42, "geografi": 86, "informatika": 95, "pkwu": 90, "sbk": 72, "sosiologi": 60}
}

# --- BAGIAN LOGIN ---
while percobaan > 0:
    print("==============================")
    print("Ketik 'exit' untuk keluar")
    password = input(f"Masukkan password, sisa percobaan {percobaan}: ").lower()
    
    if password == 'exit':
        print("Sampai jumpa kembali")
        exit()
        
    if password in password_benar:
        print("Password anda BENAR!\n")
        sleep(1)
        break
    else:
        percobaan -= 1
        print("Password salah!")

if percobaan == 0:
    print("Akses ditolak. Anda kehabisan percobaan.")
    exit()

# --- BAGIAN CEK NILAI ---
while True:
    print("\n" + "="*33)
    print("Selamat Datang di Hasil Nilai UH 1")
    print("Ketik 'exit' untuk keluar")
    print("="*33)
    
    nama = input("Masukkan nama siswa (vaudi/ihsan/edo): ").lower()
    
    if nama == 'exit':
        exit()
        
    if nama in data_siswa:
        print(f"Siswa terpilih: {nama}")
        pelajaran = input("Pilih mata pelajaran: ").lower()
        
        # Mengecek apakah pelajaran ada di data siswa tersebut
        if pelajaran in data_siswa[nama]:
            nilai = data_siswa[nama][pelajaran]
            print(f"Nilai {pelajaran} {nama} adalah: {nilai}")
            
            # Tambahan logika remedial
            if nilai < 75:
                print("Status: REMEDIAL")
            else:
                print("Status: TUNTAS")
        else:
            print("Mata pelajaran tidak ditemukan.")
    else:
        print("Nama siswa tidak terdaftar.")