print("Hello word")
x = 80
y = 100
print("x: ",x)
print("y: ",y)
#operator penugasan += (y = y + 5)
y += 5
y += 5
print("y: ", y)
#operator penugasan -= (y = y + 10)
y -= 10
y -= 10
print("y: ",y)

#input() menerima inputan dari luar
kelasBudi = input("kamu kelas mana budi? ")
print("Budi dari kelas", kelasBudi)
# if - elif - else (kondisional)
# operator pembanding == (sama dengan nilai)
if (kelasBudi == "10 B"):
 print("Wah kamu kenal Ujang dong")
elif (kelasBudi == "10 C"):
 print( "Wah kamu kenal Asep dong")
else:
 print ("Wah kamu gak kenal Ujang atau asep dong")
 print ("Yaudah lah yaaa...")

#operator prmbanding
jenisKelaminBudi = "laki-laki"
if (jenisKelaminBudi != "perempuan"):
 print("Budi lanang")
else:
 print("Budi wedok")

#operator pembanding > (lebih besar) dan < (lebih kecil)
nilaiBudi = 90
nilaiAsep = 80
if (nilaiBudi > nilaiAsep):
 print("Budi dapat es teh desa", nilaiBudi)
else:
 print("Budi dapat hikmahnya aja", nilaiBudi)

nilaiKedislipinanBudi = 80
if (nilaiBudi > 70 and nilaiKedislipinanBudi > 70):
  print("Budi lulus semester 1")
else:
  print("Budi harus remedial!")
