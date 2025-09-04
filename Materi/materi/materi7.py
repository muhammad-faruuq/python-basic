# ===MATERI 07===

# set -> {} -> tidak berurutan, berubah, tidak duplikat
game_azka = {"valorant","dark soul"}
game_evan = {"grnshin", "mlbb"}
print("Azka games:", game_azka)
print("Evan games:", game_evan)
# .add() ->menambahkan item baru
game_azka.add("elden ring")
game_evan.add("valorant")
# .remove() ->mengahapus item
game_evan.remove("mlbb")
# len() menghitung jumlah item
print("Azka ada", len(game_azka),"games:", game_azka)
print("Evan ada", len (game_evan),"games:", game_evan)
# .union() ->menggabungkan 2 set berbeda
game_berdua = game_azka.union(game_evan)
total_game = len(game_berdua)
print("semua game ada", total_game,"games:",game_berdua)
# intersection() ->mencari item yg kembar
# difference() ->mencari item yg beda
game_kembar =game_azka.intersection(game_evan)
game_beda =game_azka.difference(game_evan)
total_game_kembar = len(game_kembar)
total_game_beda = len(game_beda)
print("game yg kembar",total_game_kembar, "games:", game_kembar)
print("game yg beda",total_game_beda, "games:", game_beda)

# dict (dictionary) -> {key:value} / {kunci:isinya}
# berurutan berdasarkan key, berubah
# key tidak boleh duplikat 
koleksi_anime = {
    "re_zero": "subaru",
    "one piece": "usop",
    "waifu": {
        "re_zero": "rem_chan", # tidak masalah key sama kalau struktur beda
        "demon_slayer": "nezuko"
    }
}
print("koleksi anime:", koleksi_anime)
print("mc one piece:", koleksi_anime["one piece"])
print("waifu re zero:", koleksi_anime["waifu"]["re zero"])
# menambah atau mengubah data dict
koleksi_anime["naruto"] = "boruto"
koleksi_anime["onepiece"] ="zoro"
koleksi_anime["waifu"]["re_zero"] = "rem kanan"
print("koleksi anime sekarang:", koleksi_anime)
