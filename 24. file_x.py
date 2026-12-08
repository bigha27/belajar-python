# mode x = digunakan untuk membuat file yang belum ada, jika file yang akan dibuat sudah ada maka dia akan error
# mode ini mewajibkan file nya belum ada dan mode ini cocok untuk mencegah adanya file yang duplikat

# with open("data/bank2.txt", "x") as f: # bakalan error karena file nya sudah ada
#     f.write("data baru")

with open("data/bank3.txt", "x") as f:
    f.write("data baru")