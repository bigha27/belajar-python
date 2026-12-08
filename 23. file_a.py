# mode a (append) = untuk menambahkan data baru tanpa harus menghapus data yang lama
# jika file belum ada maka otomatis akan dibuat
# jika file sudah ada maka akan ditambahkan data baru di akhir file

with open("data/bank2.txt", "a") as f:
    f.write("\nini adalah data yang baru")