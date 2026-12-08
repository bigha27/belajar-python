# tell() = digunakan untuk mengetahui posisi pointer di file

with open("data/bank4.txt", "r+") as f:
    print(f.tell())
    f.write("data baru")
    print(f.tell())
