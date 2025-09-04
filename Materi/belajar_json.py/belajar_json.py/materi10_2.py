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



print('>> proses baca & ekstrak selesai')
print(f"data anime dari csv: {data_anime}")
# ubah data per baris index
for item in daata_anime:
    if item[1] == "wildan":
        print("item wildan ditemukan, ubah datanya.....")
        item[2] = "demon slayer"
        item[3] = 9.5
    else:
        print("skip item, bukan data wildan..")


print("------UPDATE CSV------")
# mode 'w' write -> udah baris seluruh csv
with open(anime_file_path, 'w', newline='') as file_anime:
    # gunakan writer() dari module csv
    write_anime= csv.write(file_anime)
    # fungsi writerow() tdk semua dengan witerows()
    # witerow() -> 1 baris
    # writerows() -> seluruh baris
    write_anime.writerows(daata_anime)
    print(" anime terbaru berhasil diubah")