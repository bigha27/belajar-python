# mode + = digunakan untuk menambah kemampuan dari masing masing mode (r, w, a, x)
# mode r+ = menambah kemampaun menulis pada mode r
# pointer nya bakalan ada di awal (index 0), dia itu bakal nimpa teks yang ada di file

with open("data/bank2.txt", "r+") as f:
    f.write("data baru")