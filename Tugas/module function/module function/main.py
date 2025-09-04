import doa_harian
import hitung_uang
import ranking
import emoji_mood
import ngaji_tracker

# Doa Harian
doa_harian.doa_tidur()
doa_harian.doa_bangun()
doa_harian.doa_makan()

# Hitung Uang
jajan = [50000, 30000, 15000, 70000, 10000]
jajan_bonus = hitung_uang.tambah_bonus(jajan)
jajan_boros = hitung_uang.filter_boros(jajan_bonus)
print("\nJajan setelah bonus:", jajan_bonus)
print("Jajan boros:", jajan_boros)

# Ranking Nilai
nilai = [75, 90, 60, 88, 100, 55]
print("\nNilai diurutkan:", ranking.urutkan_nilai(nilai))
print("Nilai tertinggi:", ranking.nilai_tertinggi(nilai))
print("Nilai terendah:", ranking.nilai_terendah(nilai))

# Emoji Mood
mood_siswa = ["senang", "biasa", "sedih", "semangat", "bingung"]
emoji_list = emoji_mood.convert_mood(mood_siswa)
print("\nMood siswa dalam emoji:", emoji_list)

# Ngaji Tracker
halaman_ngaji = [5, 6, 4, 7, 3, 5, 6]
total = ngaji_tracker.total_ngaji(halaman_ngaji)
status = ngaji_tracker.cek_target(total)
print("\nTotal halaman ngaji:", total)
print("Status target:", status)