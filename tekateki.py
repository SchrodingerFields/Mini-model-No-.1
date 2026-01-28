import random
import time
password_bener = ["vaudi", "bismo", "aji"]
percobaan = 3
sejarah = {
    "masa dimana manusia belum mengenal tulisan dikenal dengan masa": "praaksara",
    "masa dimana reptil raksasa masih hidup dikenal dengan masa": "mesozoikum",
    "ada berbagai macam teori asal usul nenekmoyang bangsa indonesia, menurut teori out of yunnan, nenekmoyang bangsa indonesia adalah bangsa": "austronesia",
    "ada berapa zaman batu yang ada dalam sejarah manusia": "4",
    "apa zaman batu paling pertama dalam sejarah manusia": "paleolitikum",
    "zaman yang ditandai dengan mencairnya es di seluruh dunia yang menyebabkan kenaikkan permukaan laut disebut zaman": "interglasial",
    "dataran dimana pulau australia dengan pulau papua menyatu disebut daratan": "sahul",
    "apa jenis manusia yang ada pada masa holosen": "homo sapiens",
    "uang, HAM, demokrasi dan lain lainnya dalam homo sapiens termasuk realitas": "fiksi", 
    "lukisan goa berupa gambar hewan, cap tangan dan manusia termasuk kebudayaan zaman batu": "tengah",
    "golongan yang terampil membuat alat logam pada zaman perundagian disebut": "undagi",
    "menhir, dolmen, waruga dan sarkofagus termasuk kebudayaan zaman": "megalitikum",
    "teori asal usul alam semesta dimana alam semesta berasal dari sebuah ledakan dahsyat dinamakan teori": "bigbang",
    "benua dimana dulunya semua daratan bersatu dinamakan benua": "pangea",
    "jenis manusia purba yang dapat berdiri tegak": "pithecanthropus erectus"
}
ekonomi = {
    "pedagang sayur membeli hasil panen, lalu menjualnya kembali. yang dilakukan pedagang termasuk kegiatan ekonomi": "produksi",
    "faktor produksi utama antara lain": "nature and labor",
    "negara yang pemerintahnya mengatur perekonomian negara secara mutlak dinamakan negara dengan sistem ekonomi": "terpusat",
    "sistem ekonomi dimana swasta dan pemerintah bekerja sama mengawasi perekonomian negaranya disebut negara dengan sistem ekonomi": "campuran",
    "peran perusahaan telekomunikasi dalam menyediakan paket data bagi masyarakat adalah sebagai produsen": "jasa",
    "lamro membeli mobil untuk tujuan transportasi. peran lamro sebagai pelaku ekonomi adalah sebagai": "konsumen barang",
    "indonesia sendiri menganut sistem ekonomi yang mendekati sistem ekonomi campuran, sistem ekonomi indonesia adalah sistem ekonomi": "pancasila",
    "seorang pengusaha bingung menggunakan modalnya untuk keperluan komersial atau membeli alat produksi. pilihan yang diambilnya menunjukkan faktor produksi": "kewirausahaan",
    "di pasar faktor produksi, rumah tangga perusahaan berperan sebagai": "penjual",
    "di pasar barang dan jasa, rumah tangga konsumen berperan sebagai": "pembeli",
    "tidak hanya sebagai pembeli, rumah tangga konsumen juga menawarkan tenaga kerja bagi perusahaan. peran rumah tangga disini adalah sebagai": "faktor produksi",
    "sistem ekonomi dimana pemerintah tidak ikut campur sama sekali dalam perekonomian negaranya disebut sistem ekonomi kapitalis. benar atau tidak?": "benar"
}
geografi = {
    "peta dengan skala 1 : 100 adalah peta yang sangat": "besar",
    "sebuah tanda di peta yang ditandai dengan garis dan titik disebut": "simbol",
    "proyeksi terbaik yang dapat digunakan untuk menggambar wilayah kutub adalah proyeksi": "azimutal",
    "berdasarkan sifat data, peta dibagi menjadi dua, yaitu peta...dan peta...": "statis dinamis",
    "sumber tenaga pasif yang panjang gelombangnya tidak tentu dapat mencapai permukaan bumi (jika ada halangan)": "matahari",
    "perilaku spesifik terhadap berbagai panjang gelombang disebut": "spektral",
    "resolusi yang menangkap ukuran objek di permukaan bumi dan dinyatakan dalam satuan meter dengan piksel adalah resolusi": "spasial",
    "dalam resolusi radiometrik, sensor yang memiliki resolusi 8-bit, berarti sensor dapat membedakan...tingkat kecerahan": "256",
    "tindakan mengorbankan resolusi yang lain untuk memaksimalkan salah satu jenis resolusi adalah pengertian dari...resolusi": "trade off",
    "Ani meneliti ukuran, tekstur dan bentuk sebuah kapal terbengkalai. maka, Ani sedang melakukan tahapan interpretasi bagian": "analisis",
    "model data yang mempresentasikan objek geografis menggunakan sistem koordinat sebagai titik, garis dan poligon adalah model data": "vektor",
    "jarak kota A ke kota B di peta adalah 5 cm, jarak sebenarnya adalah 50km, maka skalanya adalah": "1:1.000.000",
    "data citra adalah data yang diperoleh tidak langsung dari sensor satelit. data citra selalu dimuat dalam format": "raster",
    "data yang didapat dari survei lapangan adalah data yang disebut data": "teristris",
    "bidang proyeksi yang cocok untuk menggambarkan daerah diantara kutub dan khatulistiwa adalah bidang proyeksi": "kerucut"
}
sosiologi = {
    "Adi mengikuti gaya idol favoritnya, mulai dari cara berpakaian dan berbicara. faktor yang memengaruhi interaksi sosial yang terjadi pada adi adalah": "identifikasi",
    "seorang pemimpin tim memberikan dorongan melalui kata kata pada anggotanya. faktor yang memengaruhi interaksi sosial yang dilakukan pemimpin tim adalah": "motivasi",
    "Ida dan Ani bekerja sama untuk menjatuhkan lawan mereka dalam sebuah turnamen. bentuk interaksi sosial yang dilakukan adalah disosiatif, benar atau tidak?": "benar",
    "sebuah bangsa membawa budaya baru ke bangsa lain. kebudayaan mereka melebur namun tidak menghilangkan budaya aslinya. bentuk interaksi sosial yang terjadi adalah": "akulturasi",
    "Umi menggunakan bahan dari kertas sebagai kebiasaannya untuk mengurangi sampah plastik. jenis norma yang terjadi pada Umi adalah": "folkways",
    "Sam memanggil nama seorang kakek di depannya dengan sebutan peot, Sam telah melanggar norma kesusilaan. benar atau tidak": "tidak",
    "solidaritas yang terjadi di dalam sebuah pabrik yang sudah mengenal pembagian kerja adalah solidaritas": "organik",
    "dalam sebuah lingkungan kerja, tercipta hubungan batin diantara rekan kerja akibat kebersamaan yang bekerlanjutan. contoh ini termasuk patembayan atau paguyuban?": "patembayan",
    "saya adalah bagian klub Mia, tetapi saya menjadikan klub Gita sebagai acuan klub idaman saya. maka saya bagi klub Mia adalah": "membership group",
    "anak anak sman 11 berkumpul di belakang sekolah untuk bersosioalisasi dan membentuk sebuah kelompok yang tercipta karena sering bertemu dan tanpa struktur yang jelas, kelompok ini disebut kelompok": "informal",
    "Edo secara sukarela bergabung ke sebuah tim yang bertugas untuk membersihkan jalan dari sampah. maka jenis kelompok yang Edo ikuti secara sukarela adalah kelompok": "volunter",
}
while percobaan > 0:
    try:
        password = input(f"Tolong masukkan password untuk masuk (sisa percobaan kamu adalah {percobaan}) : ")
        if password in password_bener:
            print("Selamat datang di teka teki materi sejarah praaksara buatan vaudi, have fun!")
            time.sleep(3)
            break
        else:
            percobaan -= 1
            print("password yang kamu masukkan salah")
        if percobaan == 0:
            print("kamu sudah kehabisan kesempatan, silahkan coba lain waktu")
            exit()
    except Exception as e:
        print(f"kamu salah di bagian {e}")
