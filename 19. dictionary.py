# tipe data dictionary = tipe data dengan jenis key dan value


murid = {"nama": "nabigha", "umur": 20, "hobi": "bermain ML"}
print(murid)
print(type(murid))

guru = {
    "nama": "Azmi",
    "umur": 20,
    "mata pelajaran": ["matematika", "fisika", "kimia"]
}
print(guru)

# mengakses data pada dictionary
# untuk mengakses data dari dictionary kita bisa menggunakan key

murid = {
    "nama": "nabigha",
    "umur": "16",
    "hobi": "bermain ML"
}

print(murid["nama"])
print(murid["hobi"])
print(murid["umur"])

# mengakses menggunakan method get()

murid = {
    "nama": "nabigha",
    "umur": "16",
    "hobi": "bermain ML"
}

print(murid.get("nama"))
print(murid.get("umur"))
print(murid.get("hobi"))
print(murid.get("sekolah", "tidak ada data")) # none jika tidak ada
print("umur" in murid)

murid = {
    "nama": "nabigha",
    "umur": "16",
    "hobi": "bermain ML"
}

murid["umur"] = 16
murid["nama"] = ["nabigha"]
murid["hobi"] = ["bermain ML"]
print(murid)

# mengubah data pada dictionary
# mengupdate data pada dictionary
murid = {
    "nama": "nabigha",
    "umur": "16",
    "hobi": "bermain ML"
}
print(murid)
murid.update({"sekolah": "smkn 2 banda aceh"})
print(murid)

# menghapus data pada dictionary
try:
    murid = {
        "nama": "nabigha",
        "umur": "16",
        "hobi": "bermain ML"
    }
    print(murid)
    hapus = murid.pop("sekolah")
    hapus = murid.pop("sklh")
    print(murid)

except KeyError:
    print("data tidak ditemukan")

print(murid)

# menghapus data dengan del dan juga clear
# del hanya menghapus satu pasangan saja
# clear akan menghapus semuanya

buah ={
    "1": "apel",
    "2": "mangga",
    "3": "sirsak"
}

del buah["2"]
print(buah)

buah.clear()
print(buah)

# for dictionary
murid = {
        "nama": "nabigha",
        "umur": "16",
        "hobi": "bermain ML"
    }

for key in murid:
    print(f"murid {key} adalah {murid[key]}")

# for key, value di dictionary
for key,value in murid.items():
    print(f"murid {key} adalah {value}")
key = murid.keys() # untuk mengakses kunci pada dictionary
print(key)
print(list(key))

value = murid.values() # untuk mengakses value pada dictionary
print(value)
print(list(value))

harga = {"coki coki": 1000, "aqua gelas": 2000}
total = 0
for nama in harga:
    total = total + harga[nama]
print(total)

