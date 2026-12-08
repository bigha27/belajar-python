import json # memanggil modul json


teks ='{"nama": "nabigha", "umur": 20, "hobi" : ["bermain ML", "mendengar musik"]}'

# mengubah teks ke dalam bentuk dictionary
data = json.loads(teks) # loads() digunakan untuk mengubah teks ke dalam bentuk dictioanry
print(data)
print(type(data))
print(data["umur"])
print(data["hobi"][1])

# konversi dari dictionary ke json
data = {
        "nama": "nabigha",
        "umur": "16",
        "hobi": "bermain ML",
        'kelas': ["kelas 11"],
        "pekerjaan": False,
        "jumlah uang": None
    }

data_json = json.dumps(data,indent=4, sort_keys=True) # dumps() digunakan untuk mengubah dictionary ke dalam bentuk json
print(data_json)
print(type(data_json))

# tipe data set = Set adalah salah satu dari 4 tipe data bawaan di Python yang digunakan untuk menyimpan kumpulan data, 3 lainnya adalah List , Tuple , dan Dictionary , yang semuanya memiliki kualitas dan penggunaan yang berbeda.
# Himpunan adalah koleksi yang tidak terurut , tidak dapat diubah* , dan tidak terindeks