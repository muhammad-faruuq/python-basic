print("MATERI 9 - PYTHON 3 FUNCTION")
print("---------------------------------")
# fungsi biasa dari def
def hello_world(nama):
    print("HELLO Mr", nama)
    print("How You Doing?")

hello_world("Ali")
hello_world("Azka")
hello_world("Hariz")
print("---------------> LAMBDA <---------------")
# fungdi anonim dengan `lamba` jika 1 baris saja
greeting = lambda nama: print(f"Hello, {nama} with lambda")
greeting("Azmi")
greeting("Zaky")
greeting("Karim")

print("----KONVERSI TIPE DATA----")
# "" artinya string walaupun dia isinya angka
nilai_string = "1000" # tipe datanya string
nilai_integer =int(nilai_string) # int (sudah menjadi integer)
kalikan_dua_salah = nilai_string * 2
kalikan_dua_benar = nilai_integer * 2
print(kalikan_dua_salah, kalikan_dua_benar)

# map() untuk mentranformasi data
# map([fungsi_perubahan_data], [sumbar_data])
nilai_mentah = [1.9, 0.82, 4.5, 8.9, 2.1, 0.95, 2.46]
nilai_kali_seratus = map(lambda nilai: nilai * 100, nilai_mentah)
# konversi map object menjadi list
list_niali_kali_seratus =list(nilai_kali_seratus)
print(f"Nilai mentahan: {nilai_mentah}")
print(f"Nilai x 100: {list_niali_kali_seratus}")

# sorted () mengurutkan data
daftar_angka = [
    {"nama": "Harist", "angka": 8},
    {"nama": "Zaky", "angka": 77},
    {"nama": "Abdul Ubuntu", "angka": 25},
    {"nama": "Hanif", "angka": 26},
] 
print("DAFTAR ANGKA ASLI", daftar_angka)

 
import doa
import random

doa1 = doa. doa_sebelum_makan()
doa2 = doa. doa_setelah_makan()
print(f"Doa Sebelum Makan: {doa1}")
print(f"Doa Setelah Makan: {doa2}")

acak_angka =random.randint(1, 10)
print(f"daftar siswa")