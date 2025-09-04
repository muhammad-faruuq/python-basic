import json
print("----------READ JSON FILE----------")
file_json_path = r"C:\Users\HYPE\Desktop\python vs code\MATERI.py\materi10.pu\mat10_rukun_islam_json.py"
# with ... as -> agar file otomatis ter close
with open(file_json_path, "r") as file_rukun_islam:
    #baca dengan fungsi load() dari module json
    data_rukun_islam = json.load(file_rukun_islam)
    print(f"judul: {data_rukun_islam['judul']}")
    print(f"jumlah rukun: {data_rukun_islam['jumlah']}")
    # for item in data_rukun_islam:
    for item in data_rukun_islam['rukun']:
        print(f"-> {item}")
