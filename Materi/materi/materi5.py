print("Python Beginer - materi 5")
#for loop (index dimulai dari 0 sampai seterusnya)
#di balik layar range(1, 2, 3, 4, 5)
for angka in range(1, 5):
    print("Halo ke-", angka)
    print("mantap ke-", angka)
#di bawah ini tidak masuk blok kode for karna diluar scope nya
print("---selesai---")
#for loop pada string/text
wifiJoglo = "hsijoglo"
for huruf in wifiJoglo:
    print("huruf, ->")

rentangNomor = range(1, 6)
for no in rentangNomor:
    print("*" * no )

    print(" ---selesai lagiie---")

#while loop (selalu dijalankan sampai kondisi terpenuhi)
num = 6
while (num > 1):
    print("jalan teeross: ", num)
    num -= 1
    