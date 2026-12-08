# mode w+ = menambah kemampaun membaca pada mode w

with open("data/bank4.txt", "w+") as f:
    f.write("data baru")
    f.seek(0) # menggeser pointer ke awal
    isi = f.read()

print(isi)
