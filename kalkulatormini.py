from math import pi
import time
password_benar = ["fathan", "raja", "haikal"]
percobaan = 3
while percobaan > 0:
    try:
        password = input(f"masukkan password untuk masuk (sisa percobaan {percobaan}) : ").lower()
        if password in password_benar:
            print("Passwordnya benar. Selamat datang mencoba!")
            time.sleep(2)
            break
        else:
            percobaan -= 1
            print("Password salah. Tolong masukkan password yang benar")
    except Exception as e:
        print(f"Terjadi kesalahan saat input: {e}. Tolong masukkan input yang benar")
if percobaan == 0:
            print("kamu telah kehabisan kesempatan")
            exit()
while True:
    try:
        print("\n=============================================")
        print("Selamat datang di Kalkulator Mini buatan Vaudi")
        print("kamu punya beberapa pilihan operasi matematika, silahkan pilih : ")
        print("a. Penjumlahan")
        print("b. Pengurangan")
        print("c. Perkalian") 
        print("d. Pembagian")
        print("e. bangun datar")
        print("f. bangun ruang")
        print("g. aritmatika")
        print("h. deret geometri")
        print("k. keluar")
        print("=============================================")
        pilihan = input("Ketik opsi a, b, c, d atau yang lainnya yang kamu ingin jalankan : ").lower() 
        time.sleep(3)

        if pilihan == 'a':
            print("Kamu baru saja memilih penjumlahan")
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            hasil = angka1 + angka2
            print(f"Hasil Penjumlahan dari bilangan yang kamu berikan, yaitu {angka1} dengan {angka2} adalah : {hasil}")

        elif pilihan == 'b':
            print("Kamu baru saja memilih pengurangan")
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            hasil = angka1 - angka2
            print(f"Hasil penjumlahan dari bilangan yang kamu berikan, yaitu {angka1} dengan {angka2} adalah : {hasil}")

        elif pilihan == 'c':
            print("Kamu baru saja memilih perkalian")
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua:"))
            hasil = angka1 * angka2
            print(f"Hasil perkalian dari bilangan yang kamu berikan, yaitu {angka1} dengan {angka2} adalah : {hasil}")

        elif pilihan == 'd':
            print("Kamu baru saja memilih pembagian")
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua:"))
            hasil = angka1 / angka2
            print(f"Hasil pembagian dari bilangan yang kamu berikan, yaitu {angka1} dengan {angka2} adalah : {hasil}")

        elif pilihan == 'e':
            print("Kamu telah memilih bangun datar, silahkan pilih bangun datar mana yang kamu mau coba : ")
            print("a. segitiga")
            print("b. persegi")
            print("c. persegi panjang")
            print("d. belah ketupat")
            print("e. lingkaran")
            print("g. keluar")
            pilihan1 = input("ketik opsi yang kamu inginkan : ").lower()

            if pilihan1 == 'a':
                print("kamu telah memilih segitiga, silahkan masukkan tinggi dan alasnya : ")
                tinggi = float(input("masukkan tinggi yang kamu mau : "))
                alas = float(input("masukkan alas yang kamu mau : "))
                segitiga = tinggi * alas * 0.5
                print(f"Luas segitiga dari tinggi yang kamu berikan, yaitu {tinggi} dengan {alas} adalah : {segitiga}")

            elif pilihan1 == 'b':
                print("kamu telah memilih persegi, silahkan masukkan sisi persegi : ")
                sisi = float(input("masukkan sisi persegi yang kamu mau : "))
                luas_persegi = sisi * sisi
                print(f"luas persegi dari sisi yang kamu berikan, yaitu {sisi} adalah : {luas_persegi}")

            elif pilihan1 == 'c':
                print("kamu telah memilih persegi panjang, silahkan masukkan panjang dan lebarnya : ") 
                panjang = float(input("masukkan panjang persegi panjang : "))
                lebar = float(input("masukkan lebar persegi panjang : "))
                luas_persegi_panjang = panjang * lebar
                print(f"luas persegi panjang dari panjang dan lebar yang kamu berikan, yaitu {panjang} dengan {lebar} adalah {luas_persegi_panjang}")

            elif pilihan1 == 'd':
                print("kamu telah memilih belah ketupat, silahkan masukkan diagonalnya : ")
                diagonal1 = float(input("masukkan diagonal pertama yang kamu mau : "))
                diagonal2 = float(input("masukkan diagonal kedua yang kamu mau : "))
                luas_belah_ketupat = diagonal1 * diagonal2 / 2
                print(f"Luas belah ketupat dari diagonal yang anda berikan, yaitu {diagonal1} dengan {diagonal2} adalah : {luas_belah_ketupat}")

            elif pilihan1 == 'e':
                print("kamu telah memilih lingkaran, silahkan masukkan jari jari : ")
                jari_jari = float(input("masukkan jari jari linkgaran : "))
                luas = r**2 * pi
                print(f"luas lingkaran dengan jari jari {jari_jari} adalah : {luas}")

            elif pilihan1 == 'g':
                print("sepertinya anda kepencet bangun datar hehe")
                breakpoint

        elif pilihan == 'f':
            print("kamu telah memilih bangun ruang, silahkan pilih bangun ruang mana yang kamu mau coba")
            print("a. kubus")
            print("b. balok")
            print("c. limas segitiga")
            print("g. keluar")
            pilihan1 = input("ketik opsi yang kamu inginkan : ").lower()
            if pilihan1 == 'a':
                print("kamu telah memilih kubus, silahkan masukkan rusuknya : ")
                rusuk = float(input("masukkan rusuknya : "))
                volume_kubus = rusuk * rusuk * rusuk
                print(f"volume kubus dari rusuk yang kamu berikan, yaitu {rusuk} adalah : {volume_kubus}")
            elif pilihan1 == 'b':
                print("kamu telah memilih balok, masukkan lebar, panjang dan tinggi :")
                tinggi = float(input("masukkan tinggi balok : "))
                lebar = float(input("masukkan lebar balok : "))
                panjang = float(input("masukkan panjang balok : "))
                volume_balok = tinggi * lebar * panjang
                print(f"volume balok dari tinggi, lebar, dan panjang, yaitu {tinggi}, {lebar} dan {panjang} adalah : {volume_balok} ")
            elif pilihan1 == 'c':
                print("kamu telah memilih limas, masukkan tinggi, panjang alas dan lebar alas : ")
                panjang_alas = float(input("masukkan panjang alas limas : "))
                lebar_alas = float(input("masukkan lebar alas limas : "))
                tinggi = float(input("masukkan tinggi limas : "))
                volume_limas = (panjang_alas * lebar_alas * tinggi) / 3
                print(f"volume limas dari panjang, dan lebar alas serta tinggi, yaitu {panjang_alas}, {lebar_alas}, dan {tinggi} adalah : {volume_limas}")
            elif pilihan == 'g':
                print("sepertinya kamu kepencet bangun ruang deh hehe")
                breakpoint

        elif pilihan == 'g':
            print("kamu telah memilih aritmatika, masukkan bilangan yang dibutuhkan")
            a = int(input("masukkan angka pertama : "))
            b = int(input("masukkan beda pada deret : "))
            n = int(input("masukkan suku yang ingin dicari : "))
            suku_saat_ini = a + ((n - 1) * b)
            print(f"deret aritmatikanya adalah : {suku_saat_ini}")

        elif pilihan == 'h':
            print("kamu telah memilih deret geometri, sekarang pilih opsi dibawah ini")
            print("a. Deret Geometri")
            print("b. Deret Geometri tak hingga")
            print("g. keluar")
            pilihan1 = input("ketik opsi yang kamu inginkan : ").lower()

            if pilihan1 == 'a':
                print("kamu telah memilih Deret geometri, masukkan bilangan yang dibutuhkan")
                a = float(input("masukkan angka pertama : "))
                r = float(input("masukkan rasio dari deret : "))
                n = float(input("masukkan suku yang mau dicari : "))
                if r < 1:
                    jawaban1 = float(a * (1 - r**n) / (1 - r))
                    print(f"jawaban deret geometri dari {a} dengan rasio {r} dan suku n {n} adalah : {jawaban1}")
                elif r > 1:
                    jawaban2 = float(a * (r**n - 1) / (r - 1))
                    print(f"jawaban deret geometri dari {a} dengan rasio {r} dan suku n {n} adalah : {jawaban2}")
            if pilihan == 'b':
                print("kamu telah memilih deret geometri tak hingga, masukkan bilangan yang dibutuhkan")
                a = float(input("masukkan angka pertama : "))

        elif pilihan == 'k':
            print("Terima kasih sudah mencoba kalkulator mini buatan vaudi")
            print("Tunggu update selanjutnya ya, yaitu update geometri dan aritmatika")
            print("sampai jumpa di lain waktu!")
            break 
        else:
            print("Pilihan tidak valid. Silahkan pilih 'a', 'b', atau 'c'.")
    except ValueError as b:
        print(f"terdapat error di : {b}, pastikan kamu memasukkan angka")
    except ZeroDivisionError as c:
        print(f"terdapat error di : {c}, pastikan kamu tidak membagi angka dengan nol")
    except OverflowError:
        print("Tolong jangan buat angka terlalu banyak dan tidak terbatas")