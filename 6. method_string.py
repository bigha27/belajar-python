# method string adalah function - function yang melekat dengan data string

# upper() = digunakan untuk mengubah huruf kecil menjadi huruf besar
nama = "prabowo SUBIANTO"
print(nama.upper())

# lower() = digunakan untuk mengubah huruf besar menjadi huruf kecil
nama_2 = "JoKO WIDodo"
print(nama_2.lower())

# title() = digunakan untuk mengubah huruf awal disetiap kata menjadi huruf besar
nama_3 = "ganjar pranowo"
print(nama_3.title())

#capitalize() = digunakan untuk mengubah huruf awal menjadi huruf besar
nama_4 = "anies baswedan"
print(nama_4.capitalize())

print("hello world".upper())

# inputan = input("masukan inputan: ")
# print(inputan.upper())


# strip () = digunakam untuk menghapus karakter pada string
text = "   hello world        "
print(f"[{text}]")
print(f"[{text.strip()}]")

text_2 = "!!!!!!!@@@@@@@@@@@##########$$$$$$$$$$$$Hello world !!!!!!!!!!@@@@@@@@@#########$$$$$$$$$"
print(f"[{text_2}]")
print(f"[{text_2.strip("!@#$")}]")

# lstrip() = digunakan untuk menghapus karakter pada string yang ada di kiri
# rstrip() = digunakan untuk menghapus karakter pada string yang ada di kanan

text_3 = "     hello world     "
print(f"ini yang asli[{text_3}]")
print(f"ini yang lstrip[{text_3.lstrip()}]")
print(f"ini yang rstrip[{text_3.rstrip()}]")

# .find() digunakan untuk mencari karakter pada string

kata = "laptop"
print(kata.find("l"))
print(kata.find("p"))
print(kata.find("t"))
print(kata.find("o"))
print(kata.find("laptop"))
print(kata.find("Laptop"))

# .count() digunakan untuk menghitung kemuculan karakter pada string

kata_2 = "ular melingkar di pagar pak umar"
print(kata_2.count("r"))
print(kata_2.count("x"))

# tipe data float itu menyimpan bilangan desimal

# formatting angka :6.2f
# : = digunkan untuk menandakan format
# 6 = space yang di sediakan
# .2f = jumlah angak dibelakang koma, misal 5 keatas dia bakalan dibulatkan keatas, kalau 5 kebawah dia bakalan di bulatkan ke bawah
# , = pemisah ribuan

pi = 3.14159
print(f"nilai pi adalah{pi:.2f}")
print(f"nilai pi adalah[{pi:10.2f}]")
print(f"nilai pi adalah[{pi:<10.2f}]")
print(f"nilai pi adalah[{pi:^10.2f}]")

uang = 1000000000000
print(f"saldo kamu sisa: {uang:,}")