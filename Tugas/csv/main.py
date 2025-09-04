import csv

# Baca Semua Data dari CSV
with open("keuangan.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)
print(data)

print("\n")

# 1. Tampilkan Semua Data
print("📌 semua data :")
for row in data:
    print(
        f"{row['Tanggal']} | {row['Keterangan']} | {row['Kategori']} | Rp.{row['Jumlah']}")
print("\n")

# 2. Hitung Semua Pengeluaran
total = sum(int(row['Jumlah']) for row in data)
print(f"💰 Total pengeluaran: Rp.{total}")

print("\n")
# 3. Hitung Total per Kaategori
Kategori_total = {}
for row in data:
    kategori = row["Kategori"]
    jumlah = (row["Jumlah"])
    if kategori not in Kategori_total:
        Kategori_total[kategori] = 0
    Kategori_total[kategori] += jumlah

print("📊 pengeluaran per kategori : ")
for kategori, jumlah in Kategori_total.items():
    print(f"- {kategori} : Rp.{jumlah}")
    