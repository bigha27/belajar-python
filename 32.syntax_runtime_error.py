# syntax error adalah jenis error yang disebabkan karena kesalahan penulisan program syntax
# runtime error adalah jenis error yang terjadi ketika proram berjalan

# contoh syntax error

# lupa titik dua di if
# if 7 > 6
#     print("benar")

# kutip tidak di tutup
# print("kutip tidak ditutup)

# identasi salah
# if 7 > 6:
# print("benar")


# runtime error
# name error adalah error yang disebabkan karena variable tidak di deklarasikan
# nama = "bigha"
# print(nma)

# type error adalah error yang disebabkan karena tipe data tidak sesuai
# angka = 10
# print("angka" + angka)

# value error adalah error yang disebabkan karena nilai yang dimasukkan tidak sesuai
# angka = int("dua")
# print(angka)

# index error adalah error yang disebabkan karena index yang dimasukkan diluar batas index
# angka = [1, 2, 3]
# print(angka[3])

# key error adalah error yang disebabkan karena key yang dimasukkan tidak ada

# siswa = {
#     "nama": "nabigha"
# }

# print(siswa["umur"])

# zero division error adalah error yang disebabkan karena pembagian dengan nol

# print(10/0)

# 2 cara menangani error

# yang pertama = menggunakan if

b = 0
if b != 0 :
    print(10/b)
else:
    print("tidak boleh dibagi dengan 0")

# yang kedua = menggunakan try except
b = "dtg4"
try:
    print(10/b)
except ZeroDivisionError:
    print("tidak boleh dibagi dengan nol")
except:
    print("error")

# except jenis error tertentu
try:
    a = int(input("masukkan angka pembagi"))
    b = int(input("masukkan angka yang dibagi"))

    print(f"hasil: {a/b}")
except ValueError:
    print("variabel yang anda masukkan bukan angka")
except ZeroDivisionError:
    print("tidak boleh dibagi dengan 0")

