#try-except digunakan untuk menangkap error

# try:
#     umur = int(input("masukkan umur: "))
#     print(f"umur aku tahun depan {umur + 1}")
# except:
#     print("umur yang anda masukkan bukan angka")

try:
    inputan = int(input("masukkan angka: "))
    hasil = 10 / inputan
    print(hasil)
except ValueError:
    print("inputan yang anda masukkan bukan angka")
except ZeroDivisionError:
    print("inputan tidak boleh nol")