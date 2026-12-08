# mode x+ = menambahkan kemampuan membaca pada mode x

with open("data/bank5.txt", "x+") as f:
    f.write("file baru telah dibuat")
    f.seek(0) # menggeser pointer ke awal
    isi = f.read()

print(isi)
