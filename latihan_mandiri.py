# soal 1 = dictionary

nama = {"nama": "nabigha", "umur": "16"}
print(nama)

# soal 2 = menjumlah kan pada dictionary

harga ={"teh": 5000, "kopi": 10000}
total = 0
for nama in harga:
    total = total + harga[nama]
print(total)

# soal 3 = menyimpan data di dictionary kemudian di cetak ke json

import json
nama = input("nama?")
print(nama)

# soal 4 = mengubah, menghapus, lalu simpan kembali sebagai json

import json
teks = '{"nama": "nabigha", "umur": 16}'
data = json.loads(teks)
data["umur"] = 16
data["hobi"] = "bermain ML"
del data["nama"]
print(json.dumps(data, indent=4))

# gabungan rata rata dari json

import json
teks = '{"nama": "nabigha", "nilai": [70, 80]}'
data = json.loads(teks)
total = 0
for n in data["nilai"]:
    total = total + n
rata = total / len(data["nilai"])
hasil = {"nama": data["nama"], "rata": rata}
print(json.dumps(hasil))





