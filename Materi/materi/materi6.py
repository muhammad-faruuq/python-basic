print("Materi 6 - python Data Structure")
print("===================================")
#list -> [] -> berurutan, berubah, duplikat
daftar_belanjaan =[
    "es teh desa", # index 0
    "olive chiken", # index 1
    "gorengan", # index 3
]
print("Daftar Belanjaan:", daftar_belanjaan)
print(daftar_belanjaan[2])
#append()menambah item ke akhir list
daftar_belanjaan.append("gabin")
daftar_belanjaan.append("naspad kawan lamo")
print("Daftar Belanjaan Sekarang:", daftar_belanjaan)
# remove() mengahapus item berdasarkan value
daftar_belanjaan.remove("olive chiken")
print("Daftar Belanjaan Akhir:", daftar_belanjaan)


#menggambungkan list +
jajanan_bilal =["Basreng","macaroni"]
jajanan_zaky =["pisang kembung", "penthol"]
gabungan_jajanan =jajanan_zaky + jajanan_bilal
print("Gabungan Jajanan: ", gabungan_jajanan)
print("bilal nambah:", jajanan_bilal * 3)


#tupple -> () -> berurutan, berubah ,tidak duplikat
ttl = ("Depok", 10, "july", 2001 )
print("TTL Hamka:", ttl)
print("Tgl Lahir:", ttl[1])
# umpacking tuple ke variable baru
# harus berurutan sesuai value nya
tempat_lahir, tgl_lahir, bln_lahir, thn_lahir = ttl
print("Tempat lahir:", tempat_lahir)
print("Tahun lahir:", thn_lahir)
# list multi dimensi
daftar_minuman =[
    ["kopi", "teh", "susu jahe"], # baris 0
    ["jus apel", "jus jeruk", "jus mangga"] # baris 1
]
print("daftar_minuman")
print("Es paporit Ucok:", daftar_minuman[1][0])
