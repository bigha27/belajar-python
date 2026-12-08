# mode w = digunkan untuk membuat file
# jika file nya tidak ada maka dia akan otomatis dibuat
# jika file nya ada maka data yang ada didalam nya akan dihapus semuanya dan ditimpa dengan yang baru

with open("data/bank1.txt", "w") as f:
    f.write("data baru telah di tambahka\n")
    f.write("data baru telah di tambahkan lagi\n")