while percobaan > 0:
    try:
        pertanyaan_sejarah = random.choice(list(sejarah.keys()))
        jawaban_sejarah = sejarah[pertanyaan_sejarah]
        pertanyaan_ekonomi = random.choice(list(ekonomi.keys()))
        jawaban_ekonomi = ekonomi[pertanyaan_ekonomi]
        pertanyaan_geografi = random.choice(list(geografi.keys()))
        jawaban_geografi = geografi[pertanyaan_geografi]
        pertanyaan_sosiologi = random.choice(list(sosiologi.keys()))
        jawaban_sosiologi = sosiologi[pertanyaan_sosiologi]
        print("\n====================================")
        print("selamat datang di tekateki materi sekolah buatan vaudi!!")
        print("silahkan pilih materi yang kamu inginkan : ")
        print("a. sejarah")
        print("b. ekonomi")
        print("c. geografi")
        print("d. sosiologi")
        print("k. keluar")
        print("\n====================================")
        pilihan = input("masukkan opsi 'a', 'b' atau yang lainnya yang kamu inginkan : ").lower()
        time.sleep(3)
        if pilihan == 'a':
            print("kamu telah memilih sejarah, selamat mengerjakan!!")
            print(pertanyaan_sejarah)
            jawab = input("masukkan jawaban kamu disini : ").lower()
            time.sleep(3)
            if jawab == jawaban_sejarah:
                print("nice, jawaban kamu benar")
            else:
                print("jawaban kamu salah totalllll")
                print(f"jawaban yang benar adalah {jawaban_sejarah}")
        elif pilihan == 'b':
            print("kamu telah memilih ekonomi, selamat mengerjakan!!")
            print(pertanyaan_ekonomi)
            jawab = input("masukkan jawaban kamu disini : ").lower()
            time.sleep(3)
            if jawab == jawaban_ekonomi:
                print("nice, jawaban kamu benar")
            else:
                print("jawaban kamu salah toalllll")
                print(f"jawaban yang benar adalah : {jawaban_ekonomi}")
        elif pilihan == 'c':
            print("kamu telah memilih geografi, selamat mengerjakan!!")
            print(pertanyaan_geografi)
            jawab = input("masukkan jawaban kamu disini : ").lower()
            time.sleep(3)
            if jawab == jawaban_geografi:
                print("nice, jawaban kamu benar")
            else:
                print("jawaban kamu salah totalllll")
                print(f"jawaban yang benar adalah {jawaban_geografi}")
        elif pilihan == 'd':
            print("kamu telah memilih sosiologi, selamat mengerjakan!!")
            print(pertanyaan_sosiologi)
            jawab = input("masukkan jawaban kamu disini : ").lower()
            time.sleep(3)
            if jawab == jawaban_sosiologi:
                print("nice, jawaban kamu benar")
            else:
                print("jawaban kamu salah totalllll")
                print(f"jawaban yang benar adalah : {jawaban_sosiologi}")
        elif pilihan == 'k':
            print("terimakasih telah mencoba teka teki buatan vaudi, sampai ketemu nanti!!")
            break
    except Exception as a:
        print(f"tolon masukkan input yang benar, kamu salah pada {a}")
    except ValueError as b:
        print(f"tolong masukkan input yang benar, kamu salah pada {b}")
    