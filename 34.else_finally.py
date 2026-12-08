# else dan finally
# else akan dieksekusi jika try berhasil tanpa error, tapi jika error makan tidak akan die eksekusi
# finally akan dieksekusi selalu, baik error atau tidak error

try:
    angka = int(input("masukkan angka:"))

except ValueError:
    print("variabel yang anda masukkan bukan angka")

else:
    print(10/angka)

finally:
    print("program selesai")