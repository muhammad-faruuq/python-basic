import csv
# 
print("MATERI 10 - FILE HANDLING")
print("------------------------------")
# cari posisi note.txt dengan raw string (r)
file_path = r"C:\Users\HYPE\Desktop\python vs code\note.txt"
# open() -> buka file target
# mode r -> read only (hanya baca)
file_catatan = open(file_path, "r")
# read() -> baca isi file note.txt
catatan = file_catatan.read()
print(f"Isi  catatan: {catatan}")
# tutup file note.txt
file_catatan.close()
print("--------------OPEN CSV--------------")
file_path = r"C:\Users\HYPE\Desktop\python vs code\file_anime"
with open(file_path, "r") as file_path:
    # gunakan fungsi reader() dari module csv
    baca_file_path = csv.reader(file_path)
    # ubah objeck csv ke list agar bisa di olah
    list_anime = list(baca_file_path)
    # keluarkan seluruh data dengan for loop
    for anime in list_anime:
        print("anime")
















print("----------OPEN & EKSTAR CSV----------")
file_anime = r"C:\Users\HYPE\Desktop\python vs code\file_anime"
daata_anime =[] # list kosong
with open(file_anime, "r") as file_anime:
    # gunakan fungsi reader() dari mudole csv
    baca_file_path = csv.reader(file_anime)
    # ekstrak tiap baris dengan for loop ke list
    for item_anime in baca_file_path:
        # .append() -> menambah item ke list
        daata_anime.append(item_anime)
