# mode a+ = menambahkan kemampuan membaca pada mode a

with open("data/bank4.txt", "a+") as f:
    f.write("data baru")
    f.seek(0) # menggeser pointer ke awal
    isi = f.read()

print(isi)
