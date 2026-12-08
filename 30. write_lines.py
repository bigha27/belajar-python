# metod di objek file
# write() = digunakan untuk menulis ke file
# writelines() = digunakan untuk menulis beberapa data ke file

with open("data/bank4.txt", "w") as f:
    f.write("data baru")
    f.writelines(["data baru telah di tambahkan lagi\n", "data baru telah ditambahkan lagi\n"])
