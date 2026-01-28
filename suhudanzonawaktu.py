import time
import pytz
from datetime import datetime
password_benar = ["vaudi", "william", "miko"]
kesempatan = 3
while True:
    try:
        password = input(f"masukkan password sebelum masuk, kamu punya {kesempatan} kesempatan : ").lower()
        if password in password_benar:
            print("kamu telah memasukkan password dengan benar, selamat mencoba")
            time.sleep(3)
            break       
        else:
            kesempatan -= 1
            print(f"kamu memasukkan password yang salah, coba lagi")
    except ValueError as a:
        print(f"tolong masukkan input yang benar, kamu salah di {a}")
    except TypeError as b:
        print(f"kamu telah memasukkan input yang salah di {b}")
if kesempatan == 0:
    print("kamu telah kehabisan kesempatan")
    exit()
konversi_suhu = {
    "1": ("C_ke_F", lambda c: c * 9/5 + 32),
    "2": ("C_ke_R", lambda c: c * 4/5),
    "3": ("C_ke_K", lambda c: c + 273.15),
    "4": ("F_ke_C", lambda f: (f - 32) * 5/9),
    "5": ("F_ke_R", lambda f: (f - 32) * 4/9),
    "6": ("F_ke_K", lambda f: (f - 32) * 5/9 + 273.15),
    "7": ("R_ke_C", lambda r: r * 5/4),
    "8": ("R_ke_K", lambda r: (r * 5/4) + 273),
    "9": ("R_ke_F", lambda r: (r * 5/4) * 9/5 + 32),
    "10": ("K_ke_C", lambda k: k - 273.15),
    "11": ("K_ke_F", lambda k: (k - 273.15) * 9/5 + 32),
    "12": ("K_ke_R", lambda k: (k - 273.15) * 4/5)
    }
def cek_waktu(zona_input):
    try:
        cari = zona_input.strip().replace(" ", "_").title()
        cocok = [z for z in pytz.all_timezones if cari in z]
        if cocok:
            zona_final = cocok[0]
            tz = pytz.timezone(zona_final)
            waktu = datetime.now(tz)
            return waktu.strftime("%H:%M:%S")
    except:
        return "Zona waktu tidak ditemukan"
while True:
    try:
        print("\n" + "="*30)
        print("Selamat datang di mini model buatan vaudi")
        print("Di mini model ini, kamu bisa mengkonversi suhu dan mengetahui zona waktu di berbagai belahan dunia!!")
        print("silahkan pilih opsi yang ada di bawah berikut : ")
        print("1. konversi suhu")
        print("2. zona waktu")
        print("3. keluar")
        print("terimakasih sudah mencoba!!")
        print("="*30)
        pilihan = input("silahkan pilih diantara opsi 1/2/3 yang ingin kamu pilih : ").lower()
        time.sleep(2)
        if pilihan == "1":
            print("\n--- Konversi Suhu ---")
            for k, v in konversi_suhu.items():
                print(f"{k}. {v[0]}")
            sub_pilih = input("pilih jenis konversi : ")
            time.sleep(2)
            if sub_pilih in konversi_suhu:
                c = float(input("masukkan suhu : "))
                time.sleep(2)
                nama, rumus = konversi_suhu[sub_pilih]
                print(f"hasil dari {nama}: {rumus(c)}")
            else:
                print("pilihan tidak ada")
        elif pilihan == "2":
            print("\nContoh zona : Asia/Jakarta, Asia/Tokyo, Europe/London, America/New York")
            zona_input = input("masukkan nama zona waktu : ")
            hasil_waktu = cek_waktu(zona_input)
            print(f"jam di {zona_input} adalah {hasil_waktu}")
        elif pilihan == "3":
            print("terimakasih telah mencoba mini model milik vaudi, sampai jumpa !!")
            break
        else:
            print("pilihan menu tidak valid")
    except ValueError as g:
        print(f"tolong masukkan input yang benar, kamu salah di {g}")
    except TypeError as h:
        print(f"tolong masukkan input yang benar, kamu salah di {h}")
    except Exception as i:
        print(f"tolong masukkan input yang benar, kamu salah di {i}